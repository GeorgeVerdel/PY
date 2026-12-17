def toon_menu():
    print()
    print("Schoolfeest")
    print("1. Registreer aanmeldingen")
    print("2. Bekijk aanmeldingen")
    print("3. Voeg nummer toe aan playlist")
    print("4. Bekijk playlist")
    print("5. Verwerk betaling")
    print("6. Verwerk aanwezigheid")
    print("7. Bekijk status")
    print("8. Einde programma")


def registreer_aanmeldingen(aanmeldingen, status):
    namen = input("Voer namen in, gescheiden door komma's: ").split(",")

    for naam in namen:
        naam = naam.strip()
        if naam != "":
            if naam in aanmeldingen:
                print(f"{naam} is al aangemeld.")
            else:
                aanmeldingen.add(naam)
                status[naam] = (False, False)
                print(f"{naam} is aangemeld.")


def bekijk_aanmeldingen(aanmeldingen):
    print("Aanmeldingen:")
    if len(aanmeldingen) == 0:
        print("Er zijn nog geen aanmeldingen.")
    else:
        for naam in aanmeldingen:
            print(naam)


def voeg_nummer_toe(playlist):
    titel = input("Wat is de titel van het nummer? ")
    artiest = input("Wie is de artiest? ")
    playlist.append((artiest, titel))
    print(f"{titel} van {artiest} is toegevoegd.")


def bekijk_playlist(playlist):
    print("Playlist:")
    if len(playlist) == 0:
        print("De playlist is leeg.")
    else:
        for artiest, titel in playlist:
            print(f"{titel} - {artiest}")


def verwerk_betaling(aanmeldingen, status):
    naam = input("Voor wie is er betaald? ").strip()
    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]
        status[naam] = (True, aanwezig)
        print(f"De betaling van {naam} is verwerkt.")
    else:
        print(f"{naam} is niet aangemeld.")


def verwerk_aanwezigheid(aanmeldingen, status):
    naam = input("Wie is aangekomen op het feest? ").strip()
    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]
        status[naam] = (betaald, True)
        print(f"De aanwezigheid van {naam} is verwerkt.")
    else:
        print(f"{naam} is niet aangemeld.")


def bekijk_status(aanmeldingen, status):
    naam = input("Van wie wil je de status zien? ").strip()
    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]
        print(f"{naam} is aangemeld.")
        print(f"Betaald: {betaald}")
        print(f"Aanwezig: {aanwezig}")
    else:
        print(f"{naam} is niet aangemeld.")


def sluit_programma():
    print("Het programma wordt afgesloten.")


aanmeldingen = set()
playlist = []
status = {}

while True:
    toon_menu()
    keuze = input("Maak een keuze: ")

    if keuze == "1":
        registreer_aanmeldingen(aanmeldingen, status)
    elif keuze == "2":
        bekijk_aanmeldingen(aanmeldingen)
    elif keuze == "3":
        voeg_nummer_toe(playlist)
    elif keuze == "4":
        bekijk_playlist(playlist)
    elif keuze == "5":
        verwerk_betaling(aanmeldingen, status)
    elif keuze == "6":
        verwerk_aanwezigheid(aanmeldingen, status)
    elif keuze == "7":
        bekijk_status(aanmeldingen, status)
    elif keuze == "8":
        sluit_programma()
        break
    else:
        print("Ongeldige keuze.")
