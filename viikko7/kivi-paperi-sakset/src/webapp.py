from dataclasses import dataclass
from uuid import uuid4

from flask import Flask, redirect, render_template, request, session, url_for

from inputoutput import InputOutput
from kpstehdas import KPSTehdas
from tyypit import KPSLiike, Pelityyppi


@dataclass
class Pelitila:
    pelityyppi: str
    peli: object = None
    io: object = None
    odottava_siirto: str = None
    kierroksen_tulos: str = None


class WebIO(InputOutput):
    def __init__(self):
        super().__init__()
        self.__siirrot = []
        self.__viestit = []

    def kirjoita(self, viesti: str = ""):
        self.__viestit.append(str(viesti))

    def lue(self, _viesti: str = ""):
        if not self.__siirrot:
            raise RuntimeError("WebIO: siirto puuttuu")
        return self.__siirrot.pop(0)

    def aseta_siirrot(self, siirrot):
        self.__siirrot = list(siirrot)

    def viestit(self):
        return tuple(self.__viestit)




def paivita_kierrostulos(pelitila, edellinen_tila, nimet):
    tila = pelitila.io.hae_tila()
    if tila is None:
        return

    vanha_tilanne = (
        (edellinen_tila.eka_pisteet, edellinen_tila.toka_pisteet),
        edellinen_tila.tasapelit,
    ) if edellinen_tila else ((0, 0), 0)
    uusi_tilanne = ((tila.eka_pisteet, tila.toka_pisteet), tila.tasapelit)
    pelitila.kierroksen_tulos = vertaile_pisteet(vanha_tilanne, uusi_tilanne, nimet)



def vertaile_pisteet(vanha_tilanne, uusi_tilanne, nimet):
    if uusi_tilanne[0][0] > vanha_tilanne[0][0]:
        return f"{nimet[0]} voitti!"
    if uusi_tilanne[0][1] > vanha_tilanne[0][1]:
        return f"{nimet[1]} voitti!"
    if uusi_tilanne[1] > vanha_tilanne[1]:
        return "Tasapeli!"
    return ""


app = Flask(__name__, template_folder="templates", static_folder="static")
app.config.from_mapping(SECRET_KEY="kivi-paperi-sakset", PELIT={})


def hae_pelitila():
    peli_id = session.get("peli_id")
    return app.config["PELIT"].get(peli_id)


@app.route("/")
def aloitus():
    return render_template(
        "index.html",
        choices=(
            (Pelityyppi.VS_PELAAJA, "Ihmistä vastaan"),
            (Pelityyppi.HELPPO_AI, "Tekoälyä vastaan"),
            (Pelityyppi.VAIKEA_AI, "Parannettua tekoälyä vastaan"),
        ),
    )


@app.route("/aloita", methods=["POST"])
def aloita():
    pelityyppi = request.form.get("mode")
    if pelityyppi not in Pelityyppi:
        return redirect(url_for("aloitus"))

    peli_id = uuid4().hex
    io = WebIO()
    pelin_toteutus = KPSTehdas.luo_kps(pelityyppi, io)

    pelitila = Pelitila(
        pelityyppi=pelityyppi,
        peli=pelin_toteutus,
        io=io,
    )
    app.config["PELIT"][peli_id] = pelitila
    session["peli_id"] = peli_id
    return redirect(url_for("peli"))


@app.route("/peli")
def peli():
    pelitila = hae_pelitila()
    if pelitila is None:
        return redirect(url_for("aloitus"))
    tila = pelitila.io.hae_tila()

    return render_template(
        "game.html",
        moves=(
            (KPSLiike.KIVI, "Kivi", "🪨"),
            (KPSLiike.PAPERI, "Paperi", "📄"),
            (KPSLiike.SAKSET, "Sakset", "✂️"),
        ),
        move_icons={
            KPSLiike.KIVI: "🪨",
            KPSLiike.PAPERI: "📄",
            KPSLiike.SAKSET: "✂️",
        },
        pelitila=pelitila,
        tila=tila,
    )


@app.route("/siirto", methods=["POST"])
def siirto():
    pelitila = hae_pelitila()
    if pelitila is None:
        return redirect(url_for("aloitus"))

    valittu_siirto = request.form.get("move")
    edellinen_tila = pelitila.io.hae_tila()

    if pelitila.pelityyppi == Pelityyppi.VS_PELAAJA:
        if pelitila.odottava_siirto is None:
            pelitila.odottava_siirto = valittu_siirto
            pelitila.kierroksen_tulos = None
        else:
            pelaajan_siirto = pelitila.odottava_siirto
            pelitila.odottava_siirto = None

            pelitila.io.aseta_siirrot([pelaajan_siirto, valittu_siirto])
            pelitila.peli.pelaa_kierros()
            paivita_kierrostulos(pelitila, edellinen_tila, ("Pelaaja 1", "Pelaaja 2"))
    else:
        pelitila.io.aseta_siirrot([valittu_siirto])
        pelitila.peli.pelaa_kierros()
        paivita_kierrostulos(pelitila, edellinen_tila, ("Pelaaja", "Tekoäly"))

    return redirect(url_for("peli"))


def luo_sovellus(test_config=None):
    if test_config:
        app.config.update(test_config)
    app.config["PELIT"] = {}
    return app


sovellus = luo_sovellus()


if __name__ == "__main__":
    sovellus.run(debug=True)
