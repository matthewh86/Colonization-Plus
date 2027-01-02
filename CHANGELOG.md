# Changelog

Each release is a patcher for your own copy of Sid Meier's Colonization (DOS 3.0, GOG or Steam). Item ids are the project's work-item ids.

## rel59 (2026-11-13)

First published patcher. It contains all work finished up to rel59 (257 items):

#### Stability & saves
- Native units visible in the fog of war (B20) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b20)
- Score multiplier overflows on very high scores (B17) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b17)
- Unlimited saves with readable names (Q1) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q1)
- Rolling autosaves (Q2) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q2)
- X1 chain in upper memory (UMB) (T17) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t17)
- More room for X1 gates (T19) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t19)
- Long play crashes with evm0012 (B42) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b42)
- MODX loader refuses saves above 0x2000 bytes (T22) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t22)
- Loadable code modules (T23) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t23)
- Build-time check for relocated words (T25) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t25)
- Lost City Rumour counters are not reset or saved (B37) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b37)
- Cold code into on-demand modules (T24) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t24)
- More upper memory for T21 (T24b)
- Text-width function overflows its 80-byte buffer (B48) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b48)
- 128 KB of upper memory with EMS off (T26a)
- Sound effects without EMS (T26b)
- Shared hook dispatcher (one gate for many hooks) (T24c)
- No score after winning the War of Independence (mod regression since T17) (B53) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b53)
- Large maps: all-computer games freeze in the 1580s (B71) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b71)
- Large Americas: computer turn loops forever (postal roads?) (B72) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b72)
- Check: no other mod hook can crash the way B71 did (B73) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b73)
- Old saves: one outdated section stops the rest from loading (B77) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b77)
- rel59: computer powers found only half as many colonies (B78) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b78)
- A message box showed the message file's header instead of a message (B83) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b83)
- Hard crash: electing a Founding Father, then clicking another Congress office (B85) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b85)

#### REF & independence
- The REF always targets the same colony (A4c)
- Independence rework, stage 1: the War of Succession replaced by three revolution events (F3) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f3)

#### Combat
- Units destroyed instead of demoted (R11) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r11)
- Beaten REF Regulars are deleted instead of demoted (R11b)
- Explorer's early attack reduction is stronger than Discoverer's (R77) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r77)
- Invincible island colonies (amphibious assaults) (E4) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#e4)
- AI and REF amphibious assaults (E4b)
- Captured colonists (F23) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f23)
- Uprisings in occupied colonies (F24) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f24)

#### Ships & movement
- Long land routes ignore roads and lakes (A1a)
- Ships take straight-line paths past enemy warships (A1b)
- Units detour around non-blocking units (A1d)
- Map connectivity data missing at diagonals (B15) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b15)
- Attach / Detach: land units moving as a group (F28) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f28)
- Convoy members: wagons and armed units only (F28c)
- Goto path preview (F97) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f97)

#### Natives & missions
- The skill a village teaches can change (R67) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r67)
- Esc in the Incite Indians nation menu picks England (B25) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b25)
- Raid horse grab tests the wrong pile (B28) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b28)
- Large Americas: native villages crowd the coast (B69) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b69)
- Other map sizes, stage 3: more native villages than 84 (F10c)
- More native tribes (stages 0 to 2: Inuit, Haida, Mapuche, Guarani; their villages on the America maps) (F99) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f99)
- Test fix: Large-map village count check (not a game bug) (B76) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b76)

#### Trade routes & wagons
- Warehouse reserve and export levels (Q16) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q16)
- Automatic loading tops up goods already aboard first (Q27) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q27)
- Wagon convoys with an escort (F28b)
- Manual loading tops up a part-filled hold only (Q27b)
- Warehouse keep levels only with a Warehouse (B46) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b46)

#### Colonies & production
- Lumber Factory (a factory level after the Lumber Mill) (F15) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f15)
- On-the-job learning only works for your first expert (R45) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r45)
- Expert Teacher (the unused Teacher profession) (F51) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f51)
- Colony-built ships cost less (F22) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f22)
- A new colony starts with one house (chosen) (F26) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f26)
- Abandoned colonies keep their buildings (F25) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f25)
- A colonist dropped on the Lumber Factory does nothing (B24) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b24)
- Chapel, a first level before the Church (F27) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f27)
- Colony work area has no outline at 12 and 20 squares (B44) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b44)
- Abandoned colonies still produce (B45) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b45)
- Opening the Jobs menu resets the colonist's turns in the job (B26) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b26)
- Out-of-ore warning compares the wrong amounts (B35) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b35)
- Construction list loses the current project (B40) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b40)
- Jesuit worker cannot "leave as Colonist" in the first four colonies (B38) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b38)
- Founding a colony needs a Pioneer with 50 tools (F52) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f52)
- One ton over the warehouse cap is not removed (B36) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b36)
- Extra goods framework (17th good: Letters) (T21) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t21)
- Pioneer tools prompt and Europe top-up (F56) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f56)
- Postal service, stage 1 (F53) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f53)
- Postal service, phase 1: abstract Letters (F53b)
- Postal Service art (F59) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f59)
- Postal phase 2: Extend and Service network orders (F53c)
- Export chains groundwork (F60a)
- Extra goods, full version (T21b)
- Lumber Factory art (F57) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f57)
- Computer players founding colonies under F52 (40 tools) (B51) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b51)
- Rename the Chocolatier building to Chocolatier's House (F62b)
- Abandoned colonies become Neutral (F105) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f105)
- Goods prices up to 30, and every good's price rebalanced (F107) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f107)
- Captured colonists: 'not loyal yet' marker and limits (F106) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f106)

#### Europe, taxes & the Crown
- Custom House ignores boycotts (R3) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r3)
- Nation rebalance (F6) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f6)
- Unique units (Fluyt, East Indiaman, Native Allies, Conquistadors) on a unit-variant framework (F6b)
- Unique units of Portugal, Russia, Denmark and Sweden (Nau, Cossacks, Marineregimentet, Carolean Infantry) (F6c)
- Unique units' follow-up (colony ships, Native Allies colony rule, Colonopedia, computer land units) (F6b2)
- Computer powers count the East Indiaman and mounted Native Allies as armed (F6b3)
- Computer powers' docks colonists become unique units (veterans only) (F6b4)
- Combat analysis lines for the unique units' rules (F6b5)
- The King's wedding count is shared by all nations (R40) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r40)
- Smuggling message overflowed its 80-character buffer (B43) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b43)
- Dragging a ship in the Europe boxes cancels its orders (B32) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b32)
- Europe price pressure flips direction past a ratio of 32767 (B39) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b39)
- Each European power's own home port on the Europe screen (F64) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f64)
- Europe market rework for 8 powers (home markets) (F63) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f63)
- Price groups don't match the Strategy Guide (R19) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r19)

#### AI & diplomacy
- Europeans attack while at peace (A3) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#a3)
- A European power you have not met attacks your ships (A3b)
- AI treaty cancellation shows no message; refused cash offer loses its tone (B29) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b29)
- Break Treaty during the cooldown does nothing (B31) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b31)
- Cancel-peace message names the nations in the wrong order (B47) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b47)
- AI turn hangs when a founder cannot pay the 40 tools (B52) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b52)

#### Interface & information
- Colonopedia lacked Town Hall / Colonial Assembly entries (B21) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b21)
- National anthems (Q26) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q26)
- Randomized colony names (Q20) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q20)
- Music from MIDI files in a MUSIC folder (Q28) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q28)
- Go to Port picker drops the last colony at 20, 30 or 40 colonies (B27) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b27)
- Hall of Fame ignores a 6th-place retirement (B33) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b33)
- Goods icons in the village panel (F54) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f54)
- Disband in view mode changes the active unit (B41) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b41)
- Skip the new-game voyage slideshow (F19b)
- Goods bar on the box grid (B50) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b50)
- Reroll the colony name with a die in the founding name box (Q20b)
- National anthems as loud as the other tunes (Q28b)
- Unit shields in the power's map colour, rebels' corner triangle (F55) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f55)
- Optional mouse scheme ('Right-Click Moves') (Q30) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q30)
- Multi-unit selection by click-and-drag (Q30 mouse scheme) (Q31) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q31)
- Skippable closing animation (Q5) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q5)
- Intro skipping: logo click skips the whole intro; ship-loading scene ignores clicks on its first slide (B68) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b68)
- Show Borders works only when the whole map is revealed (B70) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b70)
- Goods bar: two rows switched with Up / Down instead of a sideways scroll (F96) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f96)
- Goods rows: click anywhere on the tile to switch rows (F96b)
- Goto path: interaction icon centred on its tile (F97b)
- Colony screen: dead-zone clicks for a selected colonist (F104) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f104)
- Colonizopedia: the Game Concepts section can't be opened (B74) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b74)
- Europe goods bar: prices of 20+ run into each other (B75) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b75)
- Colonizopedia: new goods' experts and terrain bonuses missing; terrain professions out of goods-bar order (B79) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b79)
- Chapel: 'building full' message says three colonists; the Chapel holds one (B80) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b80)
- Europe: the AUDIENCE button disappears after selling goods off a ship (B81) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b81)
- Orders menu: order and visibility of the mod's new orders (B82) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b82)
- Map screen colony summary doesn't show the new goods (B84) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b84)

#### Founding Fathers
- Founding Father selection screen (F50) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f50)
- Hernan Cortes: royal fifth plus the tax (F34) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f34)
- William Brewster: servants come back (F35) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f35)
- George Washington: promotion chance (F37) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f37)
- Peter Minuit: native land at a quarter price (F38) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f38)
- Benjamin Franklin: foreign intervention comes sooner (F32) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f32)
- La Salle: whole rivers, river bonus, no stockades (F33) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f33)
- Hernando de Soto: bigger rumour gold, scouts see further (F36) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f36)
- La Salle reveals rivers from the colonies' work areas (F33b)
- Washington promotes at 25% before and 50% after the Declaration (F37b)
- Adam Smith: factories for everyone, Smith's factories make 1.75 goods per raw good (F29) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f29)
- Peter Stuyvesant: Custom House for everyone, 15% fee without him (F30) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f30)
- Jan de Witt: foreign-colony trade at peace for everyone, better prices and intelligence (F31) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f31)
- Drake: prize money for privateers (F40) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f40)
- John Paul Jones: a stronger navy (F41) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f41)
- Jean de Brebeuf: calmer tribes (F42) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f42)
- 65 Founding Fathers: framework (F43) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f43)
- Coronado: live intelligence on foreign colonies (F39) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f39)
- Unique Founding Fathers (F21) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f21)

#### Map generation
- Hidden fifth world setting (hill-and-mountain scatter) (M3) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#m3)
- Four seasons from 1700 (F65) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f65)
- Seasonal home ports (F66) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f66)
- Animated sea on the Europe screen (F67) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f67)
- Large Americas map (70 x 90) (F10d)
- Large Americas follow-ups (forests, map choice text, landfalls) (F10e)
- Pine Stand: new art (F61b)

