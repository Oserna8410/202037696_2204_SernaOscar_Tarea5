def consultar_registros_bme680():
    #ESCENARIO 1: Correcion
    control_ciclos = 0
    mapa_bme680 = {
            "0x60": {"status": True, "calib_val": 12, "limit": 100},
            "0x61": {"status": False, "calib_val": 14}, 
            "0x62": {"status": True, "calib_val": 55, "limit": 200}, 
            "0x63": {"status": False, "calib_val": 88, "limit": 90}
        }

    ciclo = input("Desea consultar el valor de un registro? presione ¨s¨ para si ")
    if ciclo != "s":
        print(f"Fin de consultas")

    while ciclo == "s":
    
        consulta = input("Ingrese el registro a consultar: ")

        registro = mapa_bme680.get(consulta)
        if registro is not None:  # Validamos que el registro exista
            print(f"Registro: {consulta}")
            for dir_hex, posicion in registro.items():
                        print(f"{dir_hex}: {posicion}")
        else:
            print(f"Error: El registro '{consulta}' no existe en el mapa.")

        ciclo = input("Desea consultar de nuevo? presione ¨s¨ para si: ")

        control_ciclos += 1
        if control_ciclos == 5:
            print(f"Excedido el limite de consultas")
            ciclo = "n"        


        if ciclo != "s":
            print(f"Fin de consultas")