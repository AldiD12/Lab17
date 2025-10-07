def valido_pozitiv(x: float) -> bool:
    return x > 0

def llogarit_bmi(pesha_kg: float, gjatesia_m: float) -> float:
    
    if not valido_pozitiv(pesha_kg) or not valido_pozitiv(gjatesia_m):
        return -1
    return pesha_kg / (gjatesia_m ** 2)

def kategorizo_bmi(bmi: float) -> str:
   
    if bmi < 18.5:
        return "Nën peshë"
    elif 18.5 <= bmi <= 24.9:
        return "Normal"
    elif 25 <= bmi <= 29.9:
        return "Mbi peshë"
    else:
        return "Obez"

if __name__ == "__main__":
    try:
        pesha = float(input("Vendos peshën në kg: "))
        gjatesia = float(input("Vendos gjatësinë në metra: "))

        bmi = llogarit_bmi(pesha, gjatesia)

        if bmi == -1:
            print("Gabim")
        else:
            kategoria = kategorizo_bmi(bmi)
            print(f"{bmi:.2f}")
            print(kategoria)
    except ValueError:
        print("Gabim")
