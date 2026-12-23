from datetime import date

import pytest

from arca.monotributo import TOPES, comparar, letra_categoria


@pytest.mark.parametrize(
    "descripcion, letra",
    [("D LOCACIONES DE SERVICIOS", "D"), ("K", "K"), ("Z OTRA", None), ("", None), (None, None)],
)
def test_letra_categoria(descripcion, letra):
    assert letra_categoria(descripcion) == letra


def test_comparar_suma_solo_los_ultimos_12_meses():
    meses = [
        {"mes": m, "facturado": f}
        for m, f in (("2017-03", 1.0), ("2025-03", 10.0), ("2025-04", 100.0), ("2026-03", 1000.0))
    ]
    c = comparar(meses, "D", date(2026, 3, 15))
    assert (c["desde"], c["hasta"]) == ("2025-04", "2026-03")
    assert c["facturado"] == 1100.0
    assert c["margen"] == TOPES["D"] - 1100.0


def test_comparar_en_diciembre_y_enero():
    assert comparar([], "A", date(2026, 12, 10))["desde"] == "2026-01"
    assert comparar([], "A", date(2027, 1, 1))["desde"] == "2026-02"
