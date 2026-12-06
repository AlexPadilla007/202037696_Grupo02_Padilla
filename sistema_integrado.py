"""Sistema integrado de supervisión industrial (UNAD - Grupo 02)."""

from modulo_baterias_ina219 import monitorear_banco_baterias
from modulo_mppt_phocos import consultar_registro_mppt

ANGULOS_EJE_ROBOT = [45.5, 90.2, 12.3, 179.9] * 4000


def procesar_coordenadas_servo(lecturas_angulos):
    """Convierte ángulos flotantes a enteros de forma directa en O(N)."""
    return list(map(int, lecturas_angulos))


def ejecutar_sistema_planta():
    """Ejecuta la integración modular de los tres subsistemas."""
    print("=== 1. SUBSISTEMA DE BATERÍAS (INA219) ===")
    monitorear_banco_baterias(voltaje_inicial=20.0, max_ciclos=3)

    print("\n=== 2. MAPA DE REGISTROS SOLARES (PHOCOS MPPT) ===")
    for direccion in ("0x10", "0x11", "0x15"):
        print(consultar_registro_mppt(direccion))

    print("\n=== 3. POSICIONAMIENTO DE SERVOMOTORES (ROBOT) ===")
    angulos = procesar_coordenadas_servo(ANGULOS_EJE_ROBOT)
    print(f"Muestras procesadas: {len(angulos)} | Ejemplo: {angulos[:4]}")


if __name__ == "__main__":
    ejecutar_sistema_planta()
