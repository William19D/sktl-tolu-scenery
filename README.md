# SKTL: Golfo de Morrosquillo Airport

Scenery of the airport of Santiago de Tolú, Sucre (Colombia) for **X-Plane 12 and X-Plane 11**, at 1:1 scale, modelled in Blender from dated photos, videos and satellite images.

The airport as it was in August 2026: the runway extended to 2,200 m, the blue terminal with its interior, the old apron, the new apron with machines and crew still at work, the gatehouse, the car park, the green fence and the houses nearby.

There are no static aircraft: the stands are free for yours.

## Screenshots

Taken in X-Plane.

![Terminal and old apron (the aircraft is not part of the scenery)](screenshots/01_terminal_from_the_apron.jpg)

![Works on the new apron](screenshots/02_works_on_the_new_apron.jpg)

| | |
|---|---|
| ![Threshold 17](screenshots/03_threshold_17.jpg)<br>Threshold 17 | ![Entrance of the terminal](screenshots/04_terminal_entrance.jpg)<br>Entrance of the terminal |
| ![Hall with the check-in desks](screenshots/05_terminal_hall.jpg)<br>Hall with the check-in desks | ![Fire truck under its canopy](screenshots/06_fire_truck.jpg)<br>Fire truck under its canopy |

## Download

| Simulator | File |
|---|---|
| X-Plane 12 | [`SKTL_XP12_v1.1.0.zip`](https://github.com/William19D/sktl-tolu-scenery/releases/download/v1.1.0/SKTL_XP12_v1.1.0.zip) |
| X-Plane 11 (11.30 or later) | [`SKTL_XP11_v1.1.0.zip`](https://github.com/William19D/sktl-tolu-scenery/releases/download/v1.1.0/SKTL_XP11_v1.1.0.zip) |

Free to use, share and convert, never for sale: see [License](#license).

Each ZIP brings everything made for this scenery: buildings with their interiors, own ground and paint, fence, 3D grass, own trees and hedges, palms, houses, masts, signs, the fire truck, the heaps of the works and night lights. Only the four free libraries listed below are separate. Private cars, taxis, people, the construction machines, the trees around the airport, some generic service vehicles and the base texture of the pavement come from them.

## New in version 1.1.0

- **Works on the new apron.** Motor grader, roller, skid steer loader, four dump trucks, wheel loader, broom machine, forklift and pickup, with 16 workers: a surveyor, a flagman, one with a wheelbarrow, one sweeping and others. There are also a tent, cones, pallets, drums, a heap of base material and the ridge of dug soil behind the apron.
- **New apron as in August 2026.** The strip along its west side is not poured yet and shows its base, and taxiway B ends there.
- **Own trees and hedges.** The two big mango trees of the lawn, the garden trees and the ixora hedges are modelled for this airport and replace those of the libraries.
- **Fire truck** under its blue canopy.
- **More details on the apron side:** radio mast, ground power unit under a blue tarpaulin, baggage carts, wheeled extinguisher and the current floodlights of the light masts.

The state of the slab comes from an aerial of August 2026 and the kinds of machine from the official video of the works (April 2026), except three. The broom machine and the forklift are a guess from the size of two things on the slab in that aerial, and the wheel loader is the closest that the libraries have to the bulldozer of the video. How many machines there were that day, and where each one stood, is assumed. They do not move. The backhoe loader of the video and the excavator of the satellite image are missing, because none of the four libraries has them.

## Install

1. Install these free libraries. They are not included, because their authors do not allow redistribution:
   - MisterX Library and Static Aircraft Extension ([X-Plane.org forum, file 28167](https://forums.x-plane.org/files/file/28167-misterx-library-and-static-aircraft-extension/))
   - [OpenSceneryX](https://www.opensceneryx.com/)
   - [3D People Library](https://flyawaysimulation.com/downloads/files/24313/3d-people-library/)
   - [ALES Developer Library 1.1.3](https://forums.x-plane.org/files/file/53427-ales-developer-library/)
2. Remove or disable any other scenery of SKTL. If you have version 1.0.0, delete its folder first.
3. Unzip the file of your simulator and copy the folder it contains to `Custom Scenery`.
4. Start X-Plane once and close it. In `scenery_packs.ini` the scenery must be above Global Airports and above any orthophoto or mesh.

In X-Plane 11 the lamps light the ground at night only with HDR on. The `README.txt` inside each package lists what to see first and what is assumed.

## Status

Version 1.1.0 passes every automatic check of the project and was opened in X-Plane on 25 December 2026: the screenshots above are from that test. There is no confirmed test in X-Plane 12 yet. If something looks wrong, open an [issue](https://github.com/William19D/sktl-tolu-scenery/issues) with a screenshot and the file `Log.txt`.

## What is in this repository

| Folder or file | Contents |
|---|---|
| `SKTL_Tolu.blend` | The whole airport in Blender 5.3 |
| `tolu/airport.json` | Layout: runway, pavements, paint, objects and lights |
| `tolu/buildings/`, `tolu/objects/` | Code of each building and object; `objects/xplane/` has the finished trees, hedges and fire truck |
| `tolu/research/` | Where each measurement comes from, and what is assumed |
| `tolu/install/` | Text of the `README.txt` of each package |
| `LICENSE.txt` | What you may do with all this, and what not |

The reference photos and satellite images are not here: they belong to their authors. The tool that builds and exports the scenery from these sources is not public.

## License

**Free, and it has to stay free:** [CC BY-NC-SA 4.0](LICENSE.txt), © 2026 William19D.

- **You may** use it, share it, change it, convert it to any other simulator, use its models and textures in other free projects, and use it for education.
- **You must** give credit to William19D and keep this same license in what you publish.
- **You may not** sell the scenery, its models, its textures or a conversion, or ask for money to download them. The author will take legal action against whoever does it.

[LICENSE.txt](LICENSE.txt) also says what is not covered, because it belongs to others: names and logos, map data and the free libraries.

## Credits

Contains data from [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors, ODbL 1.0. Names and logos of airlines and companies belong to their owners; they appear because they are at the real airport. This is an unofficial project, not affiliated with the airport or the airlines. Not for real navigation.
