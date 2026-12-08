from tyypit import KSPLiike

class Tekoaly:
    siirrot = {0: KSPLiike.KIVI, 1: KSPLiike.PAPERI, 2: KSPLiike.SAKSET}

    def __init__(self):
        self._siirto = 0

    def anna_siirto(self):
        self._siirto = (self._siirto + 1) % 3
        return Tekoaly.siirrot.get(self._siirto, KSPLiike.SAKSET)

    def aseta_siirto(self, siirto):
        # ei tehdä mitään
        pass
