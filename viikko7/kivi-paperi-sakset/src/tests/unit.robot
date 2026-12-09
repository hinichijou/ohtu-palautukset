*** Settings ***
Library    unit_library.py
Test Setup    Reset Unit State

*** Test Cases ***
Tuomari kirjaa tasapelin
    Pelaa Kierros    k    k
    Tila On    0    0    1    False

Tuomari kirjaa ensimmäisen pelaajan voiton
    Pelaa Kierros    k    s
    Tila On    1    0    0    False

Tuomari kirjaa toisen pelaajan voiton
    Pelaa Kierros    s    k
    Tila On    0    1    0    False

Kaikki voittavat siirtoyhdistelmät tunnistetaan
    Voittavat Siirrot Ovat    k-s    s-p    p-k

Peli ei pääty ennen kolmea voittoa
    Toista Kierrosta    k    s    first,first
    Peli Ei Ole Paattynyt

Peli ei pääty jos kolmen voiton jälkeen johto on vain yksi
    Toista Kierrosta    k    s    first,first,first
    Toista Kierrosta    k    s    second,second
    Peli Ei Ole Paattynyt

Peli päättyy kolmeen voittoon ja kahden voiton johtoon
    Toista Kierrosta    k    s    first,first,first
    Toista Kierrosta    k    s    second
    Peli On Paattynyt

Virheellinen ensimmäinen siirto ei pisteytä eikä pyydä toista
    Pelaa Kierros    x
    Tila On    0    0    0    False
    Lukukertoja On    1

Virheellinen toinen siirto ei pisteytä
    Pelaa Kierros    k    x
    Tila On    0    0    0    False
    Lukukertoja On    2

Helppo tekoäly kiertää siirrot toistuvasti
    Helpon Tekoalyn Siirrot Ovat    p    s    k    p

Parannettu tekoäly valitsee paperin kun vastustajan viimeisin siirto on kivi
    Parannetun Tekoalyn Vastasiirto On    s    p    k    k    p

Parannettu tekoäly valitsee sakset kun vastustajan viimeisin siirto on paperi
    Parannetun Tekoalyn Vastasiirto On    k    s    p    p    s
