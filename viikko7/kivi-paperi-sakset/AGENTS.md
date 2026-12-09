# Agent Instructions

## Project overview
- Small Python 3.14 implementation of rock-paper-scissors with both a command-line interface and a Flask web interface.
- Source is intentionally flat under `src/`; modules import sibling modules directly, for example `from tuomari import Tuomari`.
- Runtime and development dependencies are declared in `pyproject.toml` and locked by uv.

## Run and test
- Run the command-line application from the workspace root with `uv run src/index.py` (this project declares Python 3.14 in `.python-version`).
- Run the Flask web application with `uv run python src/webapp.py`, then open `http://127.0.0.1:5000`.
- All packages are managed with uv and must be installed with `uv add` or `uv add --dev`; do not use pip or other package managers.
- Run Python tools and package commands through the project environment with `uv run`, for example `uv run pylint`, `uv run robot`, or `uv run python`.
- Run Pylint across `src` after code changes and keep the score at 10/10.
- Use Robot Framework for all automated tests, with any required libraries added through uv.
- Install the Chromium browser for browser tests with `uv run rfbrowser install chromium`.
- Use a real browser in automated UI tests by using the Robot Framework Browser library and run suites with `uv run robot`.
- Restart the Flask server before running tests, and close it after the test suite has finished.
- Place all created tests in `src/tests` and mock I/O through the `InputOutput` protocol rather than calling `input()` or `print()` directly.
- Follow TDD in small steps: add a test first and confirm it fails for the intended reason; make the smallest implementation change that makes it pass; rerun and confirm it passes; then refactor for no duplication, clear structure, and clear naming while preserving behavior.

## Architecture and conventions
- `src/index.py` is the command-line composition root and menu loop.
- `src/webapp.py` is the Flask web composition root and session-based game controller.
- Place all HTML code in `src/templates`; do not keep HTML in Python source or other files.
- Place web styles and static assets in `src/static`; use Flask's `static_folder` integration rather than embedding styles in Python or HTML.
- `src/kpstehdas.py` maps `Pelityyppi` menu choices to concrete game classes.
- `src/kps.py` contains the shared game loop and AI-base behavior. Do not duplicate the round loop in concrete game classes.
- Concrete game types live in `kps_pelaaja_vs_pelaaja.py`, `kps_tekoaly.py`, and `kps_parempi_tekoaly.py`.
- AI implementations implement the `AI` protocol (`aseta_siirto`, `anna_siirto`) from `src/kps_ai.py`.
- Console interaction is separated behind `InputOutput` in `src/inputoutput.py`; use `KonsoliIO` for the real application.
- Valid moves and menu choices are `StrEnum` values in `src/tyypit.py`. Preserve the Finnish strings and enum names used by existing code.
- Scoring belongs to `Tuomari`; valid move termination belongs to `KiviPaperiSakset`.

## Editing guidance
- Use the existing code and established abstractions as much as possible; do not re-implement game logic that already exists.
- Keep changes narrow and preserve existing public class and method names unless the request explicitly changes the exercise API.
- Use direct sibling imports and avoid introducing package-relative imports or build-tool configuration without a clear need.
- Preserve Finnish naming and console messages where extending existing behavior.
- Run the app once after gameplay or I/O changes and note any input needed for manual verification.

