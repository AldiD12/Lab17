def trim(s: str) -> str:
    return s.strip()

def normalizo_hapesirat(s: str) -> str:
    
    if not s:
        return ""
    
    result = ""
    last_was_space = False
    for char in s:
        if char == ' ':
            if not last_was_space:
                result += ' '
            last_was_space = True
        else:
            result += char
            last_was_space = False
    return result

def format_card_title(s: str) -> str:
    
    s = trim(s)
    s = normalizo_hapesirat(s)
    if not s:
        return ""
    return s[0].upper() + s[1:]

if __name__ == "__main__":
    teksti = input("Teksti: ")
    titulli = format_card_title(teksti)
    print(f"Titulli: {titulli}")
