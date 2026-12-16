# nasr jackson: motion kit (Remotion)

Original brand graphics for the channel, rendered from code. Change any text and re-render in seconds.

| Composition | What | Output |
|---|---|---|
| `Intro` / `Intro-Vertical` | 4 s sting: route draws home → away, name lands, letterbox closes | mp4 |
| `LowerThird` / `-Vertical` | name + role, right side | ProRes 4444 with alpha |
| `LocationCard` / `-Vertical` | pin drops, city, country, coordinates type out | ProRes 4444 with alpha |
| `ChapterCard` / `-Vertical` | big outlined number, chapter title, journey-progress route | mp4 |
| `RouteWipe` / `-Vertical` | 1 s transition. Fully covered at frame 15, so cut there | ProRes 4444 with alpha |
| `EndScreen` | 20 s. Boxes line up with YouTube end-screen elements | mp4 |
| `Showcase` | everything in one clip, for review | mp4 |

## On the Mac
```bash
cd ~/Projects/6_FINAL/brand/nasr-jackson/motion-kit
npm install          # first time only
npm run studio       # opens the editor in the browser: change text live
./render_kit.sh      # renders everything into out/
```

One piece with your own text:
```bash
npx remotion render LowerThird out/guest.mov --codec=prores --prores-profile=4444 \
  --pixel-format=yuva444p10le --image-format=png \
  --props='{"name":"أحمد","title":"مهندس في برلين"}'
npx remotion render ChapterCard out/ch3.mp4 \
  --props='{"number":"03","label":"الفصل الثالث","title":"أول شتا لوحدي","chapter":3,"total":8}'
npx remotion render LocationCard out/berlin.mov --codec=prores --prores-profile=4444 \
  --pixel-format=yuva444p10le --image-format=png \
  --props='{"city":"برلين","country":"ألمانيا","coords":"52.5200° N, 13.4050° E"}'
```

## In Final Cut Pro
- Drag the `.mov` files onto a connected lane above your clip. The alpha is kept, so you see through it.
- RouteWipe: place it so its middle frame (0:15) sits on your cut.
- Or ask Claude: "حط lower third باسم X عند 0:12 في المشروع" and the `final-cut` MCP places it in the FCPXML.

Colours, fonts and the easing curve live in `src/brand.ts`. Rules are in `../brand.md`.
Fonts are OFL (licences in `public/fonts/`).
