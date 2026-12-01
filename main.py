from control_autoclave import control_autoclave
from registros_bme680 import consultar_registros_bme680


def main():
    while True:
        print("\n===== SISTEMA DE MONITOREO INDUSTRIAL =====")
        print("1. Control de temperatura del autoclave")
        print("2. Consulta de registros BME680")
        print("3. Salir del programa")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            control_autoclave()
        elif opcion == "2":
            consultar_registros_bme680()
        elif opcion == "3":
            print("Fin del programa")
            break
        else:
            print("Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    main()