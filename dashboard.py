import socket
from rich.console import Console
from rich.table import Table
from rich.live import Live
import time

# Use a specific port for monitoring logs
MONITOR_PORT = 9000
console = Console()

def start_dashboard():
    dash_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) # UDP for logging
    dash_sock.bind(('0.0.0.0', MONITOR_PORT))
    
    table = Table(title="Distributed Service - Network Monitor")
    table.add_column("Timestamp", style="cyan")
    table.add_column("Event", style="magenta")
    table.add_column("Details", style="green")
    table.add_column("Status", style="bold yellow")

    console.print("[bold green]Dashboard Initialized. Waiting for network packets...[/bold green]")

    with Live(table, refresh_per_second=1):
        while True:
            data, addr = dash_sock.recvfrom(1024)
            log_entry = data.decode().split("|")
            # Log format: Timestamp | Event | Details | Status
            table.add_row(log_entry[0], log_entry[1], log_entry[2], log_entry[3])

if __name__ == "__main__":
    start_dashboard()