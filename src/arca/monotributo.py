"""Topes de facturación del monotributo y comparación con lo facturado."""

from datetime import date

# https://www.afip.gob.ar/monotributo/categorias.asp
# ARCA los actualiza en febrero y agosto: al hacerlo, cambiar también la vigencia.
TOPES_DESDE = date(2026, 8, 1)
TOPES_HASTA = date(2027, 1, 31)
TOPES = {
    "A": 12_009_410.45,
    "B": 17_595_182.74,
    "C": 24_670_494.31,
    "D": 30_628_651.43,
    "E": 36_028_231.33,
    "F": 45_151_659.41,
    "G": 53_995_798.87,
    "H": 81_924_660.37,
    "I": 91_699_761.90,
    "J": 105_012_519.20,
    "K": 126_610_838.75,
}


def letra_categoria(descripcion: str | None) -> str | None:
    """Letra de la descripción del padrón ("D LOCACIONES DE SERVICIOS" -> "D")."""
    letra = (descripcion or "").split(" ")[0].upper()
    return letra if letra in TOPES else None


def comparar(meses: list[dict], categoria: str, hoy: date) -> dict:
    """Facturado en los 12 meses calendario que terminan en el actual, contra el tope."""
    hasta = f"{hoy:%Y-%m}"
    n = hoy.year * 12 + hoy.month - 12  # índice (base 0) del mes de hace 11 meses
    desde = f"{n // 12:04d}-{n % 12 + 1:02d}"
    facturado = sum(m["facturado"] for m in meses if desde <= m["mes"] <= hasta)
    tope = TOPES[categoria]
    return {
        "desde": desde,
        "hasta": hasta,
        "facturado": facturado,
        "tope": tope,
        "margen": tope - facturado,
        "porcentaje": facturado / tope * 100,
    }
