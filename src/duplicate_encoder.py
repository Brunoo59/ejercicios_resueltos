def duplicate_encode(palabra):
    
    palabra = palabra.lower()
    numero_letras = {}
    resultado = ""
    
    for letra in palabra:
        if letra in numero_letras:
            numero_letras[letra] += 1
        else:
            numero_letras[letra] = 1
            
    for letra in palabra:
        if numero_letras[letra] == 1:
            resultado += "("
        else:
            resultado += ")"
            
    return resultado