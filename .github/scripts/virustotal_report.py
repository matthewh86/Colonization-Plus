#!/usr/bin/env python3
"""VirusTotal report link for each released Colonization+ patcher (card CPM352).

Runs on the public Colonization-Plus repository (its .github/workflows/virustotal.yml, copied there from the hub's
hub/ghpublic/), with the Python standard library only: no outside code receives the key.

For each published release (one tag, or every published release whose notes lack a correct link: the backfill) it
downloads only the assets named like the patcher (ColonizationMod-relNN-Patcher.exe or .zip, CPM1030; never run), hashes them, asks
VirusTotal (API v3) for the file, uploads it when VirusTotal does not know it (the large-file upload address over
32 MB), waits for the analysis (a time ceiling), writes the counts and the flagging engines to the run summary, raises
one warning annotation per release with detections, and puts a "### VirusTotal" block with one "VirusTotal report"
link per patcher (the file page of its SHA-256) into the release notes. Only the notes body is edited, read again just
before the edit; a rerun changes nothing and a wrong link is replaced, never doubled. At least 16 s between API
requests; a daily-limit answer stops the run with a clear message, and a rerun carries on.

Environment: VT_API_KEY (the secret; never printed), GITHUB_TOKEN, GITHUB_REPOSITORY, SCAN_TAG (empty: backfill),
SCAN_DRY_RUN ("true": nothing uploaded, nothing edited), GITHUB_STEP_SUMMARY (optional).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

ASSET_RX = re.compile(r"^ColonizationMod-rel\d+-Patcher\.(exe|zip)$")   # CPM1030: the zip asset too
VT_API = "https://www.virustotal.com/api/v3"
VT_GUI = "https://www.virustotal.com/gui/file/"
GH_API = "https://api.github.com"
GAP = 16.0                      # seconds between VirusTotal requests (free API: 4 a minute)
POLL = 60.0                     # seconds between analysis polls (each poll is a request of the 500 a day)
WAIT_MAX = 30 * 60              # the analysis time ceiling, per file
SMALL = 32 * 1024 * 1024        # larger files go to the large-file upload address
HEAD = "### VirusTotal"
LINK_TEXT = "VirusTotal report"
# the block: its heading and its own link lines (with the blank lines between them), nothing after the last link
# line: a paragraph or a "####" part someone adds below it is other text and stays. A line holding only a
# "VirusTotal report" link is one of its lines whatever it points to, so a wrong or damaged link is replaced.
BLOCK_RX = re.compile(r"^### VirusTotal[ \t]*(?:\r?\n|\Z)"
                      r"(?:(?:[ \t]*\r?\n)*\[VirusTotal report\]\([^)\r\n]*\)[ \t]*(?:\r?\n|\Z))*", re.M)
BLANKS_END_RX = re.compile(r"(?:^[ \t]*\r?\n)*\Z", re.M)       # the blank lines a text ends with
LINK_RX = re.compile(r"\[VirusTotal report\]\(https://www\.virustotal\.com/gui/file/([0-9A-Fa-f]{64})\)")
FLAGGED = ("malicious", "suspicious")


class Stop(Exception):
    """The run stops: the message says why and what to do."""


# ---------------------------------------------------------------- the notes block (pure)

def report_url(sha) -> str:
    return VT_GUI + sha.lower()


def block(shas, nl="\n") -> str:
    """The notes block: the heading, then one link line per patcher. No counts and no verdict words."""
    return HEAD + nl + nl + (nl + nl).join(f"[{LINK_TEXT}]({report_url(s)})" for s in shas) + nl


def linked(body) -> list[str]:
    """The SHA-256 values the notes' VirusTotal block links to (lower case, in order)."""
    m = BLOCK_RX.search(body or "")
    return [s.lower() for s in LINK_RX.findall(m.group(0))] if m else []


def with_block(body, shas) -> str:
    """`body` with the block for `shas`: the first block replaced where it stands (any other dropped, with the blank
    lines before it), else appended at the end after one blank line. The block is written with the notes' own line
    ends (CRLF when they have any). Every other text stays byte for byte, the text below the block included.
    Applying it twice gives the same text."""
    body = body or ""
    nl = "\r\n" if "\r\n" in body else "\n"
    new = block(shas, nl)
    found = list(BLOCK_RX.finditer(body))
    if not found:
        if not body.strip():
            return new
        if BLANKS_END_RX.search(body).group(0):         # the notes end with a blank line already
            return body + new
        return body + (nl if body.endswith("\n") else nl + nl) + new
    out, at = [], 0
    for i, m in enumerate(found):
        between = body[at:m.start()]
        if i:                                           # another block: dropped with the blank lines before it
            between = between[:BLANKS_END_RX.search(between).start()]
        out.append(between)
        if not i:
            out.append(new)
        at = m.end()
    return "".join(out) + body[at:]


