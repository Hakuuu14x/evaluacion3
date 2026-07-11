def validar_reserva(horas):
    if horas >= 1 and horas <= 4:
        return True
    else:
        return False


def calcular_costo(horas, es_socio):
    costo = horas * 12000

    if es_socio.upper() == "S":
        return round(costo * 0.85)
    else:
        return costo
