#MJUT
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

monedas = {'euro': "€", 'dollar': '$', 'yen':'¥'}
moneda = input("introduce una divisa")
if moneda.title()in monedas:
    print(monedas[moneda.title()])
else:
    print("la divisa no esta")
