# multi_client.py
import socket, time

DISC_PORT = 9999

def descubrir(timeout=1.0):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    s.settimeout(timeout)
    s.sendto(b"DISCOVER", ("255.255.255.255", DISC_PORT))
    encontrados, t0 = [], time.time()
    while time.time() - t0 < timeout:
        try:
            msg, (ip, _) = s.recvfrom(1024)
            tag, port = msg.decode().split()
            if tag == "SRV": encontrados.append((ip, int(port)))
        except socket.timeout:
            break
    # quitar duplicados preservando orden
    unicos = []
    for x in encontrados:
        if x not in unicos: unicos.append(x)
    return unicos

def enviar(ip, port, linea):
    try:
        with socket.create_connection((ip, port), timeout=3) as c:
            c.sendall((linea+"\n").encode())
            print(ip, "→", c.makefile().readline().strip())
    except Exception as e:
        print(ip, "→ ERROR", e)

sv = descubrir()
if not sv:
    print("No hay servidores. ¿server_tcp_discovery.py corriendo?")
    exit(0)

print("Servidores encontrados:", sv)
print("Escribe comandos: LIST | START <cmd> | KILL <pid> | LAUNCHED | SALIR")

while True:
    linea = input("> ").strip()
    if not linea: continue
    if linea.upper() == "SALIR": break
    for ip, port in sv:
        enviar(ip, port, linea)

/*Cómo ejecutar Tarea 3 (en red local del lab):

En cada servidor (máquina/VM): python3 server_tcp_discovery.py
En la máquina cliente: python3 multi_client.py → verá la lista de servidores.
Escriba comandos de texto:

LIST
START sleep 100
LAUNCHED
KILL <pid> (use un PID que haya dado ese servidor)




Si el lab no permite broadcast UDP, puede saltar el descubrimiento y usar client_tcp.py apuntando por IP manualmente.


Guía de prueba rápida (para el aula)


En una sola máquina (local):

Terminal A: python3 server_tcp.py
Terminal B: python3 client_tcp.py → IP 127.0.0.1
START sleep 100 → OK PID ... → LAUNCHED → KILL ... → OK



Entre dos máquinas (red):

Servidor en PC1: python3 server_tcp_discovery.py
Cliente en PC2: python3 multi_client.py
START sleep 100 → verá respuestas por cada servidor.*/