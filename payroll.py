from decimal import Decimal
from models import PayrollInput, PayrollResult

def calcular_nomina(p: PayrollInput) -> PayrollResult:
    """Calcula una nómina simple a partir de los datos del modelo PayrollInput"""
    bruto = Decimal(p.base) + Decimal(p.complementos) + Decimal(p.horas_extra)
    bruto += Decimal(p.plus_antiguedad_trienio)

    irpf = bruto * (Decimal(p.irpf_pct) / Decimal(100))
    ss = bruto * (Decimal(p.ss_trabajador_pct) / Decimal(100))
    deducciones = irpf + ss
    neto = bruto - deducciones

    return PayrollResult(
        bruto=bruto.quantize(Decimal("0.01")),
        deducciones=deducciones.quantize(Decimal("0.01")),
        neto=neto.quantize(Decimal("0.01"))
    )
