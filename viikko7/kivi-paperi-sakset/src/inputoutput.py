from typing import Protocol

class InputOutput(Protocol):
    @staticmethod
    def kirjoita(viesti: str) -> None: ...

    @staticmethod
    def lue(viesti: str) -> str: ...
