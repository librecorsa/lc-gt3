<div align="center">

<a href="https://librecorsa.org"><img src="media/banner.jpg" alt="LC-GT3 by LibreCorsa" width="100%" /></a>

<p>
  <a href="https://librecorsa.org/cars"><b>▶&nbsp; Drive it in your browser</b></a>
  &nbsp;·&nbsp;
  <a href="../../releases/latest">Download</a>
  &nbsp;·&nbsp;
  <a href="docs/MODEL.md">What's in the model</a>
  &nbsp;·&nbsp;
  <a href="docs/PAINTING.md">Paint a livery</a>
  &nbsp;·&nbsp;
  <a href="docs/BUILDING.md">How it's made</a>
  &nbsp;·&nbsp;
  <a href="#what-you-may-do">Credit rule</a>
  &nbsp;·&nbsp;
  <a href="https://discord.gg/hCZCvsksgH">Discord</a>
</p>

<p>
  <img alt="469,000 triangles" src="https://img.shields.io/badge/triangles-469%2C000-CCFF00?labelColor=08090D" />
  <img alt="10 liveries" src="https://img.shields.io/badge/liveries-10-F5F7FA?labelColor=08090D" />
  <img alt="glTF 2.0" src="https://img.shields.io/badge/format-glTF%202.0-00E5FF?labelColor=08090D" />
  <a href="#what-you-may-do"><img alt="AGPL-3.0-or-later with a credit rule" src="https://img.shields.io/badge/licence-AGPL--3.0%20%2B%20credit-FF2A3C?labelColor=08090D" /></a>
  <a href="https://buymeacoffee.com/alpyalayg"><img alt="Buy me a coffee" src="https://img.shields.io/badge/buy%20me%20a%20coffee-alpyalayg-FFDD00?labelColor=08090D&logo=buymeacoffee&logoColor=white" /></a>
</p>

</div>

This is the GT3 car I made for [LibreCorsa](https://librecorsa.org), my racing sim that runs in the browser. You get the whole car, inside and out, with its liveries and the code that draws it. It's my own design: no real car was copied, and no part comes from another model.

<table>
<tr>
<td width="50%"><img src="media/nordschleife.jpg" alt="The LC-GT3 between guard rails on the Nordschleife" /></td>
<td width="50%"><img src="media/nose.jpg" alt="The nose with its oval grille, dive planes and splitter" /></td>
</tr>
<tr>
<td><img src="media/cockpit.jpg" alt="The steering wheel and dash with their displays on" /></td>
<td><img src="media/rain.jpg" alt="The ring of light at the back, in the rain" /></td>
</tr>
</table>

<p align="center"><sub>In LibreCorsa, on the <a href="https://github.com/librecorsa/nordschleife">Nordschleife</a></sub></p>

## Every part is there

<img src="media/apart.jpg" alt="The car taken apart: panels, wheels, wing, cage and engine" width="100%" />

Under the bonnet sits a V8 with its airbox and coolers. Inside there's a cage, a seat with belts, a switch panel and a steering wheel with working rotaries. Each part is an object of its own, so you can open it, animate it or replace it. [Here's the list](docs/MODEL.md).

## Ten liveries

<img src="media/liveries.jpg" alt="The car in its ten liveries" width="100%" />

They're in [`liveries/`](liveries/). To paint your own, take the [template](docs/PAINTING.md): all the panels lie flat on one picture.

<img src="media/paint-map.jpg" alt="The template, a finished livery on the map, and the car that wears it" width="100%" />

## Get it

The models are on the [release page](../../releases/latest):

| File | For |
| :-- | :-- |
| `lc-gt3.glb` | The whole car in single parts, for Blender, Unity, Unreal, Godot or your own engine |
| `lc-gt3-web.glb` | The small version the game loads, for three.js |

You won't find the driver or the engine sound here. Other people made those for LibreCorsa, so they stay in the game.

Would you rather change its shape? The car is written in Python, and [Blender builds it](docs/BUILDING.md) from the code in [`scripts/`](scripts/).

## What you may do

You may use it, change it, paint it, race it and share it. The licence is the [GNU AGPL 3.0](LICENSE) or later, with [two additional terms](ADDITIONAL-TERMS.md). In short:

1. **Credit LibreCorsa.** Your game's credits screen, your website or your download page has to say where the car comes from, with a link to https://librecorsa.org.
2. **Share your changes.** If you pass the car on, changed or not, people get your version of its files under this same licence.
3. **Leave the names alone.** The LibreCorsa and Alp Yalay logos on some of the liveries aren't yours to use for anything else.

<a href="https://librecorsa.org"><img src="media/car-by-librecorsa.svg" alt="Car by LibreCorsa" height="48" /></a>

Use this badge ([for light pages](media/car-by-librecorsa-on-light.svg), [in one colour](media/car-by-librecorsa-mono.svg)) or this text:

```html
LC-GT3 by <a href="https://librecorsa.org">LibreCorsa</a>
```

Is your project closed source, and you'd like to have the car in it? [Ask me](https://github.com/librecorsa/librecorsa/discussions).

## Support my work

This is free, and so is the game it comes from. If it saved you some work, you can [buy me a coffee](https://buymeacoffee.com/alpyalayg). You don't have to.

## Help

If something is wrong with the model, open an issue with a picture. If you painted or built something, I'd love to see it: [Discord](https://discord.gg/hCZCvsksgH), [r/librecorsa](https://www.reddit.com/r/librecorsa/).

The lettering on the liveries uses Chakra Petch, Geist and Orbitron, which come under the [SIL Open Font License](fonts/).

From [LibreCorsa](https://librecorsa.org), created by [Velosoft Studios](https://velosoft.dev).

© 2026 Alp Yalay
