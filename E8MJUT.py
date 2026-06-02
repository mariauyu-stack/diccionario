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

carrito_compra = {}
continuar = True
while continuar:
    item = input('Introduce un articulo: ')
    precio = float(input('Introduce el precio de ' + item + ': '))
    carrito_compra[item] = precio
    continuar = input('¿Quieres añadir articulos a la lista (Si/No)? ') == "Si"
coste = 0
print('Lista de la compra')
for item, precio in carrito_compra.items():
    print(item, '\t', precio)
    coste += precio
print('Coste total: ', coste)