"""Módulo de gestión de voltaje para banco de baterías (Sensor INA219)."""


def monitorear_banco_baterias(voltaje_inicial=20.0, max_ciclos=5):
    """Evalúa los umbrales de tensión del banco de baterías."""
    voltios = voltaje_inicial
    chequeo_baterias = True
    ciclos = 0

    while chequeo_baterias and ciclos < max_ciclos:
        print(f"Muestra {ciclos + 1} | Voltaje: {voltios:.1f} V")
        if voltios > 30.0:
            print("PELIGRO: Sobretensión extrema.")
            chequeo_baterias = False
        elif voltios < 21.0:
            print("Desconexión de carga por bajo voltaje.")
            voltios += 1.0
        elif 21.0 <= voltios <= 27.5:
            print("Sistema en flotación normal.")
            voltios += 0.2
        else:
            print("Disipador térmico activado.")
            voltios -= 1.5
        ciclos += 1


if __name__ == "__main__":
    monitorear_banco_baterias()
