from inputoutput import InputOutput

class KonsoliIO(InputOutput):
    def kirjoita(self, viesti: str = ""):
        print(viesti)

    def lue(self, viesti: str = ""):
        return input(viesti)
