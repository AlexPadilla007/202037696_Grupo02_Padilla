"""Módulo de consulta segura de registros para controlador Phocos MPPT."""

MPPT_PHOCOS = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}


def consultar_registro_mppt(direccion):
    """Consulta de forma segura un registro hexadecimal usando .get()."""
    registro = MPPT_PHOCOS.get(direccion)
    if registro is None:
        return f"[ALERTA] Dirección '{direccion}' no mapeada en memoria."

    origen = registro.get("hardware_source", "DESCONOCIDO")
    limite = registro.get("max_safe_value", 0.0)
    activo = registro.get("system_flag", False)
    unidad = "V DC" if direccion == "0x10" else "A DC"
    estado = "ACTIVO" if activo else "INACTIVO (LVD)"
    return f"[OK] {direccion} | {origen} | Máx: {limite} {unidad} | {estado}"


if __name__ == "__main__":
    for reg in ("0x10", "0x15", "0x99"):
        print(consultar_registro_mppt(reg))
