from tyypit import KPSLiike

class Tekoaly:
    siirrot = {0: KPSLiike.KIVI, 1: KPSLiike.PAPERI, 2: KPSLiike.SAKSET}

    def __init__(self):
        self._siirto = 0

    def anna_siirto(self):
        self._siirto = (self._siirto + 1) % 3
        return Tekoaly.siirrot.get(self._siirto, KPSLiike.SAKSET)

    def aseta_siirto(self, siirto):
        # ei tehdä mitään
        pass
