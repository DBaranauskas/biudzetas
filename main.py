from models.biudzetas import Biudzetas

# suluriamas biudžeto objektas su sąskaitos savininku
savininkas1 = Biudzetas("Dovydas Baranauskas")

# Užtikrina, kad kodas bus vykdomas tik paleidus šį failą tiesiogiai
if __name__ == "__main__":

    # Pagrindinis programos ciklas
    while True:
        # Vartotojui pateikiamas galimų veiksmų meniu
        veiksmas = int(input("1 - išimti, 2 - įdėti, 3 - balansas, 4 - peržiūrėti įrašus, 0 - išeiti: "))
        match veiksmas:
            case 1:
                # Tikrinama, ar sąskaitoje pakanka lėšų išėmimui
                if savininkas1.balansas < 0:
                    print(f"Nepakankamas sąskaitos likutis jūsų sumai išimti. Jūsų balansas: {savininkas1.balansas}")
                else:
                    # Išlaidų pridėjimas į biudžeto žurnalą
                    savininkas1.isimti()
            case 2:
                # Pajamų pridėjimas į biudžeto žurnalą
                savininkas1.ideti()
            case 3:
                # Atvaizduojamas dabartinis balansas
                savininkas1.rodyti()
            case 4:
                # Atvaizduojama visų pajamų ir išlaidų ataskaita
                savininkas1.ataskaita()
            case 0:
                # Nutraukiamas programos vykdymas
                break
