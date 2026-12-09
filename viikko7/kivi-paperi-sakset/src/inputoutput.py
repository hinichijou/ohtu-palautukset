from abc import ABC, abstractmethod
from typing import NamedTuple


class PelitilanTiedot(NamedTuple):
    eka_siirto: str
    toka_siirto: str | None
    eka_pisteet: int
    toka_pisteet: int
    tasapelit: int
    peli_loppu: bool


class InputOutput(ABC):
    def __init__(self):
        self.__tila = None

    @abstractmethod
    def kirjoita(self, viesti: str) -> None:
        raise NotImplementedError

    def kirjoita_tila(self, tila: PelitilanTiedot) -> None:
        self.__tila = tila
        self.kirjoita(f"Pelitilanne: {tila.eka_pisteet} - {tila.toka_pisteet}")
        self.kirjoita(f"Tasapelit: {tila.tasapelit}")

    def hae_tila(self) -> PelitilanTiedot | None:
        return self.__tila

    @abstractmethod
    def lue(self, viesti: str) -> str:
        raise NotImplementedError
