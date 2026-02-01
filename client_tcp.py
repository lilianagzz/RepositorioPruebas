# client_tcp.py
import socket

HOST = input("IP del servidor (Enter=127.0.0.1): ").strip() or "127.0.0.1"
PORT = int(input("Puerto (Enter=5000): ").strip() or 5000)

def enviar(linea):
    with socket.create_connection((HOST, PORT), timeout=5) as c:
        c.sendall((linea+"\n").encode())
        print(c.makefile().readline(), end="")

while True:
    print("\n1) Listar  2) Iniciar  3) Detener  4) Ver lanzados  0) Salir")
    op = input("Opción: ").strip()
    if op == "1": enviar("LIST")
    elif op == "2":
        cmd = input("Comando (ej. sleep 100): ").strip()
        if cmd: enviar(f"START {cmd}")
    elif op == "3":
        pid = input("PID: ").strip()
        if pid.isdigit(): enviar(f"KILL {pid}")
        else: print("PID inválido")
    elif op == "4": enviar("LAUNCHED")
    elif op == "0": break


/*
Cómo ejecutar Tarea 2 (en el lab):

Terminal A: python3 server_tcp.py
Terminal B: python3 client_tcp.py → IP 127.0.0.1

Opción 2 → sleep 100 → verá OK PID ...
Opción 4 → verá el PID lanzado
Opción 3 → escriba ese PID → OK
Opción 1 → lista procesos (texto)*/