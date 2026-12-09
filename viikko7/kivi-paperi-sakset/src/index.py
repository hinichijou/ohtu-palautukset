from kpstehdas import KPSTehdas
from konsoli_io import KonsoliIO
from tyypit import Pelityyppi, KSPLiike

def main():
    konsoli_io = KonsoliIO()

    while True:
        konsoli_io.kirjoita("Valitse pelataanko"
              f"\n ({Pelityyppi.VS_PELAAJA}) Ihmistä vastaan"
              f"\n ({Pelityyppi.HELPPO_AI}) Tekoälyä vastaan"
              f"\n ({Pelityyppi.VAIKEA_AI}) Parannettua tekoälyä vastaan"
              "\nMuilla valinnoilla lopetetaan"
              )

        vastaus = konsoli_io.lue()

        peli = KPSTehdas.luo_kps(vastaus, konsoli_io)

        if peli:
            konsoli_io.kirjoita(
                "Peli loppuu kun pelaaja antaa virheellisen siirron eli jonkun muun kuin "
                f"{KSPLiike.KIVI}, {KSPLiike.PAPERI} tai {KSPLiike.SAKSET}"
            )
            peli.pelaa()
        else:
            break


if __name__ == "__main__":
    main()
