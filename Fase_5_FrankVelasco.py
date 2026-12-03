# Nombre del estudiante: Frank Velasco Rojas
# Grupo: 213022
# Programa: Ingeniería en Sistemas

#Determinar la cantidad exacta a pedir para un artículo.
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0  #Retorna si no se necesita reabastecer

#genera una lista con los artículos que necesitan reabastecimiento y la cantidad a solicitar.
def generar_lista_reabastecimiento(inventario):
    """    
    Parámetros:
        inventario (list): Matriz con Código, Nombre, Stock actual, Stock mínimo.
    
    Retorna:
        list: Lista de tuplas (nombre_articulo, cantidad_a_pedir).
    """
    lista_pedidos = []
    
    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        
        if cantidad > 0:
            lista_pedidos.append((nombre, cantidad))
    
    return lista_pedidos


#Imprime en consola la lista de artículos a reabastecer.
def mostrar_lista_reabastecimiento(lista_pedidos):
    """
    Parámetros:
        lista_pedidos (list): Lista de tuplas (nombre, cantidad).
    """
    print("ARTÍCULOS A REABASTECER")
    
    if not lista_pedidos:
        print("No se requiere reabastecimiento. Todos los stocks son suficientes.")
    else:
        for nombre, cantidad in lista_pedidos:
            print(f"- {nombre}: solicitar {cantidad} unidades")
    


# Programa principal

# Matriz de inventario: [Código, Nombre, Stock actual, Stock mínimo]
inventario = [
    ["001", "Vasos",             50, 100],
    ["002", "Platos",           200, 150],
    ["003", "Tenedores",        100, 150],
    ["004", "Cucharas",          80, 150],
    ["005", "Servilletas",      250, 200],
    ["006", "cuchillos",         60, 200],
]

# Generar y mostrar la lista de reabastecimiento
pedidos = generar_lista_reabastecimiento(inventario)
mostrar_lista_reabastecimiento(pedidos)