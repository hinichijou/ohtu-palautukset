import sys
from pathlib import Path

SRC_DIRECTORY = Path(__file__).resolve().parents[1]
if str(SRC_DIRECTORY) not in sys.path:
    sys.path.insert(0, str(SRC_DIRECTORY))

from kpstehdas import KPSTehdas
from inputoutput import PelitilanTiedot
from tyypit import Pelityyppi


class RoundIO:
    def __init__(self, moves):
        self._moves = list(moves)
        self._tila = None
        self.prompts = []

    def kirjoita(self, _viesti):
        pass

    def kirjoita_tila(self, tila):
        self._tila = tila

    def hae_tila(self):
        return self._tila

    def lue(self, viesti):
        self.prompts.append(viesti)
        return self._moves.pop(0)


class WebLibrary:
    def __init__(self):
        self._client = None
        self._response = None
        self._round_state = None
        self._prompt_count = 0

    def play_player_round(self, *moves):
        io = RoundIO(moves)
        peli = KPSTehdas.luo_kps(Pelityyppi.VS_PELAAJA, io)
        peli.pelaa_kierros()
        self._round_state = io.hae_tila()
        self._prompt_count = len(io.prompts)

    def stored_round_moves_should_be(self, first, second):
        assert self._round_state.eka_siirto == first
        assert self._round_state.toka_siirto == second

    def stored_round_score_should_be(self, first, second, ties):
        assert self._round_state.eka_pisteet == int(first)
        assert self._round_state.toka_pisteet == int(second)
        assert self._round_state.tasapelit == int(ties)

    def round_state_should_contain(self, first_move, second_move, first_score, second_score, ties, finished):
        assert isinstance(self._round_state, PelitilanTiedot)
        assert self._round_state.eka_siirto == first_move
        if second_move == "None":
            assert self._round_state.toka_siirto is None
        else:
            assert self._round_state.toka_siirto == second_move
        assert self._round_state.eka_pisteet == int(first_score)
        assert self._round_state.toka_pisteet == int(second_score)
        assert self._round_state.tasapelit == int(ties)
        assert self._round_state.peli_loppu is (finished == "True")

    def prompt_count_should_be(self, count):
        assert self._prompt_count == int(count)


_WEB_LIBRARY = WebLibrary()


def play_player_round(*moves):
    _WEB_LIBRARY.play_player_round(*moves)


def stored_round_moves_should_be(first, second):
    _WEB_LIBRARY.stored_round_moves_should_be(first, second)


def stored_round_score_should_be(first, second, ties):
    _WEB_LIBRARY.stored_round_score_should_be(first, second, ties)


def round_state_should_contain(first_move, second_move, first_score, second_score, ties, finished):
    _WEB_LIBRARY.round_state_should_contain(
        first_move, second_move, first_score, second_score, ties, finished
    )

def prompt_count_should_be(count):
    _WEB_LIBRARY.prompt_count_should_be(count)
