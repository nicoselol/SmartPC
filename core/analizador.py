def analizar_estado(cpu, ram, disco):
    alertas = []

    # Reglas básicas (nuestro primer "cerebro")
    if cpu > 80:
        alertas.append("⚠ CPU muy alta")

    if ram > 75:
        alertas.append("⚠ RAM muy alta")

    if disco > 90:
        alertas.append("⚠ Disco casi lleno")

    if not alertas:
        alertas.append("✅ Sistema estable")

    return alertas
