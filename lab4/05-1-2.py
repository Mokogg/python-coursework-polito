country = input("Print country in french: ")
exeptions = ("Belize","Cambodge","Mexique","Mozambique","Zaïre","Zimbabwe")
vowels = ("A","E","I","O","U","Y")


if country.endswith == "e" or country in exeptions and not country.startswith == vowels:
    print("la " + country)
else:
    print("le " + country)

if country.startswith == vowels:
    print("L' " + country)

if country == "États-Unis" or country == "Pays-Bas":
    print("Les " + country)