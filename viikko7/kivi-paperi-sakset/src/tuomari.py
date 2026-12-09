from tyypit import KPSLiike

# Luokka pitää kirjaa ensimmäisen ja toisen pelaajan pisteistä sekä tasapelien määrästä.
class Tuomari:
    VOITTO_RAJA = 5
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

    def tila(self):
        return (
            self.__ekan_pisteet,
            self.__tokan_pisteet,
            self.__tasapelit,
            self.__ekan_pisteet >= Tuomari.VOITTO_RAJA
            or self.__tokan_pisteet >= Tuomari.VOITTO_RAJA,
        )
