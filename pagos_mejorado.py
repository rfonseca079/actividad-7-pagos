TIPO_NORMAL = 1
TIPO_INTERMEDIO = 2
TIPO_PREMIUM = 3

DESCUENTOS = {
    TIPO_NORMAL: 0.05,
    TIPO_INTERMEDIO: 0.10,
    TIPO_PREMIUM: 0.15
}


def validar_empleado(nombre, horas, tarifa):
    if nombre.strip() == "":
        raise ValueError("El nombre del empleado no puede estar vacío")

    if horas <= 0:
        raise ValueError("Las horas deben ser mayores que cero")

    if tarifa <= 0:
        raise ValueError("La tarifa debe ser mayor que cero")


def calcular_descuento(total, tipo_empleado):
    porcentaje = DESCUENTOS.get(tipo_empleado, 0)
    return total * porcentaje


def calcular_pago_base(horas, tarifa):
    return horas * tarifa


def calcular_pago_extra(horas, tarifa):
    if horas <= 40:
        return 0

    horas_extra = horas - 40
    return horas_extra * tarifa * 0.5


def calcular_pago_empleado(nombre, horas, tarifa, tipo_empleado):
    validar_empleado(nombre, horas, tarifa)

    pago_base = calcular_pago_base(horas, tarifa)
    pago_extra = calcular_pago_extra(horas, tarifa)
    descuento = calcular_descuento(pago_base, tipo_empleado)

    return pago_base + pago_extra - descuento


def generar_reporte_empleado(nombre, horas, tarifa, tipo_empleado):
    pago = calcular_pago_empleado(nombre, horas, tarifa, tipo_empleado)

    return f"""
Empleado: {nombre}
Horas: {horas}
Tarifa: {tarifa}
Tipo: {tipo_empleado}
Pago: {pago}
"""


def calcular_total_planilla(empleados):
    total = 0

    for empleado in empleados:
        nombre, horas, tarifa, tipo_empleado = empleado
        total += calcular_pago_empleado(nombre, horas, tarifa, tipo_empleado)

    return total