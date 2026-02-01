import socket

SERVER_IP = "127.0.0.1"  # Cambia por la IP del servidor si está en otra máquina
SERVER_PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((SERVER_IP, SERVER_PORT))  # Conecta al socket del servidor
    msg = "Hola, servidor. ¿Me escuchas?"
    s.sendall(msg.encode("utf-8"))       # Envía bytes
    data = s.recv(1024)                  # Espera respuesta
    print("Respuesta:", data.decode("utf-8"))