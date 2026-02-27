import time
import sys
from colorama import Fore

def mostrar_resumen(nombre, edad, notas, media, asistencia, promociona_alumno):
    print("\nResumen del Alumno:")
    print(Fore.YELLOW + f"Nombre: {nombre}")
    print(Fore.CYAN + f"Edad: {edad}")
    print("Menor de edad" if edad < 18 else "Mayor de edad")
    print(Fore.YELLOW + f"Notas: {', '.join(map(str, notas))}")
    print(Fore.CYAN + f"Media: {media:.2f}")
    print(Fore.BLUE + f"Asistencia: {asistencia}%")
    print(Fore.GREEN + "Promociona ✅" if promociona_alumno else Fore.RED + "Suspendido ❌")

    time.sleep(2)
    print(Fore.MAGENTA + "\nPrograma finalizado.")
    sys.exit()
