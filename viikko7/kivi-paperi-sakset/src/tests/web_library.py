import sys
from pathlib import Path

SRC_DIRECTORY = Path(__file__).resolve().parents[1]
if str(SRC_DIRECTORY) not in sys.path:
    sys.path.insert(0, str(SRC_DIRECTORY))

from webapp import luo_sovellus


class WebLibrary:
    def __init__(self):
        self._client = None
        self._response = None

    def create_client(self):
        app = luo_sovellus({"TESTING": True, "SECRET_KEY": "robot-test"})
        self._client = app.test_client()

    def get_index(self):
        self._response = self._client.get("/")

    def start_game(self, mode):
        self._response = self._client.post("/aloita", data={"mode": mode})

    def make_move(self, move):
        self._response = self._client.post("/siirto", data={"move": move})

    def response_status_should_be(self, status):
        assert self._response.status_code == int(status)

    def response_should_contain(self, text):
        assert text in self._response.get_data(as_text=True)
