from pydantic import BaseModel, Field, condecimal
from typing import Optional

class Employee(BaseModel):
    id: int
    nombre: str
    categoria: str
    antiguedad_anhos: int = 0

class PayrollInput(BaseModel):
    base: condecimal(gt=0) = Field(..., description="Salario base mensual")
    plus_antiguedad_trienio: condecimal(ge=0) = 0
    complementos: condecimal(ge=0) = 0
    horas_extra: condecimal(ge=0) = 0
    irpf_pct: condecimal(ge=0, le=100) = 15
    ss_trabajador_pct: condecimal(ge=0, le=100) = 6.35

class PayrollResult(BaseModel):
    bruto: condecimal(gt=0)
    deducciones: condecimal(ge=0)
    neto: condecimal(gt=0)
