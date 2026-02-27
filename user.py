from colorama import Fore

def pedir_nombre():
    while True:
        nombre = input(Fore.CYAN + "Nombre y apellidos: ").strip()
        if nombre.replace(" ", "").isalpha() and "  " not in nombre:
            print(Fore.GREEN + "El nombre está guardado")
            return nombre
        else:
            print(Fore.RED + "Error... ingrese un nombre válido")

def pedir_edad():
    while True:
        edad_input = input(Fore.CYAN + "Edad: ")
        if edad_input.isdigit():
            edad = int(edad_input)
            if 0 < edad <= 100:
                return edad
            else:
                print(Fore.RED + "La edad no es válida")
        else:
            print(Fore.RED + "Error... ingrese un número válido")
