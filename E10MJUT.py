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

facturas = {}
cobrado = 0
pendiente = 0
more = ''
while more != 'T':
    if more == 'A' :
        clave = input( 'Introduce el numero de la factura: ')
        coste = float(input('Introduce el coste de la factura: '))
        facturas [clave] = coste
        pendiente += coste
    if more == 'P' :
        clave = input('Introduce el número de la factura a pagar: ')
        coste = facturas.pop(clave, 0)
        cobrado += coste
        pendiente -= coste
    print('Recaudado:', cobrado)
    print('Pendiente de cobro: ', pendiente)
    more = input('¿Quieres anadir una nueva factura (A), pagarla (P) o terminar (T)?')