"""
==============================================================================
FASE 5 - EVALUACIÓN FINAL POA
CURSO: FUNDAMENTOS DE PROGRAMACIÓN (CÓDIGO: 213022)
PROBLEMA SELECCIONADO: PROBLEMA N.° 3 - REABASTECIMIENTO DE INVENTARIO
Linden Aguanche Rangel
==============================================================================
"""


def calcular_reabastecimiento(matriz_inventario):
    """
    Analiza fila por fila el inventario para determinar la cantidad exacta
    de artículos a reabastecer.
    Formato de fila: [Código, Nombre, Stock actual, Stock mínimo]
    """
    reporte_reabastecimiento = []

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        if stock_actual < stock_minimo:
            cantidad_a_pedir = stock_minimo - stock_actual
        else:
            cantidad_a_pedir = 0

        reporte_reabastecimiento.append(
            [codigo, nombre, stock_actual, stock_minimo, cantidad_a_pedir]
        )

    return reporte_reabastecimiento


def mostrar_informe(reporte):
    """
    Imprime en pantalla el informe con los nombres de los artículos
    y las cantidades a solicitar.
    """
    print("=" * 70)
    print("      INFORME DE REABASTECIMIENTO DE INVENTARIO DE PRODUCTOS")
    print("=" * 70)
    print(f"{'CÓDIGO':<10} | {'ARTÍCULO':<22} | {'ST. ACTUAL':<10} | {'ST. MÍN':<9} | {'A PEDIR':<8}")
    print("-" * 70)

    for fila in reporte:
        codigo, nombre, stock_actual, stock_minimo, pedir = fila
        print(f"{codigo:<10} | {nombre:<22} | {stock_actual:<10} | {stock_minimo:<9} | {pedir:<8}")

    print("=" * 70)


def main():
    # Matriz con 6 artículos (cumple el requisito de al menos 5)
    # [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    matriz_inventario = [
        ["ART-001", "Cuaderno Profesional", 15, 30],
        ["ART-002", "Bolígrafo tinta azul", 60, 40],
        ["ART-003", "Resma de papel carta", 8, 25],
        ["ART-004", "Marcador borrable", 12, 15],
        ["ART-005", "Carpeta legajadora", 45, 20],
        ["ART-006", "Cinta transparente", 4, 12],
    ]

    resultado = calcular_reabastecimiento(matriz_inventario)
    mostrar_informe(resultado)


if __name__ == "__main__":
    main()