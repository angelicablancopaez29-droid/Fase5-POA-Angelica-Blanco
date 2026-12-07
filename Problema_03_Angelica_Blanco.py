# Fase 5 - Evaluación Final POA
# Problema 3
# Angelica Blanco Paez

def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

inventario = [
    [101, "Teclado", 5, 10],
    [102, "Mouse", 15, 10],
    [103, "Monitor", 3, 8],
    [104, "Impresora", 7, 7],
    [105, "Auriculares", 2, 6]
]

print("REPORTE DE REABASTECIMIENTO")

for articulo in inventario:
    cantidad = calcular_pedido(articulo[2], articulo[3])

    print("\nArticulo:", articulo[1])
    print("Cantidad a pedir:", cantidad)
    