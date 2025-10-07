def valido_interval(v: float, min_v: float, max_v: float) -> bool:
    
    return min_v <= v <= max_v

def cmimi_me_tatim(neto: float, tatim_perqind: float) -> float:
    
    if neto < 0 or not valido_interval(tatim_perqind, 0, 100):
        return -1
    return neto * (1 + tatim_perqind / 100)

def rumbullakos_dy_shifra(v: float) -> float:
   
    return round(v, 2)

def cmimi_total(neto: float, tatim_perqind: float, tarifa_fikse: float) -> float:
   
    cmim_tatim = cmimi_me_tatim(neto, tatim_perqind)
    if cmim_tatim == -1:
        return -1
    
    total = cmim_tatim + tarifa_fikse
    return rumbullakos_dy_shifra(total)

if __name__ == "__main__":
    try:
        neto = float(input("Vendos çmimin neto: "))
        tatim = float(input("Vendos përqindjen e tatimit: "))
        tarifa = float(input("Vendos tarifën fikse: "))

        total = cmimi_total(neto, tatim, tarifa)

        if total == -1:
            print("Gabim")
        else:
            print(f"{total:.2f}")

    except ValueError:
        print("Gabim")
