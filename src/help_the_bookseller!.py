def stock_list(inventario, categorias):
    if len(inventario) == 0 or len(categorias) == 0:
        return ""
    
    resultado = []
    
    for letra in categorias:
        suma = 0
        
        for libro in inventario:
            if libro[0] == letra:
                partes = libro.split()
                suma = suma + int(partes[1])
                
        resultado.append(f"({letra} : {suma})")
        
    return " - ".join(resultado)