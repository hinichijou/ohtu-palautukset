# Kivi-Paperi-Sakset

Kivi-paperi-sakset-peli toimii sekä komentorivillä että Flask-pohjaisella web-käyttöliittymällä.

## Vaatimukset

- Python 3.14
- uv

## Asennus

Projektin Python-riippuvuudet ja kehitystyökalut asennetaan uv:n kautta:

```bash
uv sync
```

Web-testien Chromium-selain asennetaan komennolla:

```bash
uv run rfbrowser install chromium
```

## Komentoriviversio

Aja komentoriviversio projektin juurihakemistosta:

```bash
uv run src/index.py
```

Valitse pelityyppi syöttämällä `a`, `b` tai `c`. Peli päättyy, kun siirto ei ole `k`, `p` tai `s`.

## Web-sovellus

Käynnistä Flask-sovellus projektin juurihakemistosta:

```bash
uv run python src/webapp.py
```

Avaa selain osoitteessa:

```text
http://127.0.0.1:5000
```

Valitse ensin vastustaja. Valitse sitten kivi-, paperi- tai sakset-nappi. Pelaajan siirto, vastustajan siirto, kierroksen tulos ja tilanne näytetään pelinäkymässä.

## Testit

Robot Framework -testit sijaitsevat kansiossa `src/tests`.

Ajantasainen selainpohjainen testisarja:

```bash
uv run robot src/tests/web.robot
```

Projektille voidaan ajaa Playwright MCP selaintestit skillillä `.opencode/skills/ui-testaus/SKILL.md`. Projektiin tulee ensin asentaa testiselain komennolla `npx playwright install chromium`. Komennon käyttäminen vaatii Node.js -asennuksen.

## Linttaus

Pylint ajetaan koko `src`-hakemistolle:

```bash
uv run pylint src
```

Pylintin pistemäärän tulee säilyä 10/10.
