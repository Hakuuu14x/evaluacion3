from funciones import *

continuar = "S"
total_reservas = 0
total_recaudado = 0
acumulador_horas = 0

while True:
    print("--- Reserva de Canchas ---")

    nombre = input("Ingrese su nombre: ")
    horas = int(input("Ingrese cantidad de horas (1 a 4): "))

    if validar_reserva(horas) == False:
        print("Horas inválidas. Deben ser entre 1 y 4.")
    else:

        if horas == 4:
            print("¡Reserva máxima permitida!")

        es_socio = input("¿Es socio? (S/N): ")

        total = calcular_costo(horas, es_socio)

        total_reservas += 1
        acumulador_horas += horas
        total_recaudado += total

        print("Nombre:", nombre)
        print("Horas reservadas:", horas)
        print("Socio:", es_socio.upper())
        print("Costo total: $", total)

    continuar = input("¿Desea continuar? (S/N): ")

    if continuar.upper() != "S":
        break

print("----- RESUMEN FINAL -----")
print("Total de reservas:", total_reservas)
print("Total recaudado: $", total_recaudado)

if total_reservas > 0:
    print("Promedio de horas reservadas:", round(
        acumulador_horas / total_reservas, 1))
