# Fase 5 - Evaluacion final POA
# Curso: Fundamentos de Programacion
# Lenguaje: Python
# Problema 3: Gestion de inventario
# Nombre del estudiante: Paula Andrea Camacho Rincón
# Grupo: 2204
# Programa: Ingeniería de Sistemas
# Código Fuente: Autoría propia



# Esta es la funcion para poder calcular la cantidad que se debe pedir
def calcular_cantidad_pedir(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Esta es la funcion para recorrer el inventario y generar el reporte
def generar_reporte(inventario):

    print("\n" + "=" * 58)
    print("          REPORTE DE REABASTECIMIENTO")
    print("=" * 58)

    print("{:<12} {:<25} {:>12}".format(
        "CODIGO", "ARTICULO", "CANTIDAD A PEDIR"
    ))

    print("-" * 58)

    total_articulos_reabastecer = 0
    total_unidades_solicitar = 0

    for articulo in inventario:

        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(
            stock_actual, stock_minimo
        )

        print("{:<12} {:<25} {:>12}".format(
            codigo, nombre, cantidad_pedir
        ))

        if cantidad_pedir > 0:

            total_articulos_reabastecer += 1
            total_unidades_solicitar += cantidad_pedir

    print("-" * 58)

    print("Articulos que necesitan reabastecimiento:",
          total_articulos_reabastecer)

    print("Total de unidades que se deben solicitar:",
          total_unidades_solicitar)

    print("=" * 58)


# Esta es la funcion principal del programa
def main():

    # Aca esta la matriz de inventario:
    # [Codigo, Nombre, Stock actual, Stock minimo]

    inventario = [
        ["A001", "Arroz", 12, 20],
        ["A002", "Aceite", 25, 15],
        ["A003", "Azucar", 8, 12],
        ["A004", "Cafe", 10, 10],
        ["A005", "Leche", 4, 18],
        ["A006", "Pasta", 30, 25]
    ]

    generar_reporte(inventario)


# Esto es para poder ejecutar el programa
if __name__ == "__main__":
    main()

    