#### Nations & big features
- Eight European powers (Portugal, Russia, Denmark, Sweden) (F13) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f13)
- National bonuses of Portugal, Russia, Denmark and Sweden (F13b)
- Each nation's own monarch and throne room (F88) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f88)
- New Game nation screen: powers Off / Computer / Human, with watch mode (F8a)
- Cheat menu: the four new powers (F98) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f98)

#### Testing
- Memory test: "VICEROY's PSP not in the MCB chain" in the war session (T13) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t13)
- Faster test suite (T27) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t27)
- Faster integration (T28) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t28)
- integrate.py keeps the other side's regen.py hunks (T28b)
- X1 segment room (low X1 area, dispatch + boot window, 24 modules) (T29) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t29)
- integrate.py space check counts the merged branch (T28c)
- rel28 full-suite failures: r3 and b5giveup (Tests28)
- Low X1 area usable for code (T29b)
- Integration tooling: check_space module records, skipped items, gate_map union (T28d)
- Keystone hex-read bug (gen_mod.Ks16) (REL29) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#rel29)
- Narrower pre-merge gate, regen stability (T30) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t30)
- integrate handles modtab.py conflicts and x1lo growth (T31) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t31)
- Keystone: retry on assembler errors too (T32) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t32)
- Bigger module directory, XMS module cache, second transient slot (T33) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t33)
- Postal network rules: Service units per 4 colonies, route groups, capture splits (F53c2)
- Rename Letters to Mail (F68) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f68)
- Indigo to Dye chain (F60) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f60)
- The fourth Mail button (F53b2)
- Unique units follow-up (Fluyt, East Indiaman, Conquistador, Native Allies) (F6b6)
- A meeting with an original power changed the new powers' colours on screen (B54) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b54)
- Free X1 room: move cold resident X1 code into modules (T35) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t35)
- Fog of war (F69) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f69)
- Postal network reach (F53e)
- Postal correspondence (Home, Foreign, Native) (F53d)
- Pine Resin to Naval Stores chain (F61) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f61)
- New figures for the Indigo Planter and Master Dyer (F60b)
- New units and experts in their natural place in lists (F72) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f72)
- Units in Map Order (Game Options switch) (F73) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f73)
- Labor Advisor counted the new experts under the wrong professions (B55) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b55)
- Cacao to Chocolate chain (F62) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f62)
- Module code is 8086-clean (no 386 address forms) (T34) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t34)
- Export-chain workshops as founding choices (F70) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f70)
- Thinned forests and Oasis irrigation (F75) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f75)
- In-game jukebox (F76) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f76)
- Native raids burn every house; the Carpenter's Yard (F77) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f77)
- Tar chain levels: Tar Burner's House, Tar Works, Naval Stores Factory (F80) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f80)
- The Continental Congress chamber and 65 full-length fathers (F49) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f49)
- Tabs in the build list, the profession menu and the Train list (F78) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f78)
- Leader portraits for the eight powers (F13d)
- Meetings with the new powers show blank king and country names (B56) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b56)
- Founding Father selection screen in the game's own look (F79) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f79)
- Goods in the original's order on the goods bars (F71) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f71)
- Paged goods lists in the display order (F71b)
- Colony and Trade Reports in the display order (F71c)
- Map square info lists the new crops' yields on plain squares (B59) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b59)
- The jukebox is empty (B57) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b57)
- The jukebox's Silence setting does nothing (B58) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b58)
- Portugal's mission cross is black (B61) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b61)
- Cossack plunder 5%, at most 50 gold (F87) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f87)
- The 1492 audience greets a Russian player with the Tsar (F81) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f81)
- The new skills' names follow the game's skill / expert pattern (B60) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b60)
- The unique land units' Colonopedia pages show the foot and the mounted unit (B62) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b62)
- The unique units' Colonopedia pages without purchase and production costs (B63) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b63)
- A destroyed village's muskets stay with the tribe (R21b)
- Natives offer tiny 2-ton gifts when your storage is nearly full (R22) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r22)
- Trade Founding Fathers' effects (F44) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f44)
- Portugal, Russia, Denmark and Sweden have no banner in the throne room (B64) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b64)
- Module cache leaked across a program handover (B65) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b65)
- Audience with the King (F11) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f11)
- Peaceful independence path (F4) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f4)
- Exploration Founding Fathers' effects (F45) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f45)
- Military Founding Fathers' effects (F46) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f46)
- Political Founding Fathers' effects (F47) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f47)
- Religious Founding Fathers' effects (F48) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f48)
- Dye chain: a Dyemaker's House level (F82) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f82)
- The father's biography on the Founding Father screen (F83) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f83)
- Entering an unmet village or colony keeps the unit's remaining moves (F84) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f84)
- Choose the colony square's secondary crop (F85) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f85)
- Carolean Infantry: stronger, attack bonus 20% (F86) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f86)
- Upper memory room for the rel53 batch (T37) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t37)
- reserve_space can lower IMG_LO for a low block (T38) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t38)
- Small and Normal map sizes (stage 1) (F10) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f10)
- Quieter notifications: a Messages list in Game Options (Q7) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q7)
- Hovering over a unit shows its route (F89) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f89)
- Founding Father figures: one body height, 19 redrawn (F91) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f91)
- Upper memory room for Large maps and the fathers rebalance (T39) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t39)
- Large maps (70 x 90) (F10b)
- Founding Fathers rebalance (first pass) (F90) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f90)
- Founding Fathers balance, second pass (F92) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f92)
- Distinct Founding Father figures (F93) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f93)
- Education Adviser report (Q12) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q12)
- Production Adviser report (Q12b)
- Naval Adviser report redrawn (Q12c)
- Save names for Portugal / Russia / Denmark / Sweden games (B66) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b66)
- Founding Father screen: the effect in the small font (F94) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f94)
- Congress offices: seven officers, the sitting after each election, foreign trade (F95a)
- Congress offices: the Treasurer's factories and Custom House, the President's Declaration (F95b)
- Congress offices: Continentals, the postal network, the Cathedral, the colleges (F95c)
- Crash memory dump for troubleshooting (T41) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t41)
- Smarter merge tests: only what the changes touch; full suite on request (T42) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t42)
- Free up memory for the next big features (T43) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t43)
- Test game windows stay behind other windows (T46) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t46)
- rel59 gate: 8 failing suites triaged and fixed before promotion (T47) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t47)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel60 (2026-11-14)

Changes since rel59 (work released in rel60, 26 items):

#### Stability & saves
- End of Turn threw the game back to the intro logo, then a hard crash (Russia, Spring 1506) (B87) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b87)

#### Ships & movement
- Attach for every land unit, Convoy as an order of its own (F109) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f109)

#### Natives & missions
- The Arawak hold the lower Amazon and South America's north coast (F110) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f110)
- Leader portraits for the four new tribes (F112) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f112)
- The Mapuche and the Guarani take over villages on the original America map (CPM9) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm9)

#### Colonies & production
- Colony screen: two quarters with room for two more building chains (T44) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t44)
- Profession menu: the new field jobs had no yield off a square (B88) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b88)
- Profession menu: the new workshop jobs show what they would make (CPM5) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm5)
- Jeweller: Silver into Jewellery (F100) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f100)
- Rancher: works the Stable for more horses (F102) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f102)
- Foreman: boosts the whole colony's production (F103) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f103)

#### AI & diplomacy
- Stronger computer powers (stage 1: expansion and fair founders) (F58) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f58)

#### Interface & information
- Dragging a colonist over the empty Warehouse spot popped 'Build a Warehouse' and dropped the drag (B86) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b86)
- Audience with the King: shown in the throne room (B89) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b89)
- Profession menu: the professions in the order of the goods bar (F108) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f108)
- Founding Father selection: no office name on the portraits (F114) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f114)

#### Map generation
- Map Editor: Large maps and the new bonuses (stages 1 to 3) (F10f)
- Map Editor: place villages and arrival squares (CPM3) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm3)
- The game refuses a map larger than 70 x 90 with a clear message (CPM12) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm12)
- Maps smaller than 48 x 60 are checked (CPM14) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm14)

#### Nations & big features
- Each nation's America has a name in its own language (F111) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f111)
- Nation select: a click on a nation's flag only moves the highlight (F113) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f113)

#### Testing
- Conventional memory: free room for the waiting cards (CPM11) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm11)
- Release merge: run the generators side by side and the four checks once per batch (CPM7) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm7)
- rel60 gate: t41emu and cpm3 fail on the merged build (CPM16) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm16)
- Guides: working parallel streams without conflicts, and how to add each kind of content (CPM2) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm2)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel62 (2026-11-14)

Changes since rel60 (work released in rel61 to rel62, 4 items):

#### Colonies & production
- Craftsman: Ore and Lumber into Trade Goods (F101) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f101)
- Goods list: room for twelve extra goods (needed for Gold and Coinage) (CPM10) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm10)

#### Map generation
- Map Editor test f10f: 'bonuses, loaded again' sometimes draws one square more than expected (CPM17) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm17)

#### Testing
- Upper memory: room for the wider goods list and the next chains (CPM13) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm13)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel63 (2026-11-15)

Changes since rel62 (work released in rel63, 2 items):

#### REF & independence
- Computer powers fight their own War of Independence (F3 stage 2: one war at a time) (F3b)

#### AI & diplomacy
- Attitude between the European powers (CPM21 stage 1) (CPM22) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm22)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel64 (2026-11-15)

Changes since rel63 (work released in rel64, 1 items):

#### Nations & big features
- Hot-seat multiplayer, stage 1: 2-8 human powers on one PC (F8) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f8)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel65 (2026-11-15)

Changes since rel64 (work released in rel65, 1 items):

#### Colonies & production
- Gold and Coinage: a gold resource, the Moneyer and the Mint line; the Silver Miner renamed (CPM8) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm8)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel66 (2026-11-16)

Changes since rel65 (work released in rel66, 2 items):

#### REF & independence
- Intervention force for every rebel, human or computer (CPM20) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm20)

#### Testing
- Custom art survey: what the mod drew, and how a hand-painted piece comes back (CPM15) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm15)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel67 (2026-11-16)

Changes since rel66 (work released in rel67, 7 items):

#### Colonies & production
- The Expert Teacher costs 2400 to train in Europe (CPM41) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm41)
- The Mail button in every colony (CPM37) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm37)
- Postal Service options unlock by the network's best postal building (CPM38) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm38)

#### AI & diplomacy
- Eight powers' expansion: more colonies and an earlier second colony (steps 1-5) (F13c)

#### Interface & information
- Goods bar: no hover label on the spinner or an empty box (CPM23) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm23)
- Nation Select: the coloured frame follows the selected nation (CPM26) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm26)

#### Nations & big features
- Russia sees no 'Discovery of the Pacific Ocean' woodcut (CPM28) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm28)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel68 (2026-11-16)

Changes since rel67 (work released in rel68, 3 items):

#### Ships & movement
- Go To preview for the square next to the unit (CPM29) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm29)
- Go To preview no longer hides units (CPM30) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm30)

#### Testing
- ColDump's crash watch ends with the game (CPM44) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm44)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel69 (2026-11-16)

Changes since rel68 (work released in rel69, 9 items):

#### Colonies & production
- Expert names by one rule (Head Teacher, Head Postmaster, Master Foreman, Expert planters) (CPM40) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm40)
- Colony screen: buildings stop 1 pixel short of the screen edge (CPM60) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm60)
- Colony screen: the Mail tab's explanation in white, with links (CPM55) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm55)

#### AI & diplomacy
- Computer powers found their first colony early on a site with forest (CPM34) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm34)

#### Interface & information
- Colonizopedia: the new goods' conversion line in the original yellow style (CPM56) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm56)
- Colonizopedia: Trade Goods shows the Craftsman and its base goods (CPM57) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm57)
- Goods bar keys: Enter / Up / Down change row and keep the box, Left / Right round the row (CPM58) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm58)

#### Nations & big features
- Hot-seat: every Human power is asked its own leader name (CPM54) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm54)

#### Testing
- Custom art export for hand redraw, and the way back in (CPM45) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm45)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel71 (2026-11-18)

Changes since rel69 (work released in rel70 to rel71, 21 items):

#### Stability & saves
- Turn skipped, the date stuck after Spring 1539 (game_loop's code changed in memory) (CPM81) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm81)
- rel70 gate: f30, f73, r3 and t21b fail (CPM110) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm110)

#### Colonies & production
- Unit upkeep in gold each turn (CPM62) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm62)
- The Well line (Well, Cistern, Aqueduct) (CPM59) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm59)

#### Europe, taxes & the Crown
- Trade at allied powers' home ports (CPM42) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm42)

#### AI & diplomacy
- Computer player's Merchantman sails in circles after it loses its colony (CPM73) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm73)

#### Interface & information
- The Colony Adviser explains a disloyal colonist's refusal (CPM68) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm68)
- Spectate (CPM31) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm31)
- Sound switches in the Jukebox (CPM32) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm32)
- Message Options (CPM33) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm33)
- Foreign units flash into view in the fog during the computer turn (CPM86) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm86)
- Religious Adviser reworked: crosses needed, next immigrant, per-colony churches (CPM46) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm46)
- Labor Adviser reworked: a 'where colonists work' first page (CPM47) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm47)
- Colony Adviser reworked: one screen, a row per colony (CPM48) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm48)
- Main title screen redone, with carved signboards and the mod version (CPM51) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm51)

#### Founding Fathers
- Peter Minuit made native land free (no totems, no prompt) (CPM101) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm101)

#### Testing
- Module directory room for 64 modules (CPM80) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm80)
- Room for more buildings: ids past 64 and table rows past 62 (CPM66) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm66)
- Catch stale layouts and missing space reservations before merge (CPM108) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm108)
- Every game run gets its own TEMP, working folder and profile folder, kept with the results (CPM109) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm109)
- Test DOSBox windows are shown by default, also outside hub jobs (CPM106) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm106)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel81 (2026-11-22)

Changes since rel71 (work released in rel72 to rel81, 50 items):

#### Stability & saves
- End of a round dropped the game back to the intro (rel72-preview2) (CPM135) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm135)
- rel73-preview1: two hard crashes (code-damage guard on the map, invalid opcode in the colony screen) (CPM143) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm143)

#### Combat
- Taking a colony from a power in debt handed the debt to the captor (CPM125) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm125)
- A nation's only colony gets a defence bonus, so early aggression is harder (CPM128) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm128)

#### Natives & missions
- Native villages teach too narrow a range of skills (Resin Tapper at 5 of 5 villages) (CPM74) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm74)

#### Trade routes & wagons
- Load (L) tops up a part-filled hold instead of saying the holds are full (CPM91) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm91)

#### Colonies & production
- Thinning a forest or founding a colony on one asks first when a bonus would move away (CPM82) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm82)
- Every pioneer action that would remove a bonus asks for confirmation (CPM83) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm83)

#### AI & diplomacy
- Computer powers start with more units on higher difficulties (CPM127) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm127)

#### Interface & information
- Skip Turn can be undone by clicking the unit again (CPM90) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm90)
- The turn's price changes in Europe are listed together in one box (CPM97) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm97)

#### Founding Fathers
- Founding Father selection: the Confirm? frame confirms, and a white box marks the chosen candidate (CPM98) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm98)
- The Foreign Affairs adviser lists the Founding Fathers the computer powers elected, in one box (CPM95) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm95)

#### Testing
- No local paths in tracked files; ComfyUI for the art scripts from the hub node (CPM65) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm65)
- Crash watch: record player input so crashes can be replayed (CPM113) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm113)
- ColDump keeps a log of the player's actions so a game can be replayed (CPM88) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm88)
- ColDump shows its version in the tray tooltip and right-click menu (CPM89) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm89)
- Exact replay from launch: the watch records the whole game and copies the saves before it starts (CPM139) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm139)
- Gate preflight: run the three regen checks in parallel and reuse a passed result (CPM131) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm131)
- Replay: per-turn state hash and save image beside the input log (CPM114) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm114)
- Stream gates use the open release's integration base as since, not master (CPM132) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm132)
- Harness and DOSBox config edits pick a representative in-game set in stream gates (CPM133) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm133)

#### Changes
- reserve_space: the X1 room line ignores the boot area (CPM119) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm119)
- Gates skip the retry phase when many suites fail (CPM134) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm134)
- integrate.py: per-item regen fails a branch that shifts the low blocks (CPM122) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm122)
- Smart gate selects t25reloc when a branch declares reloc_ok hits (CPM87) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm87)
- ColDump reports flag game code changed in memory (CPM85) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm85)
- f6b34 is flaky: a colonist sometimes leaves the docks unarmed (CPM136) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm136)
- Autosave rotation deleted a missing COLONY14 (CPM84) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm84)
- Disloyal mark: no leftover bar on the blink; top right of the unit tile (CPM75) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm75)
- Colony screen: selection box left below the stockade (CPM76) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm76)
- Jeweller's House as a colony founding choice (CPM104) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm104)
- Colonizopedia: the Mail article in sections (CPM102) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm102)
- A computer power that loses its last colony comes back from Europe (CPM126) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm126)
- War of Succession transfer clears the loser's CPM126 slot (CPM144) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm144)
- Colony screen: no 'Trees' tooltip over the trees (CPM78) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm78)
- Rebellion messages show the military adviser portrait (CPM129) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm129)
- Ships told to go to Europe do not head for the nearest High Seas (CPM153) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm153)
- Cheat: edit a colony's buildings (CPM197) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm197)
- Cheat: edit terrain (CPM198) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm198)
- Hard crash from professions menu again (CPM202) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm202)
- ColDump replay: @UNITFLAG box after the turn-2 START snapshot (CPM124) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm124)
- Load cargo (L) fills part-filled holds before taking the most valuable good (CPM176) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm176)
- Native Mail correspondence counts only tribes 0-7 (F99 tribes 8-11 missed) (CPM147) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm147)
- New orders are hidden in View Mode (Postal Network, Dig Irrigation) (CPM159) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm159)
- Support mousewheel scrolling (CPM196) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm196)
- Colony screen: Next and Previous buttons cycle between the colonies (CPM193) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm193)
- Colonizopedia terrain entries: Irrigation and Thinning bonuses written like the others (CPM181) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm181)
- Mini jukebox from a music-note icon by the Colonizopedia button (CPM187) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm187)
- Dragging goods from the colony's goods bar added a byte into low memory (CPM220) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm220)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel82 (2026-11-23)

Changes since rel81 (work released in rel82, 3 items):

#### Changes
- A selection box dragged around nothing unselected the unit (CPM173) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm173)
- The Naval Adviser warns of a ship idle in Europe at the end of a turn (CPM194) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm194)
- Jukebox: natural variation of the MIDI songs (CPM195) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm195)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel83 (2026-11-23)

Changes since rel82 (work released in rel83, 3 items):

#### Changes
- Postal Adviser report (CPM39) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm39)
- Create Unit cheat: the units the mod added (CPM199) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm199)
- Terrain changes stay hidden until the tile is seen again (CPM175) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm175)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel84 (2026-11-23)

Changes since rel83 (work released in rel84, 3 items):

#### Changes
- tools/hub_plugin.py: add GATE and gate_args (CPM215) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm215)
- Postal texts: @POSTUNIT and @POSTSERVE no longer match the Mail code (CPM146) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm146)
- Indian Adviser reworked: a row per tribe with villages, missions, mood and arms (CPM49) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm49)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel85 (2026-11-23)

Changes since rel84 (work released in rel85, 8 items):

#### Changes
- Intro: the drum track keeps playing under the flag-planting music (CPM93) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm93)
- The combined popups should have newlines and highlight (CPM151) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm151)
- Price changes and foreign FF elections on new lines, highlighted (CPM154) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm154)
- msgkeys suite counts DEBUG.TXT keys as GAME.TXT keys (CPM224) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm224)
- Foreign Affairs reworked: all 8 powers on one screen (CPM50) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm50)
- Foreign Affairs: drop the old per-power pages after the overview (CPM232) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm232)
- A colony adviser popup when captured units and colonies become loyal (CPM164) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm164)
- Loadable module table: raise MAX_MODULES (CPM227) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm227)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel86 (2026-11-23)

Changes since rel85 (work released in rel86, 3 items):

#### Ships & movement
- Units path past unexplored terrain when the cost is the same (CPM152) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm152)

#### Interface & information
- Foreign Affairs overview: a Founding Fathers count per power (CPM236) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm236)

#### Testing
- cpm227space check 3 fails on every branch since rel85 (CPM240) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm240)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel87 (2026-11-23)

Changes since rel86 (work released in rel87, 2 items):

#### Interface & information
- A divider between Center View and Show Borders (CPM167) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm167)
- A divider between Spectate and Retire (CPM169) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm169)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel88 (2026-11-24)

Changes since rel87 (work released in rel88, 2 items):

#### Interface & information
- The no-unit Attach / Convoy message has the explorer adviser (CPM172) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm172)

#### Testing
- The patcher installs ColDump and starts the crash watch from GOG Galaxy or Steam (CPM251) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm251)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

From rel88 the patcher also installs ColDump, the crash report tool. With the two boxes ticked (the default) it adds a "Colonization mod" shortcut that starts the crash watch and the game, and a small Windows start-up helper that starts the watch when the game is launched from GOG Galaxy or Steam. Untick them to skip either; Restore removes them again.

## rel89 (2026-11-25)

Changes since rel88 (work released in rel89, 2 items):

#### Natives & missions
- Villages no longer offer a map that would mostly show explored land (CPM161) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm161)

#### Interface & information
- Colony names that run into each other are truncated on the map (CPM163) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm163)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel90 (2026-11-25)

Changes since rel89 (work released in rel90, 2 items):

#### Combat
- Combat sound effects sound closer to the base game (CPM160)

#### Natives & missions
- The game asks before a village trains a Scout as a Seasoned Scout (CPM185)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel92 (2026-11-27)

Changes since rel90 (work released in rel91 and rel92, 4 items):

#### Natives & missions
- Villages show their skill once a colonist was sent to learn it (CPM165)

#### Interface & information
- Every 'Indian' is changed to 'Native' (CPM190)

