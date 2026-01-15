class Irasas:
    """
    Bazinė klasė finansiniam įrašui

    :param suma (float): Piniginė suma

    """

    def __init__(self, suma):
        self.suma = suma


class PajamuIrasas(Irasas):
    """
    Pajamų įrašas

    :param  siuntejas (str): Siuntėjas
    :param  papildoma_informacija (str): Papildomi duomenys apie išlaidas
    """

    def __init__(self, suma, siuntejas: str, papildoma_informacija):
        super().__init__(suma)
        self.siuntejas = siuntejas
        self.papildoma_informacija = papildoma_informacija

    def pajamu_formatas(self):
        """Gražina pajamų įrašą dict formatu"""

        return {
            "suma": self.suma,
            "siuntėjas": self.siuntejas,
            "papildoma informacija": self.papildoma_informacija
        }


class IslaiduIrasas(Irasas):
    """
    Išlaidų įrašas

    :param  atsiskaitymo_budas (str): Mokėjimo būdas
    :param  papildoma_informacija (str): Papildomi duomenys apie išlaidas
    """

    def __init__(self, suma, atsiskaitymo_budas, papildoma_informacija):
        super().__init__(suma)
        self.atsiskaitymo_budas = atsiskaitymo_budas
        self.papildoma_informacija = papildoma_informacija

    def islaidu_formatas(self):
        """Gražina išlaidų įrašą dict formatu"""

        return {
            "suma": self.suma,
            "atsiskaitimo būdas": self.atsiskaitymo_budas,
            "papildoma informacija": self.papildoma_informacija
        }
