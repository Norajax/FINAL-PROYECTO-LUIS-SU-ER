from colorama import Fore

def pedir_nota(numero, color):
    while True:
        try:
            nota = float(input(color + f"Dime la nota {numero} (0-10): ").replace(",", "."))
            if 0 <= nota <= 10:
                print(Fore.GREEN + "Nota guardada")
                return nota
            else:
                print(Fore.RED + "La nota no es válida")
        except ValueError:
            print(Fore.RED + "Ingrese un número válido")

def pedir_asistencia():
    while True:
        try:
            asistencia = float(input(Fore.CYAN + "Asistencia (0-100): "))
            if 0 <= asistencia <= 100:
                print(Fore.GREEN + "Asistencia guardada")
                return asistencia
            else:
                print(Fore.RED + "La asistencia no es válida")
        except ValueError:
            print(Fore.RED + "Ingrese un número válido")