#### Colonies & production
- Unit maintenance starts only after the first colony is founded (CPM162)

#### Map generation
- Large Americas: the powers' starting places are spread out (CPM186)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel94 (2026-11-27)

Changes since rel92 (work released in rel93 and rel94, 3 items):

#### Interface & information
- Profession menu in three tabs: Commons and Fields, Trades, Units (CPM177)

#### Colonies & production
- Revolt risk indicator for colonies with disloyal colonists, on the colony screen and the map info panel (CPM69)

#### Stability & saves
- The Resin Tapper no longer disappears (CPM258)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel95 (2026-11-28)

Changes since rel94 (work released in rel95, 2 items):

#### Founding Fathers
- Jan de Witt: the unlock bonus moves to the Continental Congress office and de Witt gets a new bonus (CPM238) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm238)

#### Interface & information
- The F6 Colony Adviser report shows the current screens again (CPM274)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel96 (2026-11-28)

Changes since rel95 (work released in rel96, 2 items):

#### Testing
- Gate map: the CPM152 generator maps to a suite (CPM239)
- f4emu test: a call into an overlay without a handler (CPM272)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel97 (2026-11-29)

Changes since rel96 (work released in rel97, 3 items):

#### Interface & information
- Europe screen: hovering goods no longer briefly changes the price spacing (CPM275)
- Army Report: forgotten units are marked, with their orders in red and the turns waited (CPM270)

#### Nations & big features
- LAN turns: simultaneous orders and an end of turn that waits for all (CPM211)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel98 (2026-11-29)

Changes since rel97 (work released in rel98, 2 items):

#### Combat
- Sound effects play again: combat, fortification, the building-complete cheer and the cavalry attack (CPM278)

#### Colonies & production
- Chain field jobs: a colonist moved from a building to Indigo Planter, Cacao Planter or Resin Tapper through the tile menu is placed on a square (CPM283)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel101 (2026-12-02)

Changes since rel98 (work released in rel99, rel100 and rel101, 7 items):

#### Natives & missions
- Native villages mostly teach the expert for the bonus resource beside them (CPM105)

#### Colonies & production
- Chain field job from a building: the colonist gets a square via the job menu (CPM273)
- Clicking a Cacao Planter then a Farmer in the field no longer makes a temporary copy of the colonist in another field (CPM287)

#### Interface & information
- F60 dispatcher entries e_pedia, e_pgoods and uthln call RTLink stubs with the game's BP (CPM204)

#### Testing
- t44 'newb' test: Zoom to colony showed the docks quarter instead of the luxury quarter (CPM117) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm117)
- cpm198 test: case 3 Hills read the wrong value once (CPM228) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm228)
- Release previews: every release again gets a preview copy for play testing (CPM285)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel104 (2026-12-03)

Changes since rel101 (work released in rel102, rel103 and rel104, 8 items):

#### Colonies & production
- Postal network: a first Service unit may go to a lone Post Office's own route group (CPM225) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm225)

#### Europe, taxes & the Crown
- Text fix: 'Russians' where the plural is needed, not 'Russian' (CPM281)

#### AI & diplomacy
- Foreign Affairs relations: an 8x8 grid with names and flags; click a value for its reasons (CPM295)

#### Interface & information
- Retire goes to the main menu after the score is shown (CPM170)
- Foreign scouting reports only about powers and tribes already met (CPM188) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm188)

#### Map generation
- A map file 60 or fewer squares wide and over 72 rows tall no longer overruns the AI grids (CPM250)

#### Testing
- Art rule: no green on drawn units, which are hard to see on green terrain (CPM263)
- The release gate reports master's own failing tests apart, so a release is not failed for them (CPM290)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel105 (2026-12-03)

Changes since rel104 (work released in rel105, 1 item):

#### Ships & movement
- The go-to preview no longer reveals hidden units under the fog of war by routing around them (CPM300)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel107 (2026-12-03)

Changes since rel105 (work released in rel106 and rel107, 2 items):

#### Interface & information
- Foreign relations popups grouped, on new lines, highlighted (CPM155) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm155)

#### Testing
- One script that brings a card branch up to the open integ/relNN unattended, for the hub's rebase job (HUB650, D144) (CPM289)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel109 (2026-12-04)

Changes since rel107 (work released in rel108 and rel109, 3 items):

#### Ships & movement
- Fixed: Held go-to order over unexplored terrain removes the preview trail (CPM299)

#### Other changes
- Port HUB672's bundled colplus plugin change: the release preview step is a preview-copy job (preview_job, build + machine args) into the project's own plugin (CPM291)
- Fixed: Caravel loops between two tiles and never reaches the port (Fort Nya Elfsborg to Nya Gothenborg) (CPM284)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel110 (2026-12-04)

Changes since rel109 (work released in rel110, 2 items):

#### Natives & missions
- Colonizopedia: a Native Tribes page with each tribe's leader and history (CPM103)

#### Other changes
- Fixed: F61 build box e_nsline calls RTLink stubs with the game's BP (CPM202 pattern) (CPM271)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel113 (2026-12-04)

Changes since rel110 (work released in rel111, rel112 and rel113, 8 items):

#### Combat
- Captured Veterans keep veterancy, with 10 extra turns of disloyalty (CPM303) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm303)

#### Ships & movement
- Fixed: Go-to preview: no cross for a loaded ship ordered to a port or the shore (CPM301)
- Fixed: Go-to preview: no cross for a loaded ship ordered to a port or the shore (CPM301)

#### Natives & missions
- Native Allies get the same colony production bonuses and maluses as converts (CPM305)

#### Interface & information
- Army Upkeep as a proper report (CPM189)
- Colony button bugs (CPM234)
- A Quit button at the bottom right of the main menu (CPM171)

#### Map generation
- Fixed: Too many native villages spawn, especially on Large America (CPM306)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel115 (2026-12-04)

Changes since rel113 (work released in rel114 and rel115, 4 items):

#### Colonies & production
- The first colony gets a free Town Hall (CPM313)

#### AI & diplomacy
- Computer powers explore ruins near their settlements (CPM317)

#### Interface & information
- Fixed: Foreign Affairs report shows wrong values (65535K gold, 254% tax, 1% rebellion) (CPM294)

#### Other changes
- Fixed: Hover route of a Go To unit is planned over the hidden map (CPM346)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel116 (2026-12-05)

Changes since rel115 (work released in rel116, 1 item):

#### Interface & information
- Fixed: Colony screen: Stable/Warehouse sits too low, sprite and selection box leave stray pixels (CPM293)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel117 (2026-12-05)

Changes since rel116 (work released in rel117, 3 items):

#### Combat
- Spanish, Russian and Swedish unique land units are an upgrade above Veterans (CPM302) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm302)

#### Colonies & production
- Huntsman cabin terrain improvement (CPM179)

#### Interface & information
- Selecting another nation's tile shows a breakdown of the units there (CPM311)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel118 (2026-12-05)

Changes since rel117 (work released in rel118, 4 items):

#### Stability & saves
- Fixed: q25emu is red on master rel114: @MISC14 is 541 characters (limit 526) (CPM381)

#### Colonies & production
- Found colonies on Mountains: 80 Tools, a warning popup, several turns (CPM314)

#### Interface & information
- Fixed: Religious adviser: the crosses are not visible (CPM298)

#### Testing
- Free upper memory for new resident hooks (none left on integ/rel113) (CPM353) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm353)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel119 (2026-12-05)

Changes since rel118 (work released in rel119, 2 items):

#### Interface & information
- Fixed: Religious Adviser: 'Religious unrest in' names the home nation, not the colonial nation (CPM392) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm392)

#### Map generation
- What new terrain the DOS game can hold: terrain codes, map format, tiles, saves and AI (CPM431)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel120 (2026-12-05)

Changes since rel119 (work released in rel120, 1 item):

#### Stability & saves
- Fixed: hard crash during the computer powers' turn (overlay manager error) (CPM451) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm451)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel123 (2026-12-06)

Changes since rel120 (work released in rel121 and rel123, 15 items):

#### Stability & saves
- Fixed: f76 silence_gp test is flaky: polls between the song's end and the gap counter being set (CPM219)

#### REF & independence
- Fixed: War check (B6's edit at 0x2F4EE) leaves a stray 'push bx': SI and DI are wrong after it (CPM221) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm221)

#### Colonies & production
- Huntsman profession; Farmers lose the bonus on game (CPM180)
- Fixed: Terrain 04h mark stays on a square after a later Clear Forest (CPM118) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm118)
- Colony screen: hovering a good shows its price in Europe (CPM276)

#### Europe, taxes & the Crown
- Old king figure as the courtier beside Audience messages in the Europe dock (CPM107)

#### AI & diplomacy
- Deeper diplomacy between European powers (CPM21) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm21)

#### Interface & information
- Fixed: Text drawer drops '%': Colonizopedia and postal texts show '+50 hammers' instead of '+50%' (CPM63) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm63)
- Other Attach/Convoy refusals with the explorer adviser? (CPM252) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm252)

#### Nations & big features
- LAN survey: are the turn loop, random numbers and AI the same on two machines (CPM209)

#### Other changes
- Fixed: Scrollwheel doesn't work (DOSBox Staging) (CPM233) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm233)

#### Testing
- f75 test flake: a second migrated site (44,14) appeared once (CPM49 branch gate) (CPM230) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm230)
- cpm102 test flake: Game Concepts 'Mail' row 11 text not in RAM once (rel85 release gate) (CPM237) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm237)
- cpm129 test flake: one message box without an adviser face (cpm129_box_49, 38 boxes, 36 military) in a gate (CPM247) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm247)
- Flaky f10: Small map generated too few villages once (418 land, 28 villages) in the rel87 gate (CPM249) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm249)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel124 (2026-12-07)

Changes since rel123 (work released in rel124, 5 items):

#### Stability & saves
- Fixed: Round check runs inside a transient module: CPM126's colony-founding hooks are refused, and its return founds nothing once they run (CPM465) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm465)

#### AI & diplomacy
- Fixed: Foreign Affairs: no attitude values for unmet powers, and only once a Secretary of Foreign Affairs is elected (CPM393) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm393)

#### Other changes
- Fixed: cpm84 and cpm139 fail on game master in a desktop suite job (Staging autosaves never come; replay_exact finds no PATCHES.json) (CPM464) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm464)

#### Testing
- Fixed: Soak test f10d waits hours on a crashed game: a hung DOSBox holds the game lane (CPM454) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm454)
- Completed Work builds as a standalone public page, with the public checks (CPM457) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm457)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel125 (2026-12-07)

Changes since rel124 (work released in rel125, 1 item):

#### Colonies & production
- Colony screen: room for new building lots (CPM59, CPM61, CPM70) (CPM72) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm72)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel126 (2026-12-07)

Changes since rel125 (work released in rel126, 1 item):

#### Audio
- Fixed: Jukebox: event music does not interrupt a song that already interrupted another (CPM403) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm403)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel127 (2026-12-07)

Changes since rel126 (work released in rel127, 4 items):

#### Natives & missions
- Fixed: Village skills: find why Dragoon is offered and keep every draw and name teachable (CPM388) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm388)

