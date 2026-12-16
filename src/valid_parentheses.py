def valid_parentheses(cadena):
    while "()" in cadena:
        cadena = cadena.replace("()", "")
        
    return cadena == ""