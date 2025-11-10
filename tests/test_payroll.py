from models import PayrollInput
from payroll import calcular_nomina

def test_nomina_basica():
    p = PayrollInput(base=1200, complementos=100, horas_extra=0, plus_antiguedad_trienio=50, irpf_pct=10, ss_trabajador_pct=6)
    res = calcular_nomina(p)
    assert float(res.bruto) == 1350.00
    # Deducciones = 10% IRPF + 6% SS = 16% de 1350 = 216
    assert float(res.deducciones) == 216.00
    assert float(res.neto) == 1134.00
