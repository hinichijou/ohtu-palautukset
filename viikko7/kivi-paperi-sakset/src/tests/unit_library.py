"""Robot Framework keywords for isolated game-logic tests."""

import sys
from pathlib import Path

SRC_DIRECTORY = Path(__file__).resolve().parents[1]
if str(SRC_DIRECTORY) not in sys.path:
    sys.path.insert(0, str(SRC_DIRECTORY))

from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu
from tuomari import Tuomari


class TestIO:
    """Minimal in-memory I/O for a single game round."""

    def __init__(self, moves):
        self.moves = list(moves)
        self.read_count = 0
        self.state = None

    def kirjoita(self, _message=""):
        pass

    def lue(self, _prompt=""):
        self.read_count += 1
        return self.moves.pop(0)

    def kirjoita_tila(self, state):
        self.state = state

    def hae_tila(self):
        return self.state


_state = None
_read_count = 0
_game_finished = False
_referee = None


def reset_unit_state():
    global _state, _read_count, _game_finished, _referee
    _state = None
    _read_count = 0
    _game_finished = False
    _referee = None


def pelaa_kierros(*moves):
    global _state, _read_count
    io = TestIO(moves)
    game = KPSPelaajaVsPelaaja({"tuomari": Tuomari(), "io": io})
    game.pelaa_kierros()
    _state = io.hae_tila()
    _read_count = io.read_count


def tila_on(first_score, second_score, ties, finished):
    assert _state is not None
    assert _state.eka_pisteet == int(first_score)
    assert _state.toka_pisteet == int(second_score)
    assert _state.tasapelit == int(ties)
    assert _state.peli_loppu is (finished.casefold() == "true")


def lukukertoja_on(count):
    assert _read_count == int(count)


def voittavat_siirrot_ovat(*move_pairs):
    referee = Tuomari()
    for move_pair in move_pairs:
        first, second = move_pair.split("-")
        assert referee._eka_voittaa(first, second), f"{move_pair} ei ollut voitto"


def toista_kierrosta(first, second, count):
    global _referee, _game_finished
    if _referee is None:
        _referee = Tuomari()
    outcomes = count.split(",")
    for outcome in outcomes:
        if outcome == "first":
            _referee.kirjaa_siirto(first, second)
        elif outcome == "second":
            _referee.kirjaa_siirto(second, first)
        else:
            _referee.kirjaa_siirto(first, first)
    _game_finished = _referee.tila()[3]


def peli_ei_ole_paattynyt():
    assert not _game_finished


def peli_on_paattynyt():
    assert _game_finished


def helpon_tekoalyn_siirrot_ovat(*expected_moves):
    ai = Tekoaly()
    actual_moves = [ai.anna_siirto() for _ in expected_moves]
    assert [str(move) for move in actual_moves] == list(expected_moves)


def parannetun_tekoalyn_vastasiirto_on(*history_and_expected):
    history = history_and_expected[:-1]
    expected = history_and_expected[-1]
    ai = TekoalyParannettu(10)
    for move in history:
        ai.aseta_siirto(move)
    assert str(ai.anna_siirto()) == expected

