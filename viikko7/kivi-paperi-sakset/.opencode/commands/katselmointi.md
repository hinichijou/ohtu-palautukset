---
description: Katselmoi koko projektin koodin
agent: plan
---

- Katselmoi projektin koodi.
- Katselmointi kohdistuu koko projektiin, eikä sitä saa rajata git diffiin eli viimeisimpiin muutoksiin.
- Muodosta ensin luettelon projektin kaikista lähdekoodi- ja testitiedostoista ja käy jokainen läpi.
- Tee katselmointi itse, älä delegoi sitä aliagentille.
- Älä muuta tiedostoja katselmoinnin aikana.
- Jokainen näkökulma tulee käsitellä omassa osiossaan, ja jos jostain näkökulmasta ei löydy huomautettavaa, se kerrotaan perusteluineen.
- Jokaisesta löydöksestä tulee kertoa tiedosto ja rivit sekä korjausehdotus.
- Raportin lopussa tulee luetella kaikki läpikäydyt tiedostot.
- Tarkastele raportissa noudattaako toteutus hyviä suunnitteluperiaatteita:
    - Onko koodi toisteista, rikkooko se DRY-periaattetta?
    - Onko koodissa turhia riippuvuuksia?
    - Koheesion taso?
    - Onko koodi testattavaa?
    - Onko koodi selkeää?
    - Toteutuuko YAGNI-periaate?
    - Onko code smell -tapauksia nähtävissä?
    - yms.
- Tarkastele raportissa onko sovelluksessa käytetyt suunnittelumallit perusteltuja.
- Tarkastele raportissa testien kattavuutta ja laatua.
- Tarkastele raportissa tietoturvaa, esim. onko sovellus käynnistetty debug=True-asetuksella, onko koodissa kovakoodattuja salaisuuksia,  validoidaanko käyttäjän syöte yms.