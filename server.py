import socket

HOST = "0.0.0.0"addr}")HOST = "0.0.0.0"   # Escucha en todas las interfaces
        while True:
            data = conn.recv(1024)   # Recibe hasta 1024 bytes
            if not data:
                break
            print(f"Recibido: {data.decode('utf-8')}")
            conn.sendall(data)       # Responde con lo mismo (eco)
PORT = 5000        # Puerto de escucha

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))        # Asocia IP:puerto
    s.listen()                  # Empieza a escuchar
    print(f"Servidor escuchando en {HOST}:{PORT} ...")
    conn, addr = s.accept()     # Espera a un cliente
    with conn:
