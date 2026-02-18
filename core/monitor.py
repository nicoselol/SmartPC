import psutil


def obtener_cpu():
    return psutil.cpu_percent(interval=1)


def obtener_ram():
    memoria = psutil.virtual_memory()
    return memoria.percent


def obtener_disco():
    disco = psutil.disk_usage('/')
    return disco.percent


def obtener_procesos():
    procesos = []

    for proceso in psutil.process_iter(['pid', 'name', 'memory_percent']):
        try:
            procesos.append(proceso.info)
        except:
            pass

    return procesos
