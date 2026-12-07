from inputoutput import InputOutput

class KonsoliIO(InputOutput):
    @staticmethod
    def kirjoita(viesti: str = ""):
        print(viesti)

    @staticmethod
    def lue(viesti: str = ""):
        return input(viesti)
