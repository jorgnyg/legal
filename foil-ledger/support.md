# Support — Foil Ledger

Foil Ledger holder orden på en egen samling av kort fra samlekortspill: registrer kort du eier, legg
til et kort ved å peke kameraet mot det, og følg verdien av kortet og samlingen over tid. Appen er
uoffisiell og ikke tilknyttet Nintendo, The Pokémon Company, Creatures eller GAME FREAK.

## Ofte spurt

**Hvor lagres samlingen?**
På iPhonen, i appens eget lager. Det finnes ingen konto og ingen server, og ingenting synkroniseres
mellom enheter. Eksporter JSON eller CSV fra Innstillinger om du vil ha en kopi.

**Hvor kommer prisene fra?**
Kortkatalog, bilder og priser kommer fra det offentlige TCGdex-API-et. USD-priser er TCGplayers
markedspris og EUR-priser er Cardmarkets trendpris (gjennomsnitt som reserve), slik TCGdex oppgir
dem. Hver prislinje i appen viser kilde og datoen prisen ble lest.

**Hvorfor står det «No price from source» på et kort?**
Enkelte varianter, for eksempel reverse holo i EUR, har ingen pris i kildedataene. Appen viser aldri
0 eller et anslått tall i stedet for en pris som mangler.

**Hvorfor er prishistorikken kort?**
TCGdex har bare dagens priser, ingen datert historikk. Appen lagrer ett prispunkt per dag på
telefonen, fra dagen du åpner den første gang, og tegner kurvene fra disse punktene. Dagspunkter
beholdes i 90 dager, deretter ett punkt per uke i inntil to år.

**Appen viser at prisene er gamle**
En pris eldre enn tre dager får en advarsel. Oppdater når du har nett.

**Kameraet finner ikke kortet**
Hold kortet flatt i godt lys og fyll bildet med det. Er bildet uskarpt, ber appen deg holde stille i
stedet for å gjette. Er skanningen usikker, viser bekreftelsesarket de fem beste forslagene, og
«Search instead» finner kortet på navn eller samlernummer. Ingenting legges til uten at du bekrefter.

**Trenger jeg nett?**
Første gang lastes kortkatalogen ned, rundt 2,4 MB. Etterpå virker appen uten nett med prisene den
sist leste.

**Hvordan bytter jeg valuta?**
Innstillinger har en bryter for EUR / USD. Priser og totaler bruker prisen i valgt valuta; totalene
teller bare kort som har en pris i den valutaen, og sier hvor mange kort som er utelatt.

**Kan jeg eksportere samlingen?**
Ja: Innstillinger, eksporter JSON eller CSV, og del via systemets delingsark.

**Hva skjer om jeg sletter appen?**
Alt som er lagret på telefonen, fjernes. Eksporter først om du vil beholde en kopi.

## Kontakt

Send en e-post til hello@newfarm.dev. Oppgi iPhone-modell, iOS-versjon og hva du gjorde da
problemet oppstod.
