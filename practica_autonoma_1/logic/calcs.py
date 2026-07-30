def calcular( a, b, mode):
    resultado = 0

    if mode == 1:
        resultado = a + b
        mode = "suma"
    elif mode == 2:
        resultado = a - b
        mode = "resta"
    elif mode == 3:
        resultado = a * b
        mode = "multiplicacion"
    elif mode == 4:
        resultado = a / b
        mode = "divicion"

    print(f"el resultado de la {mode} es = {resultado}")