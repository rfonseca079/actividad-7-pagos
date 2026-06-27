
def calc(a, b, c):
    x = a * b
    if c == 1:
        y = x - (x * 0.05)
    elif c == 2:
        y = x - (x * 0.10)
    elif c == 3:
        y = x - (x * 0.15)
    else:
        y = x
    return y


def calcular_pago_empleado(nombre, horas, tarifa, tipo):
    if nombre == "":
        print("Nombre vacío")

    total = horas * tarifa

    if tipo == 1:
        total = total - (total * 0.05)
    elif tipo == 2:
        total = total - (total * 0.10)
    elif tipo == 3:
        total = total - (total * 0.15)

    if horas > 40:
        extra = horas - 40
        total = total + (extra * tarifa * 0.5)

    return total


def imprimir_reporte(n, h, t, tipo):
    pago = calcular_pago_empleado(n, h, t, tipo)
    print("Empleado:", n)
    print("Horas:", h)
    print("Tarifa:", t)
    print("Tipo:", tipo)
    print("Pago:", pago)


def calcular_planilla():
    empleados = [
        ["Ana", 45, 5000, 1],
        ["Luis", 38, 4500, 2],
        ["", 50, 6000, 3],
        ["Maria", -10, 5000, 1],
    ]

    total = 0

    for e in empleados:
        pago = calcular_pago_empleado(e[0], e[1], e[2], e[3])
        total = total + pago
        imprimir_reporte(e[0], e[1], e[2], e[3])

    print("Total de planilla:", total)


calcular_planilla()