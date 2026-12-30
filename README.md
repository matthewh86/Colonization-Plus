# Colonization+

Colonization+ is a mod for Sid Meier's Colonization (the DOS game, version 3.0). It keeps the original 320x200 look
and adds new European powers, native tribes, professions, buildings, advisers, interface improvements and many
fixes. See [CHANGELOG.md](CHANGELOG.md) for what each release changed.
[RELEASES.md](RELEASES.md) is the full release history, from rel1 on, including the internal test builds
that were not published.

## Showcase

- **Home Port Seasons.** Each power sees its own home port on the Europe screen, from London to Gothenburg, changing with the season over an animated sea; from 1700 the year has four turns.
- **8 powers.** Portugal, Russia, Denmark and Sweden join England, France, Spain and the Netherlands, each with its own bonus, flag, colony names, monarch and throne room.
- **Unique Units.** Each power fields one unit nobody else can, from the English East Indiaman to Russia's Cossacks, and computer powers use theirs too.
- **Multiple Wars of Independence.** Rivals stay in the game after you declare: every power declares in its own time, faces its own Royal Expeditionary Force, and wins or is crushed.
- **Disloyal Colonists.** Captured colonists stay loyal to the nation they came from: they keep their origin, may defect back, and colonies holding them show their risk of revolt.
- **Expanded Continental Congress and Seats.** 65 Founding Fathers, 40 of them new, are elected into seven Congress offices that unlock foreign trade, factories, Continentals and the Declaration.

| Feature | Original | Colonization+ |
| --- | --- | --- |
| Home Port Seasons | ![Original Europe harbour](docs/images/home-ports-and-four-seasons-1.png) | ![London harbour in winter](docs/images/home-ports-and-four-seasons-3.png) |
| 8 powers | | ![Choosing a power from eight flags](docs/images/eight-european-powers-1.png) |
| Unique Units | | ![A village offers France its braves as Native Allies](docs/images/a-unique-unit-for-every-power-1.png) |
| Multiple Wars of Independence | ![Original: the King's warning repeats every turn](docs/images/every-power-fights-for-independence-1.png) | ![Colonization+: the King gives up a war the REF cannot finish](docs/images/every-power-fights-for-independence-2.png) |
| Disloyal Colonists | ![Original: a captured colonist looks like any other](docs/img/disloyal_original.png) | ![Colonization+: a band in his former nation's colour marks a captured colonist](docs/img/disloyal_mod.png) |
| Expanded Continental Congress and Seats | ![Original: the question whether to declare independence](docs/images/a-congress-with-offices-2.png) | ![Colonization+: the Congress chamber with its seven offices](docs/images/a-congress-with-offices-1.png) |

The Europe screen through the seasons, the choice of eight powers, France recruiting Native Allies, a War of
Independence the King gives up, a captured colonist marked with the colour of the nation he came from, and the
Congress chamber where fathers take its seven seats.

The [Showcase](https://matthewh86.github.io/Colonization-Plus/) and the [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html) pages are on the project's site.

## Download and install

Each release on the [Releases](../../releases) page has one Windows patcher, `ColonizationMod-relNN-Patcher.exe`.

1. You need your own copy of Sid Meier's Colonization from GOG or Steam, installed, and Windows 10 or 11.
2. Close the game, run the patcher and pick your Colonization folder (the one that contains the MPS folder).
3. Click Patch. Allow it to set three DOSBox options (xms=true, umb=true, ems=false): the mod needs them.
4. Start the game as usual from GOG Galaxy or Steam.

The patcher checks every game file against the original before changing anything, copies the originals it
replaces into COLMOD_BACKUP inside the game folder, and can restore them. Windows SmartScreen may warn about an
unknown program the first time: choose "More info", then "Run anyway".

## What is not included

The releases contain only the mod's changes. They do not contain the game: you need your own installed copy.
Sid Meier's Colonization is a trademark of its owners; this is an unofficial fan project.

## Licence

Colonization+ is licensed under [CC BY-NC-SA 4.0](LICENSE): you may share and adapt it for non-commercial
purposes, with credit, under the same licence. The licence covers only the mod's own material, not the original
game, which belongs to its owners.

[Roadmap: what is planned next](https://matthewh86.github.io/Colonization-Plus/roadmap.html)
