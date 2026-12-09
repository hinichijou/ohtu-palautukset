---
name: ui-testaus
description: 'Testaa sovelluksen web-käyttöliittymän selaimella. Käytä kun käyttöliittymää on muutettu tai kun pyydetään testaamaan käyttöliittymä.'
---
1. Käynnistä sovellus komennolla `uv run python src/webapp.py`
2. Sovellus on saatavilla käynnistämisen jälkeen localhostin portissa 5000.
3. Testaus tulee tehdä selainta käyttäen Playwright MCP:n avulla. Tarvittava selain on jo asennettu projektiin komennolla `npx playwright install chromium`. Kyseessä on siis käyttötesti, painetaan selaimessa nappeja ja tarkkaillaan tulosteita. Tämä ei ole sama asia kuin AGENTS.md tiedostossa mainittu Robot framework test suiten ajaminen, vaan erillinen testi.
4. Sovelluksen html-koodi löytyy kansiosta @src/templates. Käytä tätä kontekstia sovelluksen toiminnan ymmärtämiseen.
5. Testaa, että peli loppuu kun toisella pelaajalla on 3 voittoa tai enemmän. esim. 3-0.
6. Testaa, että peli ei lopu, kun toisella pelaajalla on 3 voittoa tai enemmän ja toisella 2. esim. 3-2.
7. Testaa tapaus, jossa peli päättyy siihen, että pelaajien välinen ero on 2 voittoa tai enemmän kun toisella pelaajista on 3 voittoa tai enemmän. esim. 4-2.
8. Testaa virheellinen syöte, jos sellainen on mahdollista antaa.
9. Käy läpi kaikki pelimoodit: "Ihmistä vastaan", "Parannettua tekoälyä vastaan", "Tekoälyä vastaan (Tavallinen tekoäly)".
10. Varmista, että jokaisessa pelimoodissa pelaajien liikkeet näytetään oikein.
11. Varmista, että jokaisessa pelimoodissa tilanne näytetään oikein.
12. Varmista, että jokaisessa pelimoodissa tulos näytetään oikein pelin loppumisen jälkeen.
13. Varmista, että sovelluksen kaikki napit ovat painettavissa, ja toimivat oletetulla tavalla.
14. Raportoi tulokset esittämällä lista testatuista tilanteista ja niiden lopputuloksista.
15. Sulje testausta varten avattu palvelin, kun testit on suoritettu.
