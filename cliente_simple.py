# client_simple.py
import socket

HOST = input("IP del servidor: ") or "127.0.0.1"
PORT = 5000

def enviar(linea):
    with socket.create_connection((HOST, PORT)) as c:
        c.sendall((linea + "\n").encode())
        resp = c.makefile().readline()
        print(resp)

while True:
    print("\n1) Listar")
    print("2) Iniciar")
    print("3) Detener")
    print("4) Ver lanzados")
    print("0) Salir")
    op = input("Opción: ")

    if op == "1":
        enviar("LIST")
    elif op == "2":
        cmd = input("Comando: ")
        enviar(f"START {cmd}")
    elif op == "3":
        pid = input("PID: ")
        enviar(f"KILL {pid}")
    elif op == "4":
        enviar("LAUNCHED")
    elif op == "0":
        break