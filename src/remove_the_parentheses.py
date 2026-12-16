def remove_parentheses(cadena):
    resultado = ""
    abiertos = 0
    
    for letra in cadena:
        if letra == "(":
            abiertos = abiertos + 1
        elif letra == ")":
            abiertos = abiertos - 1
        elif abiertos == 0:
            resultado = resultado + letra
            
    return resultado