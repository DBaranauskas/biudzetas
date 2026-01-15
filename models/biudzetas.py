import pickle
from models.irasas import PajamuIrasas, IslaiduIrasas


class Biudzetas:
    """
    Klasė skirta vartotojo biudžeto valdymui.
    Saugo pajamas, išlaidas, apskaičiuoja balansą ir dirba su failu.
    """

    def __init__(self, savininkas):
        """
        Inicializuoja biudžeto objektą.

        :param  savininkas (str): Banko sąskaitos savininko vardas.
        """

        self.savininkas = savininkas

        # Įkeliami ankstesni duomenys iš failo
        self.transakcijos = self.nuskaityti_is_failo()

        # Apskaičiuojamas balansas
        self.balansas = self.balanso_skaiciavimas()

    def nuskaityti_is_failo(self):
        """
        Nuskaito transakcijas iš failo 'zurnalas.pkl'.
        Jei failas neegzistuoja arba įvyksta klaida - gražina tuščią struktūrą dict formatu.

        :return:
            dict: Pajamų ir išlaidų sąrašas.
        """

        try:
            with open("zurnalas.pkl", 'rb') as file:
                transakcijos = pickle.load(file)
        except (FileNotFoundError, EOFError):
            transakcijos = {
                "pajamos": [],
                "išlaidos": []
            }
        return transakcijos

    def balanso_skaiciavimas(self):
        """
        Apskaičiuoja bendrą balansą.

        :return:
            float: Apskaičiuotas balansas.
        """

        bendros_pajamos = 0
        bendros_islaidos = 0

        for pajamos in self.transakcijos["pajamos"]:
            if isinstance(pajamos.get("suma"), (int, float)):
                bendros_pajamos += pajamos["suma"]

        for islaidos in self.transakcijos["išlaidos"]:
            if isinstance(islaidos.get("suma"), (int, float)):
                bendros_islaidos += islaidos["suma"]
        balansas = bendros_pajamos - bendros_islaidos

        return balansas

    def irasyti_i_faila(self):
        """
        Išsaugo transakcijas į failą 'zurnalas.pkl'
        """

        with open("zurnalas.pkl", 'wb') as file:
            pickle.dump(self.transakcijos, file)

    def ideti(self):
        """
        Leidžia vartotojui įvesti pajamų duomenis ir išsaugo juos faile.
        """
        suma = float(input("Inešama suma: "))
        siuntejas = input("Siuntėjas: ")
        info = input("Papildoma informacija: ")

        # Sukuriamas pajamų įraša
        iraso_formatas = PajamuIrasas(suma, siuntejas, info).pajamu_formatas()

        # Įrašas pridedamas prie pajamų sąrašo
        self.transakcijos["pajamos"].append(iraso_formatas)

        # Duomenys išsaugomi faile
        self.irasyti_i_faila()

        # Per naujo apskaičiuojamas balansas
        self.balansas = self.balanso_skaiciavimas()

    def isimti(self):
        """
        Leidžia vartotojui įvesti išlaidų duomenis ir išsaugo juos faile.
        """
        suma = float(input("Išimama suma: "))
        atsiskaitymo_budas = input("Atsiskaitymo būdas: ")
        info = input("Papildoma informacija: ")

        # Sukuriamas išlaidų įrašas
        iraso_formatas = IslaiduIrasas(suma, atsiskaitymo_budas, info).islaidu_formatas()

        # Įrašas pridedamas prie išlaidų sąrašo
        self.transakcijos["išlaidos"].append(iraso_formatas)

        # Duomenys išsaugomi faile
        self.irasyti_i_faila()

        # Per naujo apskaičiuojamas balansas
        self.balansas = self.balanso_skaiciavimas()

    def rodyti(self):
        """
        Atspausdina sąskaitos savininką ir dabartinį balansą
        """
        print(f"Banko sąskaitos savininkas: {self.savininkas} \nBalansas: {self.balansas}")

    def ataskaita(self):
        """
        Atspausdina visus pajamų ir išlaidų įrašus
        """
        print("\n--- Pajamos ---")
        for info in self.transakcijos["pajamos"]:
            print(info)
        print("\n--- Išlaidos ---")
        for info in self.transakcijos["išlaidos"]:
            print(info)
        print()
