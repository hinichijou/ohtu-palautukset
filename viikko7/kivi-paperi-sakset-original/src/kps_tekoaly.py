from kps import AIKiviPaperiSakset, KPSConfig
from tekoaly import Tekoaly

class KPSTekoaly(AIKiviPaperiSakset):
    def __init__(self, config: KPSConfig):
        super().__init__(config, Tekoaly())