# ---------------------------------------------------------------- HTTP (replaced by fakes in the tests)

class Http:
    """request(method, url, headers, data) -> (status, body bytes); download(url, path) -> SHA-256 (lower case)."""

    def request(self, method, url, headers=None, data=None, timeout=300):
        req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            return e.code, e.read() or b""
        except (urllib.error.URLError, OSError) as e:
            raise Stop(f"network error on {urllib.parse.urlsplit(url).netloc}: {e}") from None

    def download(self, url, path):
        h = hashlib.sha256()
        req = urllib.request.Request(url, headers={"User-Agent": "virustotal-report"})
        try:
            with urllib.request.urlopen(req, timeout=600) as r, open(path, "wb") as f:
                for chunk in iter(lambda: r.read(1 << 20), b""):
                    h.update(chunk)
                    f.write(chunk)
        except (urllib.error.URLError, OSError) as e:
            raise Stop(f"download of {Path(path).name} failed: {e}") from None
        return h.hexdigest()


def _json(raw):
    try:
        return json.loads(raw or b"{}")
    except ValueError:
        return {}


# ---------------------------------------------------------------- VirusTotal

class VirusTotal:
    def __init__(self, key, http, clock=time.monotonic, sleep=time.sleep, gap=GAP, poll=POLL, wait_max=WAIT_MAX):
        self.key, self.http, self.clock, self.sleep = key, http, clock, sleep
        self.gap, self.poll, self.wait_max = gap, poll, wait_max
        self.last = None
        self.calls = 0

    def _call(self, method, url, data=None, headers=None, retry=True):
        if self.last is not None:
            wait = self.last + self.gap - self.clock()
            if wait > 0:
                self.sleep(wait)
        hd = {"x-apikey": self.key, "accept": "application/json", **(headers or {})}
        st, raw = self.http.request(method, url, hd, data)
        self.last = self.clock()
        self.calls += 1
        j = _json(raw)
        code = str((j.get("error") or {}).get("code") or "")
        if st == 429:
            if retry and code != "QuotaExceededError":
                self.sleep(61)                          # a per-minute limit: once more after a minute
                return self._call(method, url, data, headers, retry=False)
            raise Stop("VirusTotal answered that the API's request limit is reached (" + (code or "429") + "): the "
                       "free key allows 500 requests a day; run the workflow again tomorrow, releases already "
                       "linked are skipped")
        if st in (401, 403):
            raise Stop(f"VirusTotal refused the key ({code or st}): check the repository secret VT_API_KEY")
        return st, j

    def lookup(self, sha):
        """The file object's attributes, or None when VirusTotal does not know the file."""
        st, j = self._call("GET", f"{VT_API}/files/{sha}")
        if st == 404:
            return None
        if st != 200:
            raise Stop(f"VirusTotal file lookup failed ({st})")
        return (j.get("data") or {}).get("attributes") or {}

    def upload(self, path):
        """Uploads the file; returns the analysis id."""
        size = Path(path).stat().st_size
        url = f"{VT_API}/files"
        if size > SMALL:
            st, j = self._call("GET", f"{VT_API}/files/upload_url")
            url = j.get("data") if st == 200 else None
            if not url:
                raise Stop(f"VirusTotal gave no large-file upload address ({st})")
        bound = uuid.uuid4().hex
        data = (f"--{bound}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{Path(path).name}\"\r\n"
                "Content-Type: application/octet-stream\r\n\r\n").encode() + Path(path).read_bytes() + \
            f"\r\n--{bound}--\r\n".encode()
        st, j = self._call("POST", url, data, {"content-type": f"multipart/form-data; boundary={bound}"})
        aid = (j.get("data") or {}).get("id")
        if st != 200 or not aid:
            raise Stop(f"the upload of {Path(path).name} to VirusTotal failed ({st})")
        return aid

    def wait_analysis(self, aid, name):
        """(stats, results) once the analysis is completed; Stop at the time ceiling."""
        start = self.clock()
        while True:
            st, j = self._call("GET", f"{VT_API}/analyses/{aid}")
            a = (j.get("data") or {}).get("attributes") or {}
            if st == 200 and a.get("status") == "completed":
                return a.get("stats") or {}, a.get("results") or {}
            if self.clock() - start > self.wait_max:
                raise Stop(f"the VirusTotal analysis of {name} did not finish in {int(self.wait_max // 60)} minutes; "
                           "run the workflow again later (the file is not uploaded again)")
            self.sleep(self.poll)

    def wait_file(self, sha, name, attrs):
        """(stats, results) of a known file; waits while VirusTotal has no finished analysis of it yet."""
        start = self.clock()
        while not attrs.get("last_analysis_date"):
            if self.clock() - start > self.wait_max:
                raise Stop(f"VirusTotal has no finished analysis of {name} after {int(self.wait_max // 60)} minutes; "
                           "run the workflow again later")
            self.sleep(self.poll)
            attrs = self.lookup(sha) or {}
        return attrs.get("last_analysis_stats") or {}, attrs.get("last_analysis_results") or {}


