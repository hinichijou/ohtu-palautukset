*** Settings ***
Library    Browser

Suite Setup       Open Chromium
Suite Teardown    Close Browser

*** Variables ***
${BASE_URL}       http://127.0.0.1:5000

*** Test Cases ***
Opponent choices are shown on the index page
    New Page    ${BASE_URL}/
    Get Text    h1    ==    Valitse pelataanko
    Get Text    body    contains    Ihmistä vastaan
    Get Text    body    contains    Tekoälyä vastaan
    Get Text    body    contains    Parannettua tekoälyä vastaan
    Get Text    body    contains    1
    Get Text    body    contains    2
    Get Text    body    contains    🤖

Helppo tekoäly peli näyttää siirron ja tuloksen
    New Page    ${BASE_URL}/
    Click    button[value="b"]
    Get Text    .game-panel > h2    ==    Pelaajan siirto:
    Click    button[value="k"]
    Get Text    body    contains    Tekoäly valitsi:
    Get Text    .round-summary    contains    🪨
    Get Text    body    contains    Pelitilanne
    Get Text    body    contains    Pelaaja 1
    Get Text    body    contains    Tavallinen tekoäly

Parannettu tekoäly peli näyttää siirron ja tuloksen
    New Page    ${BASE_URL}/
    Click    button[value="c"]
    Get Text    .game-panel > h2    ==    Pelaajan siirto:
    Click    button[value="k"]
    Get Text    body    contains    Tekoäly valitsi:
    Get Text    .round-summary    contains    🪨
    Click    button[value="p"]
    Get Text    body    contains    Tekoäly valitsi:
    Click    button[value="s"]
    Get Text    body    contains    Tekoäly valitsi:
    Click    button[value="k"]
    Get Text    body    contains    Tekoäly valitsi:
    Get Text    body    contains    Pelitilanne
    Get Text    body    contains    Parannettu tekoäly

*** Keywords ***
Open Chromium
    New Browser    chromium    headless=True
    New Context

