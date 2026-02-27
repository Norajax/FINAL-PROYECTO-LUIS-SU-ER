import time 
import sys
from colorama import Fore, init

init(autoreset=True)

def mostrar_menu():
    alumnos = []

    # --- Menú de bienvenida (lo dejamos igual) ---
    time.sleep(1)
    print(Fore.CYAN + "-- Control de Promoción del CPFP Luis Suñer Sanchis --")
    time.sleep(1)
    print(Fore.MAGENTA + "-----------------------------------------------------")
    time.sleep(1)
    print(Fore.MAGENTA + "----------------Entrando al sistema------------------")
    time.sleep(1)
    print(Fore.RED + "--------------------Cargando-------------------------")
    time.sleep(2)
    print(Fore.RED + "--" + Fore.GREEN + "---------------------100%--------------------------")
    time.sleep(1)
    print(Fore.RED + "-----------------------------------------------------")
    time.sleep(1)

    from user import pedir_nombre, pedir_edad
    from nota import pedir_nota, pedir_asistencia
    from funcion import calcular_media, promociona
    from final import mostrar_resumen

    while True:
        # Menú principal
        print(Fore.MAGENTA + "\n--- Menú ---")
        print("1. Ingresar alumno")
        print("2. Salir")

        opcion = input(Fore.CYAN + "Seleccione una opción: ").strip()

        if opcion == "1":
            # --- FASE 1: Registrar todos los alumnos ---
            while True:
                nombre = pedir_nombre()
                edad = pedir_edad()

                alumnos.append({"nombre": nombre, "edad": edad})

                opcion_alumno = input(Fore.MAGENTA + "¿Quieres añadir otro alumno? 1) Sí  2) No: ").strip()
                if opcion_alumno == "1":
                    continue
                elif opcion_alumno == "2":
                    break
                else:
                    print(Fore.RED + "Opción no válida, elige 1 o 2.")

            # --- FASE 2: Pedir notas y asistencia para cada alumno ---
            i = 0
            while i < len(alumnos):
                alumno = alumnos[i]
                print(Fore.CYAN + f"\nIngresando notas para: {alumno['nombre']} ({alumno['edad']} años)")
                n1 = pedir_nota(1, Fore.YELLOW)
                n2 = pedir_nota(2, Fore.CYAN)
                n3 = pedir_nota(3, Fore.BLUE)
                asistencia = pedir_asistencia()

                media = calcular_media(n1, n2, n3)
                promociona_alumno = promociona(media, asistencia)

                alumno["notas"] = [n1, n2, n3]
                alumno["media"] = media
                alumno["asistencia"] = asistencia
                alumno["promociona"] = promociona_alumno

                # Preguntar si se quiere poner nota al siguiente alumno
                if i + 1 < len(alumnos):
                    opcion_notas = input(Fore.MAGENTA + f"\n¿Quieres poner la nota al siguiente alumno ({alumnos[i+1]['nombre']})? 1) Sí  2) No: ").strip()
                    if opcion_notas == "1":
                        i += 1
                        continue
                    elif opcion_notas == "2":
                        break
                    else:
                        print(Fore.RED + "Opción no válida, elige 1 o 2.")
                        continue
                else:
                    # Si no hay más alumnos, terminamos la fase de notas
                    break

            # --- FASE 3: Mostrar resumen de todos los alumnos ---
            print(Fore.MAGENTA + "\n--- Resumen de todos los alumnos ---")
            for alumno in alumnos:
                # Modificamos mostrar_resumen para que no haga sys.exit()
                print("\nResumen del Alumno:")
                print(Fore.YELLOW + f"Nombre: {alumno['nombre']}")
                print(Fore.CYAN + f"Edad: {alumno['edad']}")
                print("Menor de edad" if alumno['edad'] < 18 else "Mayor de edad")
                print(Fore.YELLOW + f"Notas: {', '.join(map(str, alumno['notas']))}")
                print(Fore.CYAN + f"Media: {alumno['media']:.2f}")
                print(Fore.BLUE + f"Asistencia: {alumno['asistencia']}%")
                print(Fore.GREEN + "Promociona ✅" if alumno['promociona'] else Fore.RED + "Suspendido ❌")

            print(Fore.MAGENTA + "\nPrograma finalizado.")
            sys.exit()

        elif opcion == "2":
            print(Fore.MAGENTA + "Saliendo del sistema...")
            time.sleep(1)
            sys.exit()

        else:
            print(Fore.RED + "Opción no válida. Intente de nuevo.")
