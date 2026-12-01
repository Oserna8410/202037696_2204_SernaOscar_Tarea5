def control_autoclave():        
    # ESCENARIO 1: Copie exactamente este bloque para auditar
        sistema_activo = True
        temperatura = 25
        control_ciclo = 0
        while sistema_activo and control_ciclo < 70: # se limita el ciclo a 70 repeticiones
            if temperatura > 130: 
                print("ALERTA CRÍTICA: Parada de emergencia")
                sistema_activo = False
            elif temperatura < 115:
                print("Estado: Calentando autoclave")
                temperatura += 2
                print ("Temperatura actual = ", temperatura)
            elif temperatura >= 115 and temperatura <= 121:
                    print("Estado: Fase estable de esterilización")
                    temperatura += 1
                    print ("Temperatura actual = ", temperatura)
            else:
                print("Estado: Enfriamiento activo")
                temperatura -= 3
                print ("Temperatura actual = ", temperatura)

            control_ciclo += 1
            if control_ciclo >= 70:
                print("Fin de ciclo")