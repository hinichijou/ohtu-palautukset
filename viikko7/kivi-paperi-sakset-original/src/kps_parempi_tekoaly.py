from kps import AIKiviPaperiSakset, KPSConfig
from tekoaly_parannettu import TekoalyParannettu

class KPSParempiTekoaly(AIKiviPaperiSakset):
    def __init__(self, config: KPSConfig):
        super().__init__(config, TekoalyParannettu(10))
