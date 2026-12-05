# Matriz de inventario
inventario = [
    [101, "Cuaderno", 8, 10],
    [102, "Lapicero", 15, 10],
    [103, "Borrador", 3, 5],
    [104, "Regla", 6, 6],
    [105, "Colores", 4, 8]

    ]

    # Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

        # Recorrer la matriz y mostrar los resultados
for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print(f"Artículo: {nombre}")
    print(f"Cantidad a solicitar: {cantidad_pedir}")
    print("-" * 35)

