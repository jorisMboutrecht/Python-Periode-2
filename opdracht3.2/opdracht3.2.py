restaurandNaam = "resta Joris van der Mispel"

print(f"Welkom bij restaurand, {restaurandNaam}.")

Hmenu = {
    1: "Toon het menu",
    2: "Doe een bestelling",
    3: "Rond de besteling af"
}

menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}

def start():
    for m in Hmenu.keys():
        
        print(f"{m} - {Hmenu[m]}")
    k = int(input("maak een keuze: "))
    print("----------------------------")
    
    match k:
        case 1:
            for m in menu.keys():
                print(f"{m} voor {menu[m]}")
            start()
        case 2:
            k = input("Wat wilt u bestellen?: ")
            if k in menu:
                print(f"U heeft {k} besteld voor €{menu[k]}")
                start()
            else:
                print(f"{k} staat niet op het menu")
                start()
        case 3:
            print("Nog een fijne dag toe gewenst")

start()