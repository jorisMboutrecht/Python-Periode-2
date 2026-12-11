

menu = {
    1: "registreer aanmeldingen",
    2: "bekijk aanmeldingen",
    3: "voeg je favoriete muziek nummer toe aan de playlist.",
    4: "bekijk playlist",
    5: "verwerk betaling",
    6: "verwerk aanwezigheid",
    7: "bekijk status",
    8: "exit"
}

muziek = []


aangemelde_gasten = set({})

status = {}

   
            
    
def gast_aanmelden(aanmelden_gasten):
    if not aanmelden_gasten:
        print("geef een geldige naam op")
        return
    split_aanmelden_gasten = aanmelden_gasten.split(", ")
    for i in split_aanmelden_gasten:
        if i.lower() in aangemelde_gasten:
            print(f"{i} is al aangemeld")
        else:
            aangemelde_gasten.add(i.lower())    
            print(f"{i} is aangemeld voor het schoolfeest")
            status[i] = (False, False)
    

while True:
    for m in menu.keys():
        print(f"{m} - {menu[m]}")
    m_keuze = int(input("maak een keuze: "))
    match m_keuze:
            case 1:
                aanmelden_gasten = input("geef namen met een (,) er tussen om aantemelden voor het feest: ")
                gast_aanmelden(aanmelden_gasten)
            case 2:
                if aangemelde_gasten:
                    for i in aangemelde_gasten:
                        print(i)
                else:
                    print("Niemand heeft zich aangemeld")
            case 3:
                titel = str(input("geef een title op: "))
                artiest = str(input("geef de naam van de artiest op: "))
                muziek.append(tuple((titel, artiest)))
            case 4:
                if not muziek:
                    print("er zijn geen nummers toe gevoegd")
                else:
                    for m in muziek:
                        print(f"{m[0]} van {m[1]}")
            case 5:
                inp = str(input("voor welk persoon is er betaald: "))
                if not inp in aangemelde_gasten:
                    print(f"{inp.lower()} staat niet op de gasten lijst")
                else :
                    x = status[inp]
                    y = list(x)
                    y[0] = True
                    x = tuple(y)
                    status[inp] = x
                    print(f"er is betaald voor {inp}")
            case 6: 
                inp = str(input("Wie wilt u aanmelden: "))
                if not inp in aangemelde_gasten:
                    print(f"{inp.lower()} staat niet op de gasten lijst")
                else:
                    x = status[inp]
                    y = list(x)
                    y[1] = True
                    x = tuple(y)
                    status[inp] = x
                    print(f"{inp} in aangemeld")
            case 7:
                for i in status.keys():
                    sstatus = list(status[i])
                    if sstatus[0] == True:
                        a = "betaald"
                    else:
                        a = "niet betaal"
                    
                    if sstatus[1] == True:
                        b = "aanwezig"
                    else:
                        b = "niet aanwezig"
                    print(f"{i} is {a} en is {b}")
            case 8:
                break        