def flagged(results) -> list[tuple[str, str, str]]:
    """(engine, category, result) of each engine that flags the file, by engine name."""
    return sorted((str(e), str(r.get("category")), str(r.get("result") or "")) for e, r in (results or {}).items()
                  if isinstance(r, dict) and r.get("category") in FLAGGED)


# ---------------------------------------------------------------- GitHub

class GitHub:
    def __init__(self, repo, token, http):
        self.repo, self.token, self.http = repo, token, http

    def _call(self, method, path, body=None):
        hd = {"authorization": f"Bearer {self.token}", "accept": "application/vnd.github+json",
              "x-github-api-version": "2022-11-28", "user-agent": "virustotal-report"}
        data = None
        if body is not None:
            data = json.dumps(body).encode()
            hd["content-type"] = "application/json"
        st, raw = self.http.request(method, f"{GH_API}/repos/{self.repo}{path}", hd, data)
        return st, json.loads(raw or b"null") if raw else None

    def release(self, tag):
        st, j = self._call("GET", f"/releases/tags/{urllib.parse.quote(tag, safe='')}")
        if st != 200 or not isinstance(j, dict) or j.get("draft"):
            raise Stop(f"no published release tagged {tag} ({st})")
        return j

    def by_id(self, rid):
        st, j = self._call("GET", f"/releases/{rid}")
        if st != 200 or not isinstance(j, dict):
            raise Stop(f"GitHub: release {rid} could not be read ({st})")
        return j

    def published(self):
        out, page = [], 1
        while True:
            st, j = self._call("GET", f"/releases?per_page=100&page={page}")
            if st != 200 or not isinstance(j, list):
                raise Stop(f"GitHub: the releases could not be listed ({st})")
            out += [r for r in j if not r.get("draft")]
            if len(j) < 100:
                return out
            page += 1

    def set_body(self, rid, body):
        """PATCH with the body only: tag, title, assets, dates and the draft / prerelease / Latest flags stay."""
        st, j = self._call("PATCH", f"/releases/{rid}", {"body": body})
        if st != 200:
            raise Stop(f"GitHub: the notes of release {rid} could not be edited ({st})")
        return j


# ---------------------------------------------------------------- the run

def _cmd_escape(s) -> str:
    return str(s).replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")


def patchers(rel) -> list[dict]:
    return [a for a in rel.get("assets") or [] if ASSET_RX.match(str(a.get("name") or ""))]


