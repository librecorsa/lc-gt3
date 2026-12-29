# How the car is made

The whole car is Python. There's no hand-made Blender file behind it: a script draws the body as a formula, cuts it into panels, adds everything that's bolted to it and saves a glTF file. Change a number and build it again, and you have a different car.

<img src="../media/apart.jpg" alt="The LC-GT3 taken apart: panels, wheels, wing, cage and engine" width="100%" />

## Build it

You need [Blender 5](https://www.blender.org/download/) and, for the web file, Python with numpy and Pillow, and Node.

```bash
blender -b --factory-startup --threads 4 --python scripts/build_lc_gt3_v3.py -- --out car.glb
```

That's `lc-gt3.glb` in white. It takes between 5 and 40 minutes, depending on your computer. For the web file, go on with:

```bash
pip install numpy pillow
python3 scripts/lc_gt3_v3/game_file.py car.glb lc-gt3-web.glb   # joins what doesn't move
npm install
npm run pack -- lc-gt3-web.glb                                  # packs it for the browser
```

While you work on one part, build only that: `--only nose,front`. `--blend car.blend` keeps a Blender file too.

## Where things are

Every module in `scripts/lc_gt3_v3/` says at its top what it makes.

| Modules | What they make |
| :-- | :-- |
| `form.py` | The shape of the body, as one function that is negative inside the car and positive outside |
| `panels.py`, `skin.py` | The shut lines, and the panels cut along them, with thickness, rolled edges and flanges |
| `front.py`, `splitter.py`, `sides.py`, `tail.py`, `wing.py`, `diffuser.py`, `underbody.py` | Aero: every opening lets air in somewhere and out somewhere else |
| `lamps.py`, `rear_lamp.py` | The headlamps and the ring of light at the back |
| `bay_….py` | The V8 and everything round it |
| `wheels.py`, `tyres.py`, `brakes.py`, `corner.py` | Wheels, brakes and suspension |
| `cabin_….py`, `steering.py`, `screens.py` | Cage, dash, seat, belts, pedals and the steering wheel |
| `paint_….py`, `livery_….py` | The paint map and the liveries ([PAINTING.md](PAINTING.md)) |
| `palette.py`, `prints.py`, `trim_sheet.py` | Materials and their pictures |
| `sight.py` | Leaves out the triangles nobody can see from outside or from the driver's seat |

Three more scripts look at the result:

```bash
blender -b --factory-startup --python scripts/lc_gt3_v3/check.py -- car.glb              # measures it against the GT3 rules
blender -b --factory-startup --python scripts/lc_gt3_v3/cabin_check.py -- --glb car.glb  # what the driver can see
blender -b --factory-startup --python scripts/lc_gt3_v3/studio.py -- --glb car.glb --out pictures
```

Comments that name a file under `src/` mean the [game's repository](https://github.com/librecorsa/librecorsa).

## The rules it follows

The numbers come from the FIA's GT3 rules, [Appendix J, article 257A](https://api.fia.com/system/files/documents/257a_2026_wmsc_2026.06.23_lg-mr.pdf):

- At most 2.05 m wide without the mirrors. The body is 2.048 m.
- No wheel shows above its centre from the front or from above.
- At least 50 mm between the car and the road. It stands at 55 mm in front and 70 mm at the back.
- The rain light sits on the centre line, 0.46 m up and 0.80 m behind the rear axle.
- The fuel fillers are at least 300 mm behind the exhausts. Here it's 0.54 m.

It isn't modelled on a real car, and nothing was taken from another model.

## Make your own car from it

Start in `form.py`: the lines of the body are lists of points in three views. Panels, paint map and liveries follow the shape. If the outline of a panel changes, draw the liveries again.

If you share what you made, the [licence](../LICENSE) and the [credit](../ADDITIONAL-TERMS.md) come with it.
