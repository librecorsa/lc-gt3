# What's in the model

## Two files

They're on the [release page](../../../releases/latest).

| | `lc-gt3.glb` | `lc-gt3-web.glb` |
| :-- | :-- | :-- |
| For | Blender, Unity, Unreal, Godot, your own engine | The browser: it's the file LibreCorsa loads, for three.js |
| Size | 20 MB | 9 MB, packed with meshopt |
| Triangles | 469,231 | 483,893 |
| Parts | Every part is an object of its own | Joined by material where nothing moves, to save draw calls |
| Doors | Both in one object | `DOOR_L` and `DOOR_R`, with their origin on the hinge |
| Paint | Wears #3, LibreCorsa Factory | White; you put a livery on it ([how](PAINTING.md)) |

## Axes and units

Metres. `x` points to the car's left, `y` up and `z` forward. The ground is at `y = 0`, and the origin lies on it halfway between the axles, which are at `z = 1.35` and `z = -1.35`. Blender turns `y` up into `z` up by itself.

The car is 4.64 m long, 2.05 m wide without its mirrors and 1.24 m high without its aerial.

## Parts that move

| Node | What it does |
| :-- | :-- |
| `WHEEL_LF`, `WHEEL_RF`, `WHEEL_LR`, `WHEEL_RR` | The wheels. Turn them about `x`. Each has a `_RIM` and a `_TYRE` |
| `HUB_LF` … `HUB_RR` | Upright and caliper: they steer and move with the wheel but don't turn |
| `STEER` | The steering wheel, with its origin on the column. Turn it about its own `z` |
| `ROT_TC`, `ROT_CUT`, `ROT_SLIP`, `ROT_ABS`, `ROT_MAP` | The rotary switches on it |
| `REVLED_COWL_…`, `REVLED_WHEEL_…` | The shift lights on dash and wheel, one node each. In the web file each row is one node with a small picture |
| `WIPER`, `WIPER_ARM`, `WIPER_BLADE` | The wiper. The notes on `WIPER` list how far each of them turns through a sweep, and the blade has a shape key, `BEND`, that follows the glass |
| `BELTS_WORN`, `BELTS_LOOSE` | The belts, once pulled tight over a driver and once lying in the empty seat. Show one of them |
| `BONNET`, `DOOR_L`, `DOOR_R` | Web file only: they open, with their origin on the hinge |

The notes on the node `CAR` (glTF `extras`) hold the steering column's axis, camera positions for cockpit, roof and bumper, and the engine speed at which each shift light comes on.

## Materials worth knowing

| Material | What it is |
| :-- | :-- |
| `body_paint_primary` | Everything painted. Its picture is the paint map: see [PAINTING.md](PAINTING.md) |
| `INT_DISPLAY`, `dash_lcd_page` | The displays on the steering wheel and the dash. The model has a still page on each; LibreCorsa draws live ones |
| `lc_headlight_lens`, `lc_headlight_ring` | The headlamps |
| `lc_taillight_ring`, `lc_brakelight_blocks`, `lc_rain_light_lens` | The lamps at the back. They carry a picture of their glow, but their emission is set to 0 until you switch them on |
| `lc_rev_led_…` | The shift lights by colour |
| `mirror_glass` | `MIRROR_0` is the screen of the rear camera, `MIRROR_1` and `MIRROR_2` are the mirrors on the doors |

There is no driver, and no sound. In LibreCorsa both come from other people, so they aren't mine to give away.

## Driving it

These are the numbers the car has in LibreCorsa:

| | |
| :-- | :-- |
| Layout | Engine behind the front axle, rear-wheel drive, gearbox at the back |
| Engine | 5.4 L V8, naturally aspirated, flat-plane crank, 8,000 rpm |
| Power | About 408 kW (547 hp) |
| Gearbox | Six-speed sequential |
| Weight | 1,365 kg with driver, without fuel, 47.5 % of it on the front wheels |
| Wheelbase, track | 2.70 m, 1.70 m front, 1.69 m rear |
| Tyres | Slicks on 18 inch rims, 315 mm wide in front, 325 mm at the back, radius 0.340 m and 0.3525 m |
| Aids | 12-position ABS, traction control. No stability control, as GT3 rules demand |

The full setup, with tyres, aero and dampers, is in the game's repository: [`LcGt3Config.ts`](https://github.com/librecorsa/librecorsa/blob/main/src/lib/sim/gt3/LcGt3Config.ts).
