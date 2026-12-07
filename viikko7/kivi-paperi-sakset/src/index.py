from kpstehdas import KPSTehdas
from konsoli_io import KonsoliIO
from tyypit import Pelityyppi, KSPLiike

def main():
    while True:
        KonsoliIO.kirjoita("Valitse pelataanko"
              f"\n ({Pelityyppi.VS_PELAAJA}) Ihmistä vastaan"
              f"\n ({Pelityyppi.HELPPO_AI}) Tekoälyä vastaan"
              f"\n ({Pelityyppi.VAIKEA_AI}) Parannettua tekoälyä vastaan"
              "\nMuilla valinnoilla lopetetaan"
              )

        vastaus = KonsoliIO.lue()

        peli = KPSTehdas.luo_kps(vastaus, KonsoliIO)

        if peli:
            KonsoliIO.kirjoita(
                "Peli loppuu kun pelaaja antaa virheellisen siirron eli jonkun muun kuin "
                f"{KSPLiike.KIVI}, {KSPLiike.PAPERI} tai {KSPLiike.SAKSET}"
            )
            peli.pelaa()
        else:
            break


if __name__ == "__main__":
    main()
