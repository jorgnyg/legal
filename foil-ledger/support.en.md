# Support — Foil Ledger

Foil Ledger keeps a personal collection of trading card game cards: log cards you own, add a card by
pointing the camera at it, and follow card and collection value over time. It is an unofficial app,
not affiliated with Nintendo, The Pokémon Company, Creatures or GAME FREAK.

## Frequently asked

**Where is my collection stored?**
On your iPhone, in the app's own storage. There is no account and no server. Nothing is synced
between devices; export JSON or CSV from Settings if you want a copy.

**Where do prices come from?**
The card catalogue, images and prices come from the public TCGdex API. USD quotes are TCGplayer
market prices and EUR quotes are Cardmarket trend prices (average as fallback), as reported by
TCGdex. Every price line in the app shows its source and the date it was read.

**Why does a card say "No price from source"?**
Some variants, for example a reverse holo quoted in EUR, have no price in the source data. The app
never shows 0 or an estimated number in place of a missing price.

**Why is my price history short?**
TCGdex offers current prices only, no dated history. The app saves one snapshot per day on your
phone, starting the day you first open it, and builds the charts from those snapshots. Daily points
are kept for 90 days, then one point per week for up to two years.

**The app shows that prices are old**
A price older than three days gets a warning chip. Refresh when you have a connection.

**The camera does not find my card**
Hold the card flat in good light and fill the frame with it. When the image is blurry the app asks
you to hold steady instead of guessing. When the scan is unsure, the confirm sheet shows the top
five candidates, and "Search instead" finds the card by name or collector number. Nothing is added
without your confirmation.

**Do I need a connection?**
The first launch downloads the card catalogue, about 2.4 MB. After that the app works offline with
the prices it last read.

**How do I change currency?**
Settings has a EUR / USD switch. Prices and totals use the quote in the chosen currency; totals
count only cards that have a quote in it and say how many cards were left out.

**Can I export my collection?**
Yes: Settings, export JSON or CSV, shared through the system share sheet.

**What happens if I delete the app?**
Everything stored on the phone is removed. Export first if you want to keep a copy.

## Contact

Send an email to hello@newfarm.dev. Mention your iPhone model, iOS version, and what you were doing
when the problem appeared.
