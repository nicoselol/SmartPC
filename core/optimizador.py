import psutil

# Procesos que NO deben cerrarse
PROCESOS_PROTEGIDOS = [
    "MemCompression",
    "System",
    "Registry",
    "Idle",
    "svchost.exe"
]

def buscar_procesos_pesados(procesos, limite=4):
    candidatos = []

    for p in procesos:
        nombre = p['name']

        # evitar procesos del sistema
        if nombre in PROCESOS_PROTEGIDOS:
            continue

        if p['memory_percent'] > limite:
            candidatos.append(p)

    return candidatos



def cerrar_proceso(pid):
    try:
        proceso = psutil.Process(pid)
        proceso.terminate()
        return True
    except Exception:
        return False
