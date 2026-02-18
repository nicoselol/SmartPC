def diagnosticar_procesos(procesos):
    recomendaciones = []
    nombres = {}

    # Contar procesos por nombre
    for p in procesos:
        nombre = p['name']
        memoria = p['memory_percent']

        # contar ocurrencias
        nombres[nombre] = nombres.get(nombre, 0) + 1

        # detectar consumo alto individual
        if memoria > 5:
            recomendaciones.append(
                f"⚠ {nombre} usa mucha RAM ({memoria:.2f}%)"
            )

    # Diagnóstico global (más inteligente)
    for nombre, cantidad in nombres.items():

        if "code" in nombre.lower() and cantidad >= 3:
            recomendaciones.append(
                "💡 VS Code tiene múltiples procesos abiertos"
            )

        if "chrome" in nombre.lower() and cantidad >= 3:
            recomendaciones.append(
                "💡 Chrome tiene muchas pestañas o extensiones activas"
            )

    # eliminar duplicados automáticamente
    recomendaciones = list(set(recomendaciones))

    return recomendaciones
