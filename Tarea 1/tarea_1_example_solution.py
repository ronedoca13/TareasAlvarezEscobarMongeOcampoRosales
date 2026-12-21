"""Tarea 1 - MT-7003 Microprocesadores y microcontroladores.

Funciones operation_selector y calculo_promedio. Ambas retornan una tupla
(codigo, resultado), donde el código 0 indica éxito y un código negativo
indica un error (en ese caso el resultado es None).
"""


def operation_selector(num1, num2, op):
    """Aplica una operación entre dos enteros según el carácter op.

    Parámetros:
        num1 (int): primer operando (no se acepta bool).
        num2 (int): segundo operando (no se acepta bool).
        op (str): "+" suma, "-" resta, "*" multiplicación, "&" AND.
            El AND se aplica bit a bit.

    Retorna una tupla (codigo, resultado):
        (0, valor)   -> éxito
        (-50, None)  -> num1 o num2 no son enteros
        (-60, None)  -> op no es string
        (-70, None)  -> op es string pero no es +, -, * ni &
    """
    resultado = None

    # Validación 1: num1 y num2 deben ser int.
    # bool es subclase de int en Python (True == 1), por eso se excluye.
    for num in (num1, num2):
        if not isinstance(num, int) or isinstance(num, bool):
            return -50, resultado

    # Validación 2: op debe ser un string.
    if not isinstance(op, str):
        return -60, resultado

    # Validación 3: op debe ser una de las 4 operaciones permitidas.
    if op not in ["+", "-", "*", "&"]:
        return -70, resultado

    # Se aplica la operación indicada por op.
    if op == "+":
        resultado = num1 + num2
    elif op == "-":
        resultado = num1 - num2
    elif op == "*":
        resultado = num1 * num2
    else:  # op == "&"
        resultado = num1 & num2

    # Código 0 = éxito.
    return 0, resultado


def calculo_promedio(lista_valores):
    """Calcula el promedio de una lista de 1 a 10 enteros o decimales.

    Parámetros:
        lista_valores (list): valores int o float (no se acepta bool).

    Retorna una tupla (codigo, resultado):
        (0, promedio) -> éxito
        (-80, None)   -> no es una lista, está vacía o tiene un no número
        (-90, None)   -> la lista tiene más de 10 elementos
    """
    # Una lista vacía daría lugar a una división entre cero.
    if not isinstance(lista_valores, list) or not lista_valores:
        return -80, None

    # Verifica que la lista no supere los 10 elementos.
    if len(lista_valores) > 10:
        return -90, None

    # Verifica que todos los elementos sean números.
    for valor in lista_valores:
        # Python considera True y False como enteros. Aquí se excluyen.
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            return -80, None

    # Calcula el promedio de los valores.
    promedio = sum(lista_valores) / len(lista_valores)
    return 0, promedio
