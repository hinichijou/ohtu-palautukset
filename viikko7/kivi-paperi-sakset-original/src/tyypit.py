from enum import StrEnum

class Pelityyppi(StrEnum):
    VS_PELAAJA = "a",
    HELPPO_AI = "b",
    VAIKEA_AI = "c"

class KSPLiike(StrEnum):
    KIVI = "k",
    SAKSET = "s",
    PAPERI = "p"