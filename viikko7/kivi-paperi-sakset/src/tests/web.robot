*** Settings ***
Library    Browser
Library    web_library.py

Suite Setup       Open Chromium
Test Setup        Open Test Context
Test Teardown     Close Context
Suite Teardown    Close Browser

*** Variables ***
${BASE_URL}       http://127.0.0.1:5000

*** Test Cases ***
Invalid first move is included in state without reading second move
    Play Player Round    x
    Round State Should Contain    x    None    0    0    0    False
    Prompt Count Should Be    1

Invalid second move is included in state without scoring
    Play Player Round    k    x
    Round State Should Contain    k    x    0    0    0    False
    Prompt Count Should Be    2

Opponent choices are shown on the index page
    Get Text    h1    ==    Valitse pelataanko
    Get Text    body    contains    Ihmistä vastaan
    Get Text    body    contains    Tekoälyä vastaan
    Get Text    body    contains    Parannettua tekoälyä vastaan
    Get Text    body    contains    1
    Get Text    body    contains    2
    Get Text    body    contains    🤖

Unknown game page redirects to opponent selection
    Go To    ${BASE_URL}/peli
    Get Text    h1    ==    Valitse pelataanko

Two-player game shows first and second player moves
    Click    button[value="a"]
    Get Text    .game-panel > h2    ==    Ensimmäisen pelaajan siirto:
    Click    button[value="k"]
    Get Text    .game-panel > h2    ==    Toisen pelaajan siirto:
    Click    button[value="p"]
    Get Text    .round-summary    contains    Ensimmäisen pelaajan siirto: 🪨
    Get Text    .round-summary    contains    Toisen pelaajan siirto: 📄
    Get Text    .round-summary    contains    Pelaaja 2 voitti!
    Get Text    .score-player-one strong    ==    0
    Get Text    .score-player-two strong    ==    1

Two-player one win is recorded
    Click    button[value="a"]
    Click    button[value="s"]
    Click    button[value="p"]
    Get Text    .round-summary    contains    Pelaaja 1 voitti!
    Get Text    .score-player-one strong    ==    1
    Get Text    .score-player-two strong    ==    0
    Get Text    .ties    ==    Tasapelit: 0

Two-player game ends at three wins with a lead of two
    Click    button[value="a"]
    FOR    ${iteration}    IN RANGE    2
        Click    button[value="s"]
        Click    button[value="p"]
    END
    Get Text    h1    ==    Valitse siirto
    Get Text    .score-player-one strong    ==    2
    Get Text    .score-player-two strong    ==    0
    Click    button[value="k"]
    Click    button[value="p"]
    Get Text    h1    ==    Valitse siirto
    Get Text    .score-player-one strong    ==    2
    Get Text    .score-player-two strong    ==    1
    Click    button[value="s"]
    Click    button[value="p"]
    Get Text    h1    ==    Kiitos!
    Get Text    body    contains    Paina Uusi peli lopettaaksesi
    Get Text    body    not contains    Ensimmäisen pelaajan siirto:
    Get Text    body    not contains    Toisen pelaajan siirto:
    Get Text    .score-player-one strong    ==    3
    Get Text    .score-player-two strong    ==    1

Two-player game continues when win difference is less than two
    Click    button[value="a"]
    FOR    ${iteration}    IN RANGE    2
        Click    button[value="s"]
        Click    button[value="p"]
    END
    FOR    ${iteration}    IN RANGE    2
        Click    button[value="k"]
        Click    button[value="p"]
    END
    Get Text    h1    ==    Valitse siirto
    Get Text    .score-player-one strong    ==    2
    Get Text    .score-player-two strong    ==    2
    Click    button[value="s"]
    Click    button[value="p"]
    Get Text    h1    ==    Valitse siirto
    Get Text    .score-player-one strong    ==    3
    Get Text    .score-player-two strong    ==    2
    Click    button[value="s"]
    Click    button[value="p"]
    Get Text    h1    ==    Kiitos!
    Get Text    body    contains    Pelaaja 1 voitti!
    Get Text    .score-player-one strong    ==    4
    Get Text    .score-player-two strong    ==    2

Two-player tie is recorded
    Click    button[value="a"]
    Click    button[value="k"]
    Click    button[value="k"]
    Get Text    .round-summary    contains    Tasapeli!
    Get Text    .ties    ==    Tasapelit: 1
    Get Text    .score-player-one strong    ==    0
    Get Text    .score-player-two strong    ==    0

Easy AI game shows moves and updates score
    Click    button[value="b"]
    Get Text    .game-panel > h2    ==    Pelaajan siirto:
    Click    button[value="k"]
    Get Text    body    contains    Tekoäly valitsi:
    Get Text    .round-summary    contains    Pelaajan siirto: 🪨
    Get Text    .round-summary    contains    Tekoäly valitsi: 📄
    Get Text    .round-summary    contains    Tekoäly voitti!
    Get Text    .score-player-one strong    ==    0
    Get Text    .score-player-two strong    ==    1

Easy AI game player win updates score
    Click    button[value="b"]
    Click    button[value="s"]
    Get Text    .round-summary    contains    Pelaaja voitti!
    Get Text    .score-player-one strong    ==    1
    Get Text    .score-player-two strong    ==    0

Easy AI game ends at three AI wins
    Click    button[value="b"]
    FOR    ${move}    IN    k    p
        Click    button[value="${move}"]
        Get Text    body    contains    Tekoäly valitsi:
    END
    Get Text    h1    ==    Valitse siirto
    Get Text    .score-player-two strong    ==    2
    Click    button[value="s"]
    Get Text    h1    ==    Kiitos!
    Get Text    body    contains    Tekoäly voitti!
    Get Text    .score-player-one strong    ==    0
    Get Text    .score-player-two strong    ==    3
    Get Text    .ties    ==    Tasapelit: 0

Advanced AI game player win updates score
    Click    button[value="c"]
    Click    button[value="p"]
    Get Text    .round-summary    contains    Pelaaja voitti!
    Get Text    .score-player-one strong    ==    1
    Get Text    .score-player-two strong    ==    0

Advanced AI game survives repeated rounds
    Click    button[value="c"]
    Get Text    .game-panel > h2    ==    Pelaajan siirto:
    Click    button[value="k"]
    Get Text    body    contains    Tekoäly valitsi:
    Get Text    .round-summary    contains    Tasapeli!
    Get Text    .ties    ==    Tasapelit: 1
    Click    button[value="p"]
    Get Text    body    contains    Tekoäly valitsi:
    Click    button[value="s"]
    Get Text    body    contains    Tekoäly valitsi:
    Click    button[value="k"]
    Get Text    body    contains    Tekoäly valitsi:
    Get Text    body    contains    Pelitilanne
    Get Text    body    contains    Parannettu tekoäly

New game link returns to opponent selection
    Click    button[value="b"]
    Click    a.secondary-button
    Get Text    h1    ==    Valitse pelataanko

All move buttons show icons and names
    Click    button[value="b"]
    Get Attribute    button[value="k"]    aria-label    ==    Kivi
    Get Attribute    button[value="p"]    aria-label    ==    Paperi
    Get Attribute    button[value="s"]    aria-label    ==    Sakset

*** Keywords ***
Open Chromium
    New Browser    chromium    headless=True

Open Test Context
    New Context
    New Page    ${BASE_URL}/

