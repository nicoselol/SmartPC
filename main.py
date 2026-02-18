import time
import os
from core.optimizador import buscar_procesos_pesados, cerrar_proceso
from core.monitor import (
    obtener_cpu,
    obtener_ram,
    obtener_disco,
    obtener_procesos
)
from core.analizador import analizar_estado
from core.diagnostico import diagnosticar_procesos

# =========================
# Utilidades de Interfaz
# =========================
def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def imprimir_separador():
    print("\n" + "=" * 35)

# =========================
# Lógica de Visualización
# =========================
def mostrar_estado():
    # 1. Obtención de datos
    cpu, ram, disco = obtener_cpu(), obtener_ram(), obtener_disco()
    procesos = obtener_procesos()
    
    # 2. Análisis y Diagnóstico
    alertas = analizar_estado(cpu, ram, disco)
    procesos_ordenados = sorted(procesos, key=lambda p: p['memory_percent'], reverse=True)
    diagnostico = diagnosticar_procesos(procesos_ordenados[:5])

    # 3. Renderizado de Pantalla
    imprimir_separador()
    print(f"{'SMART PC MONITOR':^35}")
    imprimir_separador()

    print(f"📊 CPU: {cpu:>6}% | RAM: {ram:>6}% | Disco: {disco:>6}%")

    print("\n[ Estado del sistema ]")
    if alertas:
        for alerta in alertas:
            print(f"⚠️  {alerta}")
    else:
        print("✅ Todo funciona correctamente.")

    print("\n[ Top 5 Procesos ]")
    for p in procesos_ordenados[:5]:
        nombre = p['name'][:20]
        print(f"• {nombre:<20} | {p['memory_percent']:>6.2f}% RAM")

    print("\n[ Diagnóstico Inteligente ]")
    if diagnostico:
        for d in diagnostico:
            print(f"🔍 {d}")
    else:
        print("✅ No se detectaron anomalías.")
    
    return procesos # Lo retornamos para usarlo en optimizar si es necesario

# =========================
# Lógica de Optimización
# =========================
def ejecutar_optimizacion():
    procesos = obtener_procesos()
    candidatos = buscar_procesos_pesados(procesos)

    if not candidatos:
        print("\n✅ No hay procesos pesados para optimizar.")
        time.sleep(2)
        return

    print("\n--- Candidatos a cerrar ---")
    for i, p in enumerate(candidatos):
        print(f"{i+1}. {p['name']} ({p['memory_percent']:.2f}% RAM)")

    opcion = input("\n¿Confirmar cierre masivo? (s/n): ").lower()

    if opcion == "s":
        for p in candidatos:
            exito = cerrar_proceso(p['pid'])
            status = "✔" if exito else "✖"
            print(f"{status} {p['name']}")
        input("\nProceso terminado. Presiona ENTER...")

# =========================
# Bucle Principal
# =========================
if __name__ == "__main__":
    while True:
        limpiar_pantalla()
        mostrar_estado()

        print("\n" + "-" * 35)
        print("[O] Optimizar  |  [Q] Salir  |  ENTER Actualizar")
        opcion = input("\nSelecciona una opción > ").lower()

        if opcion == "o":
            ejecutar_optimizacion()
        elif opcion == "q":
            print("Saliendo del monitor...")
            break
        # Si presiona ENTER, el bucle simplemente continúa y refresca