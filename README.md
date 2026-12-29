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

| Original | Colonization+ |
| --- | --- |
| ![Original colony screen](docs/img/colony_original.png) | ![Colonization+ colony screen, docks quarter](docs/img/colony_mod.png) |
| ![Original 1492 audience with the King](docs/img/audience_original.png) | ![Colonization+ 1492 audience with Henry VII in England's throne room](docs/img/audience_mod.png) |
| ![Original Founding Father choice](docs/img/fathers_original.png) | ![Colonization+ Continental Congress selection with portraits](docs/img/fathers_mod.png) |

The colony screen, the 1492 audience for an English player, and the choice of the next Founding Father.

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
