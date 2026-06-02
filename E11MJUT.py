# MJUT
import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo = pyfiglet.figlet_format("MariaJose")

print(Fore.CYAN + titulo + Style.RESET_ALL)

print(Fore.MAGENTA + "Texto en color rojo")
from rich.console import Console

console = Console()

console.print("👤 [bold cyan]Nombre:[/bold cyan] mariajose")
console.print("🎂 [green]Edad:[/green] 20")
console.print("✅ [bold]Proceso completado[/bold]")

clientes = {}
opcion = " "
while opcion != '6':
    if opcion == '1':
        nit = input('Introduce NIT del cliente: ')
        nombre = input('Introduce el nombre del cliente: ')
        direccion = input('Introduce la direccion del cliente: ')
        telefono = input('Introduce el teléfono del cliente: ')
        email = input('Introduce el correo electronico del cliente: ')
        vip = input('¿Es un cliente preferente (S/N)? ')
        cliente = {'nombre':nombre, 'direccion':direccion, 'telefono':telefono, 'email':email, 'preferente':vip == 'S'}
        clientes[nit] = cliente
    if opcion == '2':
        nit = input('Introduce NIF del cliente: ')
        if nit in clientes:
            del clientes [nit]
        else:
            print('No existe el cliente con el nif', nit)
    if opcion == '3':
        nit = input('Introduce NIF del cliente: ')
        if nit in clientes:
            print('NIT:', nit)
            for clave, valor in clientes[nit].items():
                print(clave.title() + ':', valor)
        else:
            print('No existe el cliente con el nit', nit)
    if opcion == '4':
        print('Lista de clientes')
        for clave, valor in clientes.items():
            print(clave, valor['nombre'])
    if opcion == '5':
        print('Lista de clientes preferentes')
        for clave, valor in clientes.items():
            if valor['preferente']:
                print(clave, valor['nombre'])
    opcion = input('Menu de opciones\n(1) Anadir cliente\n(2) Eliminar cliente\n(3) Mostrar cliente\n(4) Listar clientes\n(5) Listar clientes preferentes\n(6) Terminar\nElige una opcion:')

