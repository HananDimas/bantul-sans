# Bantul Sans

![Bantul Sans specimen](documentation/contoh.png)

Bantul Sans is a geometric sans serif named after Bantul, a regency on the south coast of Yogyakarta, Indonesia. The legs of **R** and **K** and the tail of **Q** slope down and level out like the sand dunes (*gumuk pasir*) of Parangtritis, echoing the tails of the lowercase **l** and **t**.

It takes its general direction from the friendly geometry of Plus Jakarta Sans. All outlines were drawn from scratch, and no font data from that typeface is included.

## Features

- Six weights: Light, Regular, Medium, SemiBold, Bold, ExtraBold
- Variable font with a weight axis from 300 to 800
- 405 encoded characters, covering Indonesian and many European languages, plus letters for Arabic transliteration such as ḥ ṣ ṭ ẓ ā ī ū

| OpenType feature | Effect |
|---|---|
| `ss01` | Single-storey a |
| `ss02` | Straight l |
| `ss03` | R, K and Q without the dune tail |
| `tnum` | Tabular figures for tables |

There is no italic yet.

## Install

Install the files in `fonts/ttf`, **or** the one in `fonts/variable`. Do not install both, because the names will clash. For logos, use the files in `fonts/ttf`, whose outlines are already merged.

## Use on the web

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/HananDimas/bantul-sans@v1.302/web/bantul-sans.css">
```

```css
body { font-family: "Bantul Sans", sans-serif; }
h1   { font-weight: 800; }
```

## Build

The sources are UFO masters (Light, Regular, ExtraBold) joined by `sources/BantulSans.designspace`.

```
pip install -r requirements.txt
gftools builder sources/config.yaml
```

The same build runs in GitHub Actions on every push. The Python code that first drew the letterforms is kept in `sources/drawing`.

## Bahasa Indonesia

Bantul Sans adalah huruf sans-serif geometris yang namanya diambil dari Kabupaten Bantul, Yogyakarta. Kaki *R* dan *K* serta ekor *Q* melandai seperti lereng gumuk pasir Parangtritis. Untuk memakainya, pasang semua file di folder `fonts/ttf`.

## Credits and use of AI

Designed by Hanan Dimas Prasetya. AI tools were used in this project: the outlines and build scripts were produced with Claude, an AI assistant by Anthropic, under the designer's direction.

## License

Bantul Sans is licensed under the SIL Open Font License, Version 1.1. See [OFL.txt](OFL.txt).
