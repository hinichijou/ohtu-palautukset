
from kps import KPSConfig
from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from kps_parempi_tekoaly import KPSParempiTekoaly
from tuomari import Tuomari
from inputoutput import InputOutput
from tyypit import Pelityyppi

class KPSTehdas():
    pelit = {
        Pelityyppi.VS_PELAAJA: KPSPelaajaVsPelaaja,
        Pelityyppi.HELPPO_AI: KPSTekoaly,
        Pelityyppi.VAIKEA_AI: KPSParempiTekoaly
    }

    @staticmethod
    def luo_kps(tyyppi: str, io: type[InputOutput]):
        peli = KPSTehdas.pelit.get(tyyppi)
        return peli(KPSConfig(tuomari=Tuomari(), io=io)) if peli else None
