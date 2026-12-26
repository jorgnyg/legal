# Juridiske sider for appene

Én offentlig side for personvern og support, med én mappe per app. GitHub Pages serverer roten, så
URL-ene blir:

- `https://jorgnyg.github.io/legal/` — forside med alle appene
- `https://jorgnyg.github.io/legal/claimpack/` — ClaimPack
- `https://jorgnyg.github.io/legal/exifkit/` — ExifKit
- `https://jorgnyg.github.io/legal/lighthike/` — LightHike
- `https://jorgnyg.github.io/legal/co-parenting-record/` — Co-Parenting Record

## Legge til eller endre tekst

Hver appmappe har fire filer: `privacy.md`, `support.md` og de engelske `privacy.en.md` og
`support.en.md`. Rediger dem og kjør

    python3 bygg.py

Da skrives `index.html` i hver mappe og i roten. `lighthike/` er en ferdig side som ikke bygges.

## Hvorfor ett repo

Ett sted å rette tekst, én URL å oppdatere per app i App Store Connect, og ingen risiko for at en app
peker på en side som er slettet. LightHike lå tidligere i `lighthike-ios-legal`; den gamle adressen
kan bli stående som den er til den byttes i App Store Connect.

<!-- rebuild 2026-11-29T14:31:38Z -->
