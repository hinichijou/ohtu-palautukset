from tyypit import KPSLiike

# "Muistava tekoäly"
class TekoalyParannettu:
    def __init__(self, muistin_koko):
        self._muisti = [None] * muistin_koko
        self._vapaa_muisti_indeksi = 0

    def aseta_siirto(self, siirto):
        # jos muisti täyttyy, unohdetaan viimeinen alkio
        if self._vapaa_muisti_indeksi == len(self._muisti):
            for i in range(1, len(self._muisti)):
                self._muisti[i - 1] = self._muisti[i]

            self._vapaa_muisti_indeksi = self._vapaa_muisti_indeksi - 1

        self._muisti[self._vapaa_muisti_indeksi] = siirto
        self._vapaa_muisti_indeksi = self._vapaa_muisti_indeksi + 1

    def on_uniikki_maksimi(self, avain, laskuri):
        for k, v in laskuri.items():
            if avain != k and laskuri[avain] <= v:
                return False

        return True

    def anna_siirto(self):
        if self._vapaa_muisti_indeksi <= 1:
            return KPSLiike.KIVI

        viimeisin_siirto = self._muisti[self._vapaa_muisti_indeksi - 1]

        laskuri = { KPSLiike.KIVI: 0, KPSLiike.PAPERI: 0, KPSLiike.SAKSET: 0 }

        for i in range(self._vapaa_muisti_indeksi - 1):
            if viimeisin_siirto == self._muisti[i]:
                seuraava = self._muisti[i + 1]
                laskuri[seuraava] += 1

        # Tehdään siirron valinta esimerkiksi seuraavasti;
        # - jos kiviä eniten, annetaan aina paperi
        # - jos papereita eniten, annetaan aina sakset
        # muulloin annetaan aina kivi

        if self.on_uniikki_maksimi(KPSLiike.KIVI, laskuri):
            return KPSLiike.PAPERI

        if self.on_uniikki_maksimi(KPSLiike.PAPERI, laskuri):
            return KPSLiike.SAKSET

        return KPSLiike.KIVI

        # Tehokkaampiakin tapoja löytyy, mutta niistä lisää
        # Johdatus Tekoälyyn kurssilla!
