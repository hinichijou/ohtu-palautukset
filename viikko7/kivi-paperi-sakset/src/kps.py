from abc import ABC, abstractmethod
from typing import TypedDict
from tuomari import Tuomari
from kps_ai import AI
from inputoutput import InputOutput, PelitilanTiedot
from tyypit import KPSLiike

class KPSConfig(TypedDict):
    tuomari: Tuomari
    io: InputOutput

class KiviPaperiSakset(ABC):
    def __init__(self, config: KPSConfig):
        self._tuomari = config.get("tuomari")
        self._io = config.get("io")
        self._siirrot = { KPSLiike.KIVI, KPSLiike.PAPERI, KPSLiike.SAKSET }

    def pelaa_kierros(self):
        ekan_siirto = self._ensimmaisen_siirto()
        tokan_siirto = None
        if self._onko_ok_siirto(ekan_siirto):
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        if self._onko_ok_siirto(ekan_siirto) and self._onko_ok_siirto(tokan_siirto):
            self._tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)

        eka_pisteet, toka_pisteet, tasapelit, peli_loppu = self._tuomari.tila()

        tila = PelitilanTiedot(
            eka_siirto=str(ekan_siirto),
            toka_siirto=str(tokan_siirto) if tokan_siirto is not None else None,
            eka_pisteet=eka_pisteet,
            toka_pisteet=toka_pisteet,
            tasapelit=tasapelit,
            peli_loppu=peli_loppu,
        )
        self._io.kirjoita_tila(tila)
        if not self._onko_ok_siirto(ekan_siirto) or not self._onko_ok_siirto(tokan_siirto):
            return None
        return tila

    def _ensimmaisen_siirto(self):
        return self._io.lue("Ensimmäisen pelaajan siirto: ")

    # tämän metodin toteutus vaihtelee eri pelityypeissä
    @abstractmethod
    def _toisen_siirto(self, ensimmaisen_siirto):
        pass

    def _onko_ok_siirto(self, siirto):
        return siirto in self._siirrot

# Koska siirto on ainut ero pelien välillä tässä vaiheessa olisin itse tehnyt pelaajaoliot, jotka toteuttavat siirron
# ja injektoinut ne pelille. Annettu speksi ei kuitenkaan tätä hyväksyisi. Mielestäni perintä on tällä speksillä ihan
# perusteltu ratkaisu, koska molempien AI pelien toisen_siirto voidaan toteuttaa täsmälleen samalla tavalla.
# KPSTekoaly ja KPSParempiTekoaly redusoituu käytännössä konstruktoreiksi
class AIKiviPaperiSakset(KiviPaperiSakset):
    def __init__(self, config: KPSConfig, tekoaly: AI):
        super().__init__(config)
        self._tekoaly = tekoaly

    def _toisen_siirto(self, ensimmaisen_siirto):
        siirto = self._tekoaly.anna_siirto()
        self._io.kirjoita(f"Tietokone valitsi: {siirto}")
        self._tekoaly.aseta_siirto(ensimmaisen_siirto)
        return siirto
