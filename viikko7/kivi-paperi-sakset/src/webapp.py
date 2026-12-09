from dataclasses import dataclass
from queue import Queue
from threading import Condition
from threading import Thread
from uuid import uuid4

from flask import Flask, redirect, render_template, request, session, url_for

from inputoutput import InputOutput
from kpstehdas import KPSTehdas
from tyypit import KSPLiike, Pelityyppi


@dataclass
class Pelitila:  # pylint: disable=too-many-instance-attributes
    pelityyppi: str
    peli: object = None
    io: object = None
    odottava_siirto: str = None
    pelaajan_siirto: str = None
    vastustajan_siirto: str = None
    kierroksen_tulos: str = None
    ekan_pisteet: int = 0
    tokan_pisteet: int = 0
    tasapelit: int = 0
    peli_loppu: bool = False


class WebIO(InputOutput):
    def __init__(self):
        self.__siirrot = Queue()
        self.__viestit = []
        self.__ehto = Condition()

    def kirjoita(self, viesti: str = ""):
        with self.__ehto:
            self.__viestit.append(str(viesti))
            self.__ehto.notify_all()

    def lue(self, _viesti: str = ""):
        return self.__siirrot.get()

    def lisaa_siirto(self, uusi_siirto):
        self.__siirrot.put(uusi_siirto)

    def viestit(self):
        return tuple(self.__viestit)

    def odota_pisteviestia(self, edellinen_maara):
        with self.__ehto:
            if not self.__ehto.wait_for(
                lambda: any(
                    viesti.startswith("Pelitilanne:")
                    for viesti in self.__viestit[edellinen_maara:]
                ),
                timeout=5,
            ):
                raise RuntimeError("Kierroksen tulosta ei saatu")


def lue_pistetilanne(viestit):
    for viesti in reversed(viestit):
        if viesti.startswith("Pelitilanne:"):
            rivit = viesti.splitlines()
            pisteet = rivit[0].split("Pelitilanne:", 1)[1].strip()
            ekan_pisteet, tokan_pisteet = (int(osat.strip()) for osat in pisteet.split("-", 1))
            tasapelit = int(rivit[1].split("Tasapelit:", 1)[1].strip())
            return (ekan_pisteet, tokan_pisteet), tasapelit
    return (0, 0), 0


def pelaa_kierros(pelitila, nimet):
    pisteet, tasapelit = lue_pistetilanne(pelitila.io.viestit())
    kierroksen_tulos = vertaile_pisteet(
        ((pelitila.ekan_pisteet, pelitila.tokan_pisteet), pelitila.tasapelit),
        (pisteet, tasapelit),
        nimet,
    )
    pelitila.kierroksen_tulos = kierroksen_tulos
    pelitila.ekan_pisteet, pelitila.tokan_pisteet = pisteet
    pelitila.tasapelit = tasapelit
    pelitila.peli_loppu = (
        pelitila.ekan_pisteet >= 5 or pelitila.tokan_pisteet >= 5
    )


def lue_vastustajan_siirto(viestit):
    for viesti in reversed(viestit):
        if viesti.startswith("Tietokone valitsi:"):
            return viesti.split(":", 1)[1].strip()
    return None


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
    pelitila = hae_pelitila()
    if pelitila is not None:
        pelitila.io.lisaa_siirto("")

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

    app.config["PELIT"][peli_id] = Pelitila(
        pelityyppi=pelityyppi,
        peli=pelin_toteutus,
        io=io,
    )
    Thread(target=pelin_toteutus.pelaa, daemon=True).start()
    session["peli_id"] = peli_id
    return redirect(url_for("peli"))


@app.route("/peli")
def peli():
    pelitila = hae_pelitila()
    if pelitila is None:
        return redirect(url_for("aloitus"))

    return render_template(
        "game.html",
        moves=(
            (KSPLiike.KIVI, "Kivi", "🪨"),
            (KSPLiike.PAPERI, "Paperi", "📄"),
            (KSPLiike.SAKSET, "Sakset", "✂️"),
        ),
        move_icons={
            KSPLiike.KIVI: "🪨",
            KSPLiike.PAPERI: "📄",
            KSPLiike.SAKSET: "✂️",
        },
        pelitila=pelitila,
    )


@app.route("/siirto", methods=["POST"])
def siirto():
    pelitila = hae_pelitila()
    if pelitila is None:
        return redirect(url_for("aloitus"))

    valittu_siirto = request.form.get("move")

    if pelitila.pelityyppi == Pelityyppi.VS_PELAAJA:
        if pelitila.odottava_siirto is None:
            pelitila.odottava_siirto = valittu_siirto
            pelitila.pelaajan_siirto = valittu_siirto
            pelitila.vastustajan_siirto = None
            pelitila.kierroksen_tulos = None
        else:
            pelaajan_siirto = pelitila.odottava_siirto
            pelitila.pelaajan_siirto = pelaajan_siirto
            pelitila.vastustajan_siirto = valittu_siirto
            pelitila.odottava_siirto = None

            pelitila.io.lisaa_siirto(pelaajan_siirto)
            pelitila.io.lisaa_siirto(valittu_siirto)
            pelitila.io.odota_pisteviestia(len(pelitila.io.viestit()))
            pelaa_kierros(pelitila, ("Pelaaja 1", "Pelaaja 2"))
    else:
        pelitila.io.lisaa_siirto(valittu_siirto)
        pelitila.io.odota_pisteviestia(len(pelitila.io.viestit()))
        pelaa_kierros(pelitila, ("Pelaaja", "Tekoäly"))
        pelitila.pelaajan_siirto = valittu_siirto
        pelitila.vastustajan_siirto = lue_vastustajan_siirto(pelitila.io.viestit())

    return redirect(url_for("peli"))


def luo_sovellus(test_config=None):
    if test_config:
        app.config.update(test_config)
    app.config["PELIT"] = {}
    return app


sovellus = luo_sovellus()


if __name__ == "__main__":
    sovellus.run(debug=True)
