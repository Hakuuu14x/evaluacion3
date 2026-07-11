# RESERVA DE CANCHAS
from funciones import *

continuar = "S"

while True:
    print("--- Reserva de Canchas ---")

    nombre = input("Ingrese su nombre: ")
    horas = int(input("Ingrese cantidad de horas (1 a 4): "))

    if validar_reserva(horas) == False:
        print("Horas inválidas. Deben ser entre 1 y 4.")
    else:
        es_socio = input("¿Es socio? (S/N): ")

        total = calcular_costo(horas, es_socio)

        print("Nombre:", nombre)
        print("Horas reservadas:", horas)
        print("Socio:", es_socio.upper())
        print("Costo total: $", total)

    continuar = input("¿Desea continuar? (S/N): ")

    if continuar.upper() != "S":
        break
# hola mundo