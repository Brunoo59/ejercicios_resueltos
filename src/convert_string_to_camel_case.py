def to_camel_case(text):
    
    if text == "":
        return ""
    
    texto_signos_modificados = text.replace("-","_")
    palabras = texto_signos_modificados.split("_")
    
    
    resultado = palabras[0]
    
    for palabra in palabras[1:]:
        resultado += palabra.capitalize()
        
    return resultado