#### Colonies & production
- Master Carpenter and Blacksmith work Trade Goods as experts (CPM316) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm316)

#### Founding Fathers
- Fixed: Founding Fathers report: no nation named for unmet powers, and only with a Secretary of Foreign Affairs (CPM396) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm396)

#### Audio
- Fixed: Jukebox: name the three 'Unused Anthem' tracks after what they are (CPM409) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm409)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel128 (2026-12-07)

Changes since rel127 (work released in rel128, 1 item):

#### Audio
- Fixed: Jukebox: Washington Artillery March (2) is a duplicate of the first (CPM410) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm410)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel129 (2026-12-08)

Changes since rel128 (work released in rel129, 3 items):

#### Natives & missions
- Fixed: Village skills: correct existing saves and prove offer, panel and taught skill agree (CPM430) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm430)

#### Interface & information
- Default DOSBox configurations (0.74, Staging, X): fullscreen with a smooth pixel scaler (CPM452) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm452)

#### Testing
- universal-modder PR: all the reverse engineering learnings from Colonization (CPM458) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm458)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel130 (2026-12-08)

Changes since rel129 (work released in rel130, 2 items):

#### Interface & information
- Wars between powers: notification in the new grouped format (CPM390) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm390)

#### Other changes
- Fixed: Jukebox: after an event tune the resumed album song keeps the event's album, so the album goes on with event tunes (CPM442) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm442)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel131 (2026-12-08)

Changes since rel130 (work released in rel131, 3 items):

#### Colonies & production
- Disloyal colonists outside a colony may defect back to their former nation (CPM71) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm71)
- Goods list: room for more extra goods (Fish split from Food for CPM70) (CPM79) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm79)

#### Testing
- check_space fails: modules f26 and f43 differ from their space ledger records (CPM383)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel132 (2026-12-09)

Changes since rel131 (work released in rel132, 2 items):

#### Other changes
- Public roadmap page of the major and minor changes planned for Colonization+ (CPM476) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm476)
- Fixed: Edit terrain cheat does nothing: it loops back into the Edit terrain menu (CPM481) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm481)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel133 (2026-12-09)

Changes since rel132 (work released in rel133, 3 items):

#### Stability & saves
- Fixed: ColDump writes an empty mod_version: fix it and record the game program hash (CPM500) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm500)
- Fixed: Crash at DEA3:0000: find the crashed build and the cause, replay the session (CPM499) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm499)

#### Ships & movement
- Fixed: Path preview sometimes differs from the path the unit takes (CPM491) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm491)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel135 (2026-12-10)

Changes since rel133 (work released in rel134 and rel135, 3 items):

#### Stability & saves
- Fixed: Fix the cause of the DEA3:0000 invalid opcode crash, with a regression test (CPM501) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm501)

#### Interface & information
- Game menu: Colonization Score above Retire, without its F10 shortcut (CPM394) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm394)

#### Other changes
- Public roadmap page of the major and minor changes planned for Colonization+ (CPM476) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm476)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel137 (2026-12-12)

Changes since rel135 (work released in rel136 and rel137, 2 items):

#### Ships & movement
- Pathfinding is very slow: measure it and choose the fix (CPM492) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm492)

#### Colonies & production
- Fixed: New goods are missing from the production summary (CPM471) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm471)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## rel138 (2026-12-13)

Changes since rel137 (work released in rel138, 2 items):

#### Interface & information
- Fixed: Main menu: the Hall of Fame medal is off-centre from the rest of the logo (CPM427) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm427)

#### Other changes
- Edit buildings cheat when a colony is highlighted (CPM483) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm483)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.139 (2026-12-13)

Changes since rel138 (work released in snapshot-0.139, 2 items):

#### Stability & saves
- Fixed: Crash at DEA3:0000: find the crashed build and the cause, replay the session (CPM499) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm499)

#### Natives & missions
- cpm388emu survey moves villages in a stale copy of the village array (54ECh), so it redraws one village only (CPM480) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm480)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.140 (2026-12-14)

Changes since snapshot-0.139 (work released in snapshot-0.140, 8 items):

#### Stability & saves
- Fixed: t41emu fails on master: the dump reader no longer names the error hook address as the T41 block (CPM504) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm504)
- Change coldump icon to the Customize game compass (CPM513) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm513)

#### Colonies & production
- Fixed: Colony screen: the Foreman can only be pressed on the left 2 px of the figure (CPM378) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm378)

#### AI & diplomacy
- Returning computer power may land on a Mountains site: its colony stands only three turns later (CPM498) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm498)

#### Interface & information
- Rename 'European Status' to 'Europe (Port)' (CPM417) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm417)

#### Audio
- Fixed: Jukebox: switching Event Music off stops all music (CPM401) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm401)

#### Other changes
- Staging tests that click (cpm139_staging, cpm88, player_conf) may miss at a display scale other than 100 %: check and drive them by keyboard or map clicks right (CPM469) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm469)

#### Testing
- Flaky f10: Small map generated too few villages once (418 land, 28 villages) in the rel87 gate (CPM249) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm249)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.141 (2026-12-14)

Changes since snapshot-0.140 (work released in snapshot-0.141, 1 item):

#### Other changes
- Random maps: sea lanes reach closer to the west coast instead of a thin strip (CPM489) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm489)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.142 (2026-12-14)

Changes since snapshot-0.141 (work released in snapshot-0.142, 1 item):

#### Interface & information
- Fixed: Labor adviser: no plural s on unit types under 'Outside colonies:' (CPM296) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm296)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.143 (2026-12-14)

Changes since snapshot-0.142 (work released in snapshot-0.143, 1 item):

#### Natives & missions
- Emulated save / load (q9_emu_test, savload) reads N8's chunk 27 pieces from the wrong segment: Q9 slots 84-127 and VALARM (CPM484) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm484)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.144 (2026-12-14)

Changes since snapshot-0.143 (work released in snapshot-0.144, 2 items):

#### Audio
- Jukebox: a song never comes back within 4 songs (shuffle and normal play) (CPM402) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm402)

#### Other changes
- Production panel: shortfall marks for the mod's manufactured goods (input missing) (CPM505) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm505)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.145 (2026-12-15)

Changes since snapshot-0.144 (work released in snapshot-0.145, 1 item):

#### Europe, taxes & the Crown
- Last ship sunk: the King sends a Caravel and a loaned Frigate for a 10% tax rise (CPM510) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm510)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.146 (2026-12-15)

Changes since snapshot-0.145 (work released in snapshot-0.146, 1 item):

#### Combat
- Captured units keep their origin nation and are loyal at once if recaptured (CPM309) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm309)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.147 (2026-12-15)

Changes since snapshot-0.146 (work released in snapshot-0.147, 4 items):

#### Stability & saves
- t22emu fails on master: the big save-block checks 2-4 (BIGBLOK! test value not loaded, re-save changes the known chunks) (CPM534) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm534)

#### Colonies & production
- Fixed: War session: the stack keeps only 726 bytes unused above its limit (the memory rule wants 1,024) (CPM496) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm496)

#### Other changes
- Fixed: cpm430emu writes village records that the test harness overwrites before the game runs, so the reported square is never tested (CPM506) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm506)

#### Testing
- Default scaler advinterp3x in every DOSBox configuration (CPM509) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm509)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.148 (2026-12-15)

Changes since snapshot-0.147 (work released in snapshot-0.148, 1 item):

#### Other changes
- Replacement ships (CPM510 follow-up): sinking-only trigger, no disbanding of the loaned Frigate, harbour lock for a recalled Frigate (CPM529) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm529)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.149 (2026-12-17)

Changes since snapshot-0.148 (work released in snapshot-0.149, 4 items):

#### Ships & movement
- Pathfinder: restore close_move's target cache safely (B15 done right) (CPM522) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm522)

#### Natives & missions
- A small colonist picture beside the skill a village teaches (CPM157)
- Fixed: Village trade wants aren't updated after trading (CPM511) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm511)

#### Audio
- Jukebox: the scroll wheel scrolls the album and song lists (CPM405) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm405)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.150 (2026-12-17)

Changes since snapshot-0.149 (work released in snapshot-0.150, 3 items):

#### Interface & information
- Route previews: the path search is slow on long routes (about 1.6 s for a 61-square sea route) (CPM443)

#### Other changes
- Army Report part 2: armies by territory, per unit with orders, click to focus (CPM269)
- Game side of the no-snapshot-on-a-broken-test rule: the release gate runs the known failing tests; promote refuses tests red on master (CPM545)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.151 (2026-12-19)

Changes since snapshot-0.146 (work released in snapshot-0.147, snapshot-0.148, snapshot-0.149, snapshot-0.150 and snapshot-0.151, 20 items):

#### Stability & saves
- t22emu fails on master: the big save-block checks 2-4 (BIGBLOK! test value not loaded, re-save changes the known chunks) (CPM534) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm534)

#### Ships & movement
- Pathfinder: restore close_move's target cache safely (B15 done right) (CPM522) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm522)
- G-tx: terrain-extension code in SEENX bits 4-7 (groundwork for CPM434, CPM436, CPM432) (CPM479) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm479)

#### Natives & missions
- A small colonist picture beside the skill a village teaches (CPM157)
- Fixed: Village trade wants aren't updated after trading (CPM511) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm511)

#### Colonies & production
- Fixed: War session: the stack keeps only 726 bytes unused above its limit (the memory rule wants 1,024) (CPM496) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm496)

#### Interface & information
- Route previews: the path search is slow on long routes (about 1.6 s for a 61-square sea route) (CPM443)
- Remove the Terrain Information report; right-click a terrain square in View Mode shows it (CPM395)

#### Audio
- Jukebox: the scroll wheel scrolls the album and song lists (CPM405) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm405)
- Jukebox: make 'Game picks' and 'Event Music' clear apart (names and help line) (CPM408) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm408)

#### Other changes
- Fixed: cpm430emu writes village records that the test harness overwrites before the game runs, so the reported square is never tested (CPM506) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm506)
- Replacement ships (CPM510 follow-up): sinking-only trigger, no disbanding of the loaned Frigate, harbour lock for a recalled Frigate (CPM529) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm529)
- Army Report part 2: armies by territory, per unit with orders, click to focus (CPM269)
- Game side of the no-snapshot-on-a-broken-test rule: the release gate runs the known failing tests; promote refuses tests red on master (CPM545)
- Memory suite: CPM11 popup save-under check failed once, passed on retry (gate of CPM296) (CPM535)
- Fixed: Fix cpm93, new red in all three rel151 gates (jukebox cards CPM402 and CPM405 suspected) (CPM553)

#### Testing
- Default scaler advinterp3x in every DOSBox configuration (CPM509) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm509)
- Tests: bgdrive click and drag send timed single events with exact aim (CPM487)
- Fixed: Every build, regen and in-game test fails on the desktop: the original game's install folder was renamed to per-language folders (EN, DE, ES, FR) and the game repo names the old folder in 137 places (CPM556) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm556)
- Fixed: In-game drag suites f97, cpm299 and cpm301 fail on the desktop: the route module's data is gone when the test reads it during a held drag (also on the rel150 EXE) (CPM558) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm558)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.153 (2026-12-20)

Changes since snapshot-0.146 (work released in snapshot-0.147, snapshot-0.148, snapshot-0.149, snapshot-0.150, snapshot-0.151, snapshot-0.152 and snapshot-0.153, 32 items):

#### Stability & saves
- t22emu fails on master: the big save-block checks 2-4 (BIGBLOK! test value not loaded, re-save changes the known chunks) (CPM534) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm534)

#### Ships & movement
- Pathfinder: restore close_move's target cache safely (B15 done right) (CPM522) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm522)
- G-tx: terrain-extension code in SEENX bits 4-7 (groundwork for CPM434, CPM436, CPM432) (CPM479) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm479)
- Path preview: stop the replay when the pointer moves (CPM523)
- CPM492 bench: the flood repeat count keys on stack bytes only (wrong rep / prv numbers) (CPM527)

#### Natives & missions
- A small colonist picture beside the skill a village teaches (CPM157)
- Fixed: Village trade wants aren't updated after trading (CPM511) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm511)

#### Colonies & production
- Fixed: War session: the stack keeps only 726 bytes unused above its limit (the memory rule wants 1,024) (CPM496) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm496)

#### Interface & information
- Route previews: the path search is slow on long routes (about 1.6 s for a 61-square sea route) (CPM443)
- Remove the Terrain Information report; right-click a terrain square in View Mode shows it (CPM395)
- Production report: a click goes to the next page instead of closing (CPM397)
- Trade screen themed like the game instead of a plain grey screen (CPM414) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm414)

#### Audio
- Jukebox: the scroll wheel scrolls the album and song lists (CPM405) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm405)
- Jukebox: make 'Game picks' and 'Event Music' clear apart (names and help line) (CPM408) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm408)
- Jukebox: the intro and closing tracks are still in the [Unused] album (CPM450)

#### Other changes
- Fixed: cpm430emu writes village records that the test harness overwrites before the game runs, so the reported square is never tested (CPM506) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm506)
- Replacement ships (CPM510 follow-up): sinking-only trigger, no disbanding of the loaned Frigate, harbour lock for a recalled Frigate (CPM529) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm529)
- Army Report part 2: armies by territory, per unit with orders, click to focus (CPM269)
- Game side of the no-snapshot-on-a-broken-test rule: the release gate runs the known failing tests; promote refuses tests red on master (CPM545)
- Memory suite: CPM11 popup save-under check failed once, passed on retry (gate of CPM296) (CPM535)
- Fixed: Fix cpm93, new red in all three rel151 gates (jukebox cards CPM402 and CPM405 suspected) (CPM553)
- Fixed: Fix t41 (reader: build found by the SHA256, the save's year, no crash): red on master since the 16 December suite (CPM552)
- Fixed: Red on master: cpm562emu fails 2 release gates in a row; rel152 fixes it before its next gate (rule 79) (CPM575) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm575)

#### Testing
- Default scaler advinterp3x in every DOSBox configuration (CPM509) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm509)
- Tests: bgdrive click and drag send timed single events with exact aim (CPM487)
- Fixed: Every build, regen and in-game test fails on the desktop: the original game's install folder was renamed to per-language folders (EN, DE, ES, FR) and the game repo names the old folder in 137 places (CPM556) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm556)
- Fixed: In-game drag suites f97, cpm299 and cpm301 fail on the desktop: the route module's data is gone when the test reads it during a held drag (also on the rel150 EXE) (CPM558) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm558)
- Package version line shows the public name snapshot-0.NN (tools/make_release.py) (CPM530)
- Gate runs the tests that failed last time and the master_red tests first, and stops at the first one that still fails (CPM562) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm562)
- Fixed: Player patcher and crash watch: find a GOG install split into per-language folders (EN, DE, ES, FR) (CPM557)
- Fixed: Fix cpm13emu and cpm408emu memory-size reds that fail the rel152 gate (CPM576) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm576)
- Spike: what differs in the French, German and Spanish editions of Colonization from GOG and Steam (files, text resources, EXE, save format) and what the patcher must handle (CPM554)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.155 (2026-12-20)

Changes since snapshot-0.153 (work released in snapshot-0.154 and snapshot-0.155, 3 items):

#### Colonies & production
- Remove the Master Craftsman profession and convert old saves (CPM386) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm386)

#### Audio
- Jukebox: a close button in the top right corner (CPM406) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm406)

#### Testing
- Spike: what makes the fastest interaction-heavy tests fast, and which slow tests can use it (CPM559)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.157 (2026-12-21)

Changes since snapshot-0.153 (work released in snapshot-0.154, snapshot-0.155, snapshot-0.156 and snapshot-0.157, 8 items):

#### Colonies & production
- Remove the Master Craftsman profession and convert old saves (CPM386) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm386)

#### Audio
- Jukebox: a close button in the top right corner (CPM406) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm406)
- Fixed: Jukebox: Washington Artillery March (2) is a duplicate of the first (CPM410) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm410)

#### Other changes
- Fixed: Red on the rel155 snapshot: cpm410 fails; the next release (rel156) fixes it (rule 79) (CPM592)

#### Testing
- Spike: what makes the fastest interaction-heavy tests fast, and which slow tests can use it (CPM559)
- Fragments: an unknown TRIAGE section fails the card's precheck, never the release integrate (CPM574)
- Fixed: Release promote step skipped when only art/text changed (rel156 master step refused COLPMENU.PIK) (CPM591) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm591)
- Fixed: Every build, regen and in-game test fails on the desktop: the original game's install folder was renamed to per-language folders (EN, DE, ES, FR) and the game repo names the old folder in 137 places (CPM556) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm556)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.158 (2026-12-21)

Changes since snapshot-0.157 (work released in snapshot-0.158, 2 items):

#### Combat
- Fixed: Fix f62 and q5 tests red on master (blocks rel148 release, rule 79) (CPM546) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm546)

#### Testing
- Fixed: integrate.py copy_work refills empty work-data folders in the integ worktree (CPM588) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm588)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.159 (2026-12-21)

Changes since snapshot-0.158 (work released in snapshot-0.159, 1 item):

#### Testing
- Gate runs the tests that failed last time and the master_red tests first, and stops at the first one that still fails (CPM562) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm562)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.160 (2026-12-22)

Changes since snapshot-0.159 (work released in snapshot-0.160, 1 item):

#### Other changes
- A stream that breaks a test fixes it before any snapshot is produced (CPM544) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm544)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.162 (2026-12-22)

Changes since snapshot-0.160 (work released in snapshot-0.162, 2 items):

#### Colonies & production
- Building cost table, apply step and proposed new costs, with the editable page (CPM323) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm323)

#### Map generation
- Shallow Draft attribute and restricted water squares (CPM434) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm434)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.163 (2026-12-22)

Changes since snapshot-0.162 (work released in snapshot-0.163, 1 item):

#### Testing
- Fixed: rel159 merged 20:59Z but no patcher built and not published on GitHub (CPM597)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.164 (2026-12-22)

Changes since snapshot-0.163 (work released in snapshot-0.164, 2 items):

#### Testing
- Edition detection and per-edition offsets (CPM555)
- Patcher applies mod patches to each edition (CPM585)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.165 (2026-12-23)

Changes since snapshot-0.164 (work released in snapshot-0.165, 5 items):

#### Stability & saves
- Save and Load screens redesigned: Auto and Manual saves clearly apart (CPM398)

#### Map generation
- Grounding roll, advisor warning and shallow ship defence (CPM571) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm571)

#### Audio
- Mini jukebox: frame a few pixels taller so the song name and Full Jukebox button sit inside it (CPM412) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm412)

#### Other changes
- Colonization+ Mod rel165 (CPM611)

#### Testing
- Translated mod text for French, German and Spanish (CPM586)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.166 (2026-12-23)

Changes since snapshot-0.164 (work released in snapshot-0.165 and snapshot-0.166, 11 items):

#### Stability & saves
- Save and Load screens redesigned: Auto and Manual saves clearly apart (CPM398)

#### Interface & information
- Fixed: Make buttons and frame smaller on main menu (CPM148)

#### Map generation
- Grounding roll, advisor warning and shallow ship defence (CPM571) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm571)

#### Audio
- Mini jukebox: frame a few pixels taller so the song name and Full Jukebox button sit inside it (CPM412) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm412)

#### Other changes
- Colonization+ Mod rel165 (CPM611)
- rel166 colplus release (CPM148): release gate failed, fix stream (CPM619)
- Fixed: Red on the rel165 snapshot: b37emu fails; the next release (rel166) fixes it (rule 79) (CPM615)
- Fixed: Red on the rel165 snapshot: cpm63 fails; the next release (rel166) fixes it (rule 79) (CPM616)
- Fixed: Red on the rel165 snapshot: t21bemu fails; the next release (rel166) fixes it (rule 79) (CPM617)
- Fixed: Red on the rel165 snapshot: t21emu fails; the next release (rel166) fixes it (rule 79) (CPM618)

#### Testing
- Translated mod text for French, German and Spanish (CPM586)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.167 (2026-12-24)

Changes since snapshot-0.166 (work released in snapshot-0.167, 5 items):

#### Stability & saves
- Fixed: Invalid opcode crash at DEA3:0000 again on rel160 (testers' COLDUMP3 and COLDUMP4) (CPM601)

#### Combat
- Fixed: CPM602 part 1: reproduce test and classification (CPM602)

#### Interface & information
- Fixed: Labor adviser: Prev and Next buttons in the same place on every page (CPM297) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm297)

#### Audio
- Jukebox: click the progress groove to jump to that point of the song (CPM411)

#### Other changes
- rel167: release (CPM601 crash fix; gate failed on cpm601replay, release fix in place) (CPM631)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.169 (2026-12-24)

Changes since snapshot-0.167 (work released in snapshot-0.168 and snapshot-0.169, 4 items):

#### Other changes
- Test driver helper: wait_ram(g, pred, what) in tests/runner.py, the fast suites' wait on game memory, for every suite (CPM622)
- Speed up cpm199 (about 1,480 s): a built save instead of three new games and 58 cheat-menu unit creations, waits on game memory instead of steady (CPM623)
- Speed up the 13 slow emulated suites (cpm284emu 511 s, cpm443emu, cpm522emu, f10bemu, cpm388emu, r6emu and others over a minute) (CPM629) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm629)

#### Testing
- Speed up t18emu and cpm251emu: the release patcher build's candidate scoring in tools/make_release.py (found by CPM629) (CPM633) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm633)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.171 (2026-12-24)

Changes since snapshot-0.169 (work released in snapshot-0.170 and snapshot-0.171, 4 items):

#### Combat
- Fixed: CPM602 part 2: fix, emulated test and records (CPM608) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm608)

#### Testing
- Card gates: auto-rebase on stale base and retry layout preflight once (CPM564)
- First publish of Showcase and Completed Work to GitHub Pages (CPM461)
- Gate map: save-format changes run the chunk-order tests (t21emu, t21bemu, b37emu, cpm63) (CPM620)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.173 (2026-12-24)

Changes since snapshot-0.171 (work released in snapshot-0.172 and snapshot-0.173, 4 items):

#### Stability & saves
- Fixed: Crash on the OpenCol 'America' map (55 x 125): no guard against custom maps the game can't hold (CPM606)
- Fixed: crash_cause.py reads a B87 why 3 / 4 record (VM manager error, demo flag) as an invalid opcode (CPM610)

#### Colonies & production
- Game setup toggle for the triangular trade variant (CPM333) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm333)

#### Testing
- Fixed: Card gate refuses a changelog fragment naming a TRIAGE section that does not exist (CPM540)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.174 (2026-12-24)

Changes since snapshot-0.171 (work released in snapshot-0.172, snapshot-0.173 and snapshot-0.174, 7 items):

#### Stability & saves
- Fixed: Crash on the OpenCol 'America' map (55 x 125): no guard against custom maps the game can't hold (CPM606)
- Fixed: crash_cause.py reads a B87 why 3 / 4 record (VM manager error, demo flag) as an invalid opcode (CPM610)

#### Colonies & production
- Game setup toggle for the triangular trade variant (CPM333) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm333)

#### Interface & information
- Patcher also supplies the DOSBox .bat launchers and configs (0.74, Staging, X) (CPM637)
- Redesign the foreign affairs report: fewer pages, more per page (CPM158)

#### Testing
- Fixed: Card gate refuses a changelog fragment naming a TRIAGE section that does not exist (CPM540)
- Fixed: Released patcher flagged by 11/70 antivirus engines incl. Microsoft Defender (rel171) (CPM638) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm638)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.175 (2026-12-25)

Changes since snapshot-0.174 (work released in snapshot-0.175, 3 items):

#### Colonies & production
- Fixed: Colony screen: NEXT and PREV buttons flash their text when clicked (CPM420)
- Apply the approved building costs to the game (CPM387) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm387)

#### Interface & information
- Fixed: Main menu: Start Game frame clashes with the logo and its buttons cover the Start a Game title (CPM426) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm426)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.176 (2026-12-25)

Changes since snapshot-0.175 (work released in snapshot-0.176, 2 items):

#### Other changes
- Speed up the suites with five to seven game starts by folding sessions: f10f, b5follow, f11, m3, cpm306, t21b, f84, f101, f76, cpm187, f44, f106, t44, f88 (CPM625)

#### Testing
- Regeneration: the unit-variant code layout in seconds, not 8 minutes (CPM655)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.177 (2026-12-25)

Changes since snapshot-0.176 (work released in snapshot-0.177, 2 items):

#### Ships & movement
- An Explore order for Scouts (CPM168) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm168)

#### Other changes
- rel177: release (its gate failed; fixed in place by flow rule releasefix) (CPM668)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.179 (2026-12-25)

Changes since snapshot-0.177 (work released in snapshot-0.179, 2 items):

#### Other changes
- rel179: release (its gate failed; fixed in place by flow rule releasefix) (CPM678)

#### Testing
- Upper memory 1 of 3: measure, set the size limit, cut f89 and n8s4 (CPM348) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm348)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.180 (2026-12-25)

Changes since snapshot-0.179 (work released in snapshot-0.180, 6 items):

#### Stability & saves
- Fixed: Tester COLDUMP1 (rel171): game stopped in the other nations' turn of spring 1499 (CPM645) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm645)

#### Ships & movement
- West African ports and the short Europe to Africa sea passage (CPM335)

#### Colonies & production
- Huntsman profession; Farmers lose the bonus on game (CPM180)

#### Other changes
- Speed up the suites with eight or more game starts by folding their cases into one session: f45, f19b, cpm91, f72, f23, cpm309, f19, f53c (CPM624) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm624)
- Fixed: Red regression: cpm114emu fails on master 0e2b01079b (CPM663)
- Fixed: Red regression: cpm601emu fails on master 0e2b01079b (CPM664)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.182 (2026-12-26)

Changes since snapshot-0.179 (work released in snapshot-0.180, snapshot-0.181 and snapshot-0.182, 18 items):

#### Stability & saves
- Fixed: Tester COLDUMP1 (rel171): game stopped in the other nations' turn of spring 1499 (CPM645) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm645)
- Fixed: integrate.py marks the ledger records of every contained branch, and stops on a base that fails its own space check (CPM673) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm673)

#### Ships & movement
- West African ports and the short Europe to Africa sea passage (CPM335)

#### Colonies & production
- Huntsman profession; Farmers lose the bonus on game (CPM180)
- Town Hall line: only Continental Assembly and Capitol widen the work area (CPM312)

#### Interface & information
- Fixed: Game Options: hide the Triangular Trade entry behind a feature flag until the variant is built (CPM650) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm650)
- Selecting another nation's tile shows a breakdown of the units there (CPM311)

#### Other changes
- Speed up the suites with eight or more game starts by folding their cases into one session: f45, f19b, cpm91, f72, f23, cpm309, f19, f53c (CPM624) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm624)
- Fixed: Red regression: cpm114emu fails on master 0e2b01079b (CPM663)
- Fixed: Red regression: cpm601emu fails on master 0e2b01079b (CPM664)
- Replace fixed sleeps and steady waits with waits on game memory in the slowest-waiting suites: f8a, memory, b74, cpm197, cpm278, cpm139, f75, f76, b82, cpm187 (CPM628) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm628)
- rel181: release (its gate failed; fixed in place by flow rule releasefix) (CPM916)
- integrate.py keeps both sides of docs/CHANGES.md entries, as it does for MODLOG, TRIAGE and SCENARIOS (CPM646) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm646)
- Fixed: Red on master in rel180's full suite: cpm586, cpm645emu, msgkeys (Explore texts in DE/FR/ES, two test faults) (CPM917)
- Fixed: cpm311 is red on snapshot-0.180: the map panel over an empty square differs from the original's (CPM921)
- rel182: release (its gate failed; fixed in place by flow rule releasefix) (CPM946)

#### Testing
- Fixed: The patcher does not work on Linux (CPM649)
- Upper memory 2 of 3: cut postrep, postc, jukebox and postal to the size limit (CPM440) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm440)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.186 (2026-12-27)

Changes since snapshot-0.182 (work released in snapshot-0.183, snapshot-0.184, snapshot-0.185 and snapshot-0.186, 12 items):

#### Interface & information
- Fixed: Edit Terrain cheat changes the transposed square (x and y swapped) (CPM508)

#### Map generation
- Glacial ice sheet apart from habitable coastal Arctic (CPM437)

#### Other changes
- Read state from game memory instead of saving the game: e1, f10c, f56, f10b, f10, cpm314, q8, f6b2 and the save reads left after the folding cards (CPM626)
- Two more test helper files select the small harness set on a branch gate, not every in-game suite (CPM924)
- Fixed: A game suite that makes no progress is stopped alone and run again, so one hung test cannot hold a gate for ever (CPM934)
- Fixed: A game window that stops answering cannot freeze its suite: bgdrive's window calls never wait on DOSBox (CPM937)
- Waiting game workers start a PowerShell every 2 s each: list DOSBox windows with a direct Windows call (CPM926)
- The gate checks for new fixed waits in its preflight, in seconds, not after an hour of games (CPM984)

#### Testing
- Fixed: Site page built from the artifact template (game repository) (CPM654) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm654)
- Every test step waits on a state change, never a fixed time: ratchet on time.sleep and steady waits, then convert all suites (CPM659)
- Fixed: cpm306 in-game test fails on low-land Small random maps: its upper bound of 0.9 x candidate cells is exceeded on master about once in seven Small maps (CPM923)
- Fixed: integrate.py also keeps both sides of docs/DONE_WORK.md entries (two of three back-outs of rel181 named it) (CPM915) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm915)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.187 (2026-12-27)

Changes since snapshot-0.186 (work released in snapshot-0.187, 3 items):

#### Natives & missions
- Native Tribes: the eight signed leader portraits in the game (four moods, greeting screens and the Colonizopedia page) (CPM347)

#### Other changes
- The change log names CPM414 and CPM312, two game changes released without a player entry (CPM981)

#### Testing
- Speed up the whole test suite: bring the slow older tests to the pace of the newer ones (CPM516)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.188 (2026-12-27)

Changes since snapshot-0.187 (work released in snapshot-0.188, 1 item):

#### Other changes
- Suites f6b34, r10 and ffc no longer go red by the game's random numbers (CPM985) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm985)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.190 (2026-12-27)

Changes since snapshot-0.188 (work released in snapshot-0.189 and snapshot-0.190, 2 items):

#### Stability & saves
- Write the missing change-log entries of eleven merged cards (CPM999)

#### Colonies & production
- Game Options: Colonist disloyalty, Mail network and separate Wars of Independence as switchable options (CPM614) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm614)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.192 (2026-12-28)

Changes since snapshot-0.188 (work released in snapshot-0.189, snapshot-0.190, snapshot-0.191 and snapshot-0.192, 6 items):

#### Stability & saves
- Write the missing change-log entries of eleven merged cards (CPM999)

#### Colonies & production
- Game Options: Colonist disloyalty, Mail network and separate Wars of Independence as switchable options (CPM614) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm614)

#### Interface & information
- Message Options row for the Colony Adviser's loyalty box (CPM164): Pop-up / Summary / Off, Pop-up by default (CPM235) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm235)

#### Other changes
- Fixed: Red regression: cpm454guard fails on master efc0a444c0 (CPM1006)

#### Testing
- Two test flakes: cpm312 when no raid burns the hall, and the lost arrow key in the f78 tab helper (CPM931)
- A card's gate starts no further in-game suite once a gameless suite is red for good (CPM1002) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm1002)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.193 (2026-12-28)

Changes since snapshot-0.192 (work released in snapshot-0.193, 2 items):

#### Other changes
- Fixed: Measure replay slowdown beside a gate (CPM976) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm976)
- make_release.py leaves nothing half-made in a finished package and does not build one again (CPM994) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm994)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.194 (2026-12-28)

Changes since snapshot-0.193 (work released in snapshot-0.194, 1 item):

#### Interface & information
- In-game screenshots of the German, French and Spanish editions beside English (the user asked) (CPM1032) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm1032)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.196 (2026-12-29)

Changes since snapshot-0.193 (work released in snapshot-0.194, snapshot-0.195 and snapshot-0.196, 6 items):

#### Ships & movement
- Fixed: CPM571 follow-up A: grounding damages the ship (CPM643) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm643)
- Fixed: CPM571 follow-up B: viewer colony counts as adjacent (CPM928) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm928)
- Fixed: CPM571 follow-up C: damaged-ship case, text suite and record (CPM929) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm929)

#### Interface & information
- In-game screenshots of the German, French and Spanish editions beside English (the user asked) (CPM1032) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm1032)

#### Other changes
- Fixed: Replay progress watch replaces the wall limit (CPM978) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm978)

#### Testing
- Baseline recorder and store for the original game's results, keyed by scenario, script and game build hashes (CPM1025) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm1025)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.198 (2026-12-29)

Changes since snapshot-0.196 (work released in snapshot-0.197 and snapshot-0.198, 2 items):

