import pytest
from pagos_mejorado import calcular_pago_empleado


def test_calcular_pago_empleado_normal():
    resultado = calcular_pago_empleado("Ana", 40, 5000, 1)
    assert resultado == 190000


def test_calcular_pago_con_horas_extra():
    resultado = calcular_pago_empleado("Ana", 45, 5000, 1)
    assert resultado == 202500


def test_nombre_vacio():
    with pytest.raises(ValueError):
        calcular_pago_empleado("", 40, 5000, 1)


def test_horas_invalidas():
    with pytest.raises(ValueError):
        calcular_pago_empleado("Luis", -10, 5000, 1)


def test_tarifa_invalida():
    with pytest.raises(ValueError):
        calcular_pago_empleado("Maria", 40, 0, 1)
