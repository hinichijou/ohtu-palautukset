from tyypit import KPSLiike

# Luokka pitää kirjaa ensimmäisen ja toisen pelaajan pisteistä sekä tasapelien määrästä.
class Tuomari:
    VOITTAMISEEN_VOITTOJA_MIN = 3
    VOITTAMISEEN_JOHTO_MIN = 2
    voittotilat = {
        (KPSLiike.KIVI, KPSLiike.SAKSET),
        (KPSLiike.SAKSET, KPSLiike.PAPERI),
        (KPSLiike.PAPERI, KPSLiike.KIVI)
    }

    def __init__(self):
        self.__ekan_pisteet = 0
        self.__tokan_pisteet = 0
        self.__tasapelit = 0

    def kirjaa_siirto(self, ekan_siirto, tokan_siirto):
        if self._tasapeli(ekan_siirto, tokan_siirto):
            self.__tasapelit = self.__tasapelit + 1
        elif self._eka_voittaa(ekan_siirto, tokan_siirto):
            self.__ekan_pisteet = self.__ekan_pisteet + 1
        else:
            self.__tokan_pisteet = self.__tokan_pisteet + 1

    def __str__(self):
        return f"Pelitilanne: {self.__ekan_pisteet} - {self.__tokan_pisteet}\nTasapelit: {self.__tasapelit}"

    # sisäinen metodi, jolla tarkastetaan tuliko tasapeli
    def _tasapeli(self, eka, toka):
        return eka == toka

    # sisäinen metodi joka tarkastaa voittaako eka pelaaja tokan
    def _eka_voittaa(self, eka, toka):
        return (eka, toka) in Tuomari.voittotilat

    # metodi, joka tarkastaa täyttyvätkö voiton vaatimukset
    def _onko_pelaaja_voittanut(self, voitot_tarkasteltava, voitot_vastustaja):
        return (
            voitot_tarkasteltava >= Tuomari.VOITTAMISEEN_VOITTOJA_MIN
            and voitot_tarkasteltava - voitot_vastustaja >= Tuomari.VOITTAMISEEN_JOHTO_MIN
        )

    # metodi, joka tarkastaa onko peli loppunut
    def _onko_voitto(self):
        return (
            self._onko_pelaaja_voittanut(self.__ekan_pisteet, self.__tokan_pisteet)
            or self._onko_pelaaja_voittanut(self.__tokan_pisteet, self.__ekan_pisteet)
        )

    def tila(self):
        return (
            self.__ekan_pisteet,
            self.__tokan_pisteet,
            self.__tasapelit,
            self._onko_voitto()
        )