#### Stability & saves
- Linux ColDump watcher and report writer (CPM1012) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm1012)

#### Other changes
- Fixed: Integrate tool: records of contained branches are marked merged before the holder's (CPM1047)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.199 (2026-12-29)

Changes since snapshot-0.198 (work released in snapshot-0.199, 1 item):

#### Stability & saves
- Linux patcher installs ColDump and launcher starts it (CPM1020) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm1020)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.200 (2026-12-29)

Changes since snapshot-0.199 (work released in snapshot-0.200, 1 item):

#### Map generation
- Huntsman: saves, prepared maps and documents (CPM983) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm983)

#### Installing
Download the Patcher .exe below, run it and pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.202 (2026-12-29)

Changes since snapshot-0.200 (work released in snapshot-0.201 and snapshot-0.202, 3 items):

#### Stability & saves
- Fixed: Later patchers still flagged by Microsoft Defender (rel192 Wacatac.C!ml) after rel171 was cleared: ship the clean scan-trial form (CPM1030) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm1030)

#### Other changes
- Fixed: Red regression: t18start fails on master e58f284cfa (CPM1077)
- Review advice for CPM628: 5 point(s) (CPM671) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm671)

#### Installing
Download the Patcher below and run it (a .zip: unpack the whole zip first and run the .exe in the unpacked folder), then pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.203 (2026-12-29)

Changes since snapshot-0.202 (work released in snapshot-0.203, 1 item):

#### REF & independence
- Public main page: the headline pills become Home Port Seasons, 8 powers, Unique Units, Multiple Wars of Independence, Disloyal Colonists, Expanded Continental Congress and Seats (CPM1093)

#### Installing
Download the Patcher below and run it (a .zip: unpack the whole zip first and run the .exe in the unpacked folder), then pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.206 (2026-12-30)

Changes since snapshot-0.200 (work released in snapshot-0.201, snapshot-0.202, snapshot-0.203, snapshot-0.204, snapshot-0.205 and snapshot-0.206, 8 items):

#### Stability & saves
- Fixed: Later patchers still flagged by Microsoft Defender (rel192 Wacatac.C!ml) after rel171 was cleared: ship the clean scan-trial form (CPM1030) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm1030)

#### REF & independence
- Public main page: the headline pills become Home Port Seasons, 8 powers, Unique Units, Multiple Wars of Independence, Disloyal Colonists, Expanded Continental Congress and Seats (CPM1093)

#### Interface & information
- Translate DEBUG and COLONY, test cases and document (CPM965) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm965)

#### Founding Fathers
- Fixed: Tester: cannot choose the 2nd or 3rd Founding Father after the first (patched install; the user's preview test works) (CPM1088) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm1088)
- Fixed: Founding Fathers: an election's last step can be skipped, leaving the count at 1 and the next father set, so no choice is offered (CPM1114) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm1114)

#### Other changes
- Fixed: Red regression: t18start fails on master e58f284cfa (CPM1077)
- Review advice for CPM628: 5 point(s) (CPM671) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm671)
- Fixed: Red on the rel202 snapshot: n8start fails; the next release (rel203) fixes it (rule 79) (CPM1123)

#### Installing
Download the Patcher below and run it (a .zip: unpack the whole zip first and run the .exe in the unpacked folder), then pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.207 (2026-12-30)

Changes since snapshot-0.206 (work released in snapshot-0.207, 1 item):

#### Testing
- Per-language title check job and docs (CPM969) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm969)

#### Installing
Download the Patcher below and run it (a .zip: unpack the whole zip first and run the .exe in the unpacked folder), then pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.210 (2026-12-31)

Changes since snapshot-0.207 (work released in snapshot-0.208, snapshot-0.209 and snapshot-0.210, 3 items):

#### Ships & movement
- Go To route preview appears at once (CPM389) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm389)

#### Other changes
- Game test run_parallel_retry_test reads the shared master ref twice in one check: a release beside the nightly suite could turn it red (HUB1496) (CPM986) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm986)

#### Testing
- Speed up the three slowest suites: cpm386 (about 13 min), f10b (about 8 min), f52soak (about 4.5 min), keeping every check (CPM1028) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm1028)

#### Installing
Download the Patcher below and run it (a .zip: unpack the whole zip first and run the .exe in the unpacked folder), then pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.211 (2026-12-31)

Changes since snapshot-0.210 (work released in snapshot-0.211, 1 item):

#### Audio
- Fixed: Jukebox: Natural variation makes no audible difference (CPM404) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm404)

#### Installing
Download the Patcher below and run it (a .zip: unpack the whole zip first and run the .exe in the unpacked folder), then pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.213 (2026-12-31)

Changes since snapshot-0.210 (work released in snapshot-0.211, snapshot-0.212 and snapshot-0.213, 4 items):

#### Nations & big features
- Jesuits for Catholic nations only, Preachers for Protestant nations (CPM319) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm319)

#### Audio
- Fixed: Jukebox: Natural variation makes no audible difference (CPM404) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm404)

#### Other changes
- Fixed: Nightly red: cpm626saves' kept table does not follow f10b's split into two cases (CPM1154)
- Fixed: The test runner counts a passing line that holds the word Error as a failure (CPM1082) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm1082)

#### Installing
Download the Patcher below and run it (a .zip: unpack the whole zip first and run the .exe in the unpacked folder), then pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.214 (2026-12-31)

Changes since snapshot-0.213 (work released in snapshot-0.214, 1 item):

#### Map generation
- Computer route cost for restricted water and documents (CPM572) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm572)

#### Installing
Download the Patcher below and run it (a .zip: unpack the whole zip first and run the .exe in the unpacked folder), then pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.216 (2026-12-31)

Changes since snapshot-0.214 (work released in snapshot-0.215 and snapshot-0.216, 3 items):

#### Map generation
- Customized games: native village count option (Few, Moderate, Many) (CPM307) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm307)

#### Other changes
- Fixed: Red regression: f84 fails on master 6412c1803e (CPM1160)

#### Testing
- Translated mod text for French, German and Spanish (CPM586) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm586)

#### Installing
Download the Patcher below and run it (a .zip: unpack the whole zip first and run the .exe in the unpacked folder), then pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.217 (2026-12-31)

Changes since snapshot-0.216 (work released in snapshot-0.217, 1 item):

#### Interface & information
- Fixed: Army Report: the bottom border table runs off the screen (CPM391) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm391)

#### Installing
Download the Patcher below and run it (a .zip: unpack the whole zip first and run the .exe in the unpacked folder), then pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.219 (2026-12-31)

Changes since snapshot-0.217 (work released in snapshot-0.218 and snapshot-0.219, 3 items):

#### Colonies & production
- Food split: Grain and Fish as separate goods, both feed colonists (Grain first, then Fish) (CPM494) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm494)

#### Map generation
- Customized games: native village count option (Few, Moderate, Many) (CPM307) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm307)

#### Other changes
- Fixed: cpm307b small, normal, large fail on every gate since rel216: its base build now has the village popup (CPM1173)

#### Installing
Download the Patcher below and run it (a .zip: unpack the whole zip first and run the .exe in the unpacked folder), then pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.220 (2027-01-01)

Changes since snapshot-0.217 (work released in snapshot-0.218, snapshot-0.219 and snapshot-0.220, 5 items):

#### Colonies & production
- Food split, stage 1: Fish defined as a hidden extra good (CPM494) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm494)

#### Map generation
- Customized games: Few, Moderate or Many native villages (CPM307) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm307)

#### Nations & big features
- Every nation gets both a unique land unit and a unique sea unit (CPM322) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm322)

#### Other changes
- Fixed: cpm307b small, normal, large fail on every gate since rel216: its base build now has the village popup (CPM1173)

#### Testing
- Fixed: langpack_docs and cpm516 fail on master since snapshot-0.219: a stale language table and a test that names no parts (CPM1184)

#### Installing
Download the Patcher below and run it (a .zip: unpack the whole zip first and run the .exe in the unpacked folder), then pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.221 (2027-01-01)

Changes since snapshot-0.220 (work released in snapshot-0.221, 1 item):

#### Other changes
- Fixed: check_space: a branch just reset onto the release branch lends it its reserved space (CPM1194)

#### Installing
Download the Patcher below and run it (a .zip: unpack the whole zip first and run the .exe in the unpacked folder), then pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.222 (2027-01-01)

Changes since snapshot-0.221 (work released in snapshot-0.222, 1 item):

#### Stability & saves
- Fixed: closing a Colonizopedia page or an adviser report no longer crashes (invalid opcode) (CPM1168) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm1168)

#### Installing
Download the Patcher below and run it (a .zip: unpack the whole zip first and run the .exe in the unpacked folder), then pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.224 (2027-01-01)

Changes since snapshot-0.222 (work released in snapshot-0.223 and snapshot-0.224, 2 items):

#### Stability & saves
- Fixed: the nine callers of the map redraw routed through one patched stub (CPM943) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm943)

#### Other changes
- Fixed: check_space: a branch just reset onto the release branch lends it its reserved space (CPM1194)

#### Installing
Download the Patcher below and run it (a .zip: unpack the whole zip first and run the .exe in the unpacked folder), then pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.226 (2027-01-02)

Changes since snapshot-0.224 (work released in snapshot-0.225 and snapshot-0.226, 6 items):

#### Europe, taxes & the Crown
- Triangular Trade, Europe: covered goods table, halved sale price, stock per power kept and saved (CPM334) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm334)

#### Interface & information
- Fixed: Profession menu: a tab with no job to offer is not shown (CPM1162) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm1162)

#### Other changes
- Fixed: patches/modchk records are written in one step (CPM954) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm954)
- rel225: release (its gate failed; fixed in place by flow rule releasefix) (CPM1204)

#### Testing
- Fixed: Test harness: bgdrive takes the game's SDL window, not the input indicator's, on a job's own desktop (CPM1201)
- Flaky test: f10b_soak calls a game behind a battle message stopped, costs a 17 min retry (CPM1206)

#### Installing
Download the Patcher below and run it (a .zip: unpack the whole zip first and run the .exe in the unpacked folder), then pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.227 (2027-01-02)

Changes since snapshot-0.226 (work released in snapshot-0.227, 1 item):

#### Stability & saves
- Fixed: The Linux patcher passes the publisher's privacy check (uncompressed, trimmed, checked at build time) (CPM1196) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm1196)

#### Installing
Download the Patcher below and run it (a .zip: unpack the whole zip first and run the .exe in the unpacked folder), then pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.

## snapshot-0.228 (2027-01-02)

Changes since snapshot-0.227 (work released in snapshot-0.228, 2 items):

#### Natives & missions
- Visited native villages show a marker on the map (CPM156) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm156)

#### Colonies & production
- Fixed: A Head Teacher in a college or university no longer crashes the game: the trade list is paged (CPM1021) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm1021)

#### Installing
Download the Patcher below and run it (a .zip: unpack the whole zip first and run the .exe in the unpacked folder), then pick your Colonization folder. It checks the game files, backs up the originals in COLMOD_BACKUP and can restore them. It contains only the mod's changes, not the game.