def scan(gh, vt, http, tag=None, dry=True, out=None, summary=None, tmp=None) -> int:
    """The run; returns the number of releases edited (or, dry, that would be). Raises Stop on a failure."""
    out = out or print
    rels = [gh.release(tag)] if tag else sorted(gh.published(), key=lambda r: str(r.get("published_at") or ""))
    rows, edits = [], 0
    try:
        for rel in rels:
            name = str(rel.get("tag_name") or rel.get("id"))
            assets = patchers(rel)
            if not assets:
                out(f"{name}: no patcher asset, skipped")
                continue
            shas = []
            with tempfile.TemporaryDirectory(prefix="vt-", dir=tmp) as d:
                for a in assets:
                    p = Path(d) / a["name"]
                    sha = http.download(a["browser_download_url"], p).lower()
                    dig = str(a.get("digest") or "")
                    if dig.startswith("sha256:") and dig[7:].lower() != sha:
                        raise Stop(f"{name}: the downloaded {a['name']} does not match GitHub's digest of it")
                    shas.append(sha)
                body0 = rel.get("body") or ""
                if not tag and with_block(body0, shas) == body0:
                    out(f"{name}: already linked, skipped")
                    continue
                for a, sha in zip(assets, shas):
                    p = Path(d) / a["name"]
                    attrs = vt.lookup(sha)
                    if attrs is None:
                        if dry:
                            out(f"{name}: {a['name']} is not known to VirusTotal: would upload it")
                            rows.append((name, a["name"], None, []))
                            continue
                        out(f"{name}: uploading {a['name']} ({p.stat().st_size:,} B)")
                        stats, results = vt.wait_analysis(vt.upload(p), a["name"])
                    else:
                        out(f"{name}: {a['name']} is known to VirusTotal: not uploaded again")
                        stats, results = vt.wait_file(sha, a["name"], attrs)
                    rows.append((name, a["name"], stats, flagged(results)))
            hits = [(f, s, fl) for n, f, s, fl in rows if n == name and fl]
            if hits:
                n = sum(len(fl) for _, _, fl in hits)
                eng = "; ".join(f"{e} ({c}: {r})" for _, _, fl in hits for e, c, r in fl)
                msg = f"{name}: {n} engine(s) flag the patcher: {eng}"
                out(f"::warning title=VirusTotal detections::{_cmd_escape(msg)}")
            fresh = gh.by_id(rel["id"])                     # read again just before the edit
            old = fresh.get("body") or ""
            new = with_block(old, shas)
            if new == old:
                out(f"{name}: the notes already hold the report link")
                continue
            edits += 1
            if dry:
                verb = "replace" if BLOCK_RX.search(old) else "add"
                out(f"{name}: would {verb} the VirusTotal block (dry run: nothing edited)")
                continue
            gh.set_body(rel["id"], new)
            if (gh.by_id(rel["id"]).get("body") or "") != new:
                raise Stop(f"{name}: the notes read back after the edit are not the ones sent")
            out(f"{name}: VirusTotal block written")
    finally:                                            # also when the run stops: what was found so far
        if summary is not None and rows:
            lines = ["## VirusTotal", "", "| Release | File | Malicious | Suspicious | Undetected | Harmless | "
                     "Engines that flag it |", "|---|---|---|---|---|---|---|"]
            for n, f, s, fl in rows:
                if s is None:
                    lines.append(f"| {n} | {f} | - | - | - | - | not uploaded (dry run) |")
                    continue
                lines.append(f"| {n} | {f} | {s.get('malicious', 0)} | {s.get('suspicious', 0)} | "
                             f"{s.get('undetected', 0)} | {s.get('harmless', 0)} | "
                             f"{', '.join(f'{e}: {r or c}' for e, c, r in fl) or 'none'} |")
            summary("\n".join(lines) + "\n")
    return edits


def main(argv=None, env=None, http=None) -> int:
    env = os.environ if env is None else env
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--tag", default=env.get("SCAN_TAG", ""), help="one release; none: every published release "
                    "without a correct link (the backfill)")
    ap.add_argument("--repo", default=env.get("GITHUB_REPOSITORY", ""))
    ap.add_argument("--dry-run", default=env.get("SCAN_DRY_RUN", "true"), help="true (default): nothing uploaded "
                    "or edited")
    a = ap.parse_args(argv)
    dry = str(a.dry_run).strip().lower() not in ("false", "0", "no", "off")
    key = (env.get("VT_API_KEY") or "").strip()
    token = (env.get("GITHUB_TOKEN") or "").strip()
    try:
        if not key:
            raise Stop("the repository secret VT_API_KEY is missing or empty: add it (Settings, Secrets and "
                       "variables, Actions) and run the workflow again")
        if not token or not a.repo:
            raise Stop("GITHUB_TOKEN or GITHUB_REPOSITORY is not set")
        http = http or Http()
        sp = env.get("GITHUB_STEP_SUMMARY")

        def summary(text):
            if sp:
                with open(sp, "a", encoding="utf-8") as f:
                    f.write(text)
        n = scan(GitHub(a.repo, token, http), VirusTotal(key, http), http, tag=(a.tag or "").strip() or None,
                 dry=dry, summary=summary)
    except Stop as e:
        print(f"::error title=VirusTotal report::{_cmd_escape(e)}")
        return 1
    print(f"{n} release(s) {'would be ' if dry else ''}edited" + (" (dry run: nothing uploaded or edited)" if dry
                                                                  else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
