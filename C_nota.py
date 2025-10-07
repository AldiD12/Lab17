def ne_interval_0_10(v: float) -> bool:
    return 0 <= v <= 10

def pesho_notat(p1: float, p2: float, provim: float) -> float:
    if not (ne_interval_0_10(p1) and ne_interval_0_10(p2) and ne_interval_0_10(provim)):
        return -1
    return p1 * 0.3 + p2 * 0.3 + provim * 0.4

def etiketa(mes: float) -> str:
    if mes < 5:
        return 'Dobët'
    elif 5 <= mes < 7:
        return 'Mjaftueshëm'
    elif 7 <= mes < 9:
        return 'Mirë'
    else:
        return 'Shkëlqyeshëm'

def nota_finale(p1: float, p2: float, provim: float) -> tuple:
    mes = pesho_notat(p1, p2, provim)
    if mes == -1:
        return None, None
    
    mes_rounded = round(mes, 2)
    etiketa_val = etiketa(mes)
    return mes_rounded, etiketa_val

if __name__ == "__main__":
    try:
        p1 = float(input("p1: "))
        p2 = float(input("p2: "))
        provim = float(input("provim: "))

        mesatarja, etiketa_note = nota_finale(p1, p2, provim)

        if mesatarja is None:
            print("Gabim")
        else:
            print(f"Mes: {mesatarja:.2f} | Etiketa: {etiketa_note}")

    except ValueError:
        print("Gabim")
