# server_tcp_discovery.py  (igual que server_tcp.py + hilo UDP)
import socket, threading, subprocess, shlex, time

HOST, PORT = "0.0.0.0", 5000
LANZADOS = set()

def ps_texto():
    out = subprocess.check_output(["ps","-eo","pid,comm,pcpu,pmem","--no-header"])
    return out.decode()

def atender(conn):
    f = conn.makefile("rwb")
    while True:
        linea = f.readline()
        if not linea: break
        cmd = linea.decode().strip().split()
        if not cmd: 
            f.write(b"ERROR\n"); f.flush(); continue
        acc = cmd[0].upper()
        if acc == "LIST": f.write((ps_texto()+"\n").encode())
        elif acc == "START":
            try:
                p = subprocess.Popen(shlex.split(" ".join(cmd[1:])))
                LANZADOS.add(p.pid); f.write(f"OK PID {p.pid}\n".encode())
            except Exception as e: f.write(f"ERROR {e}\n".encode())
        elif acc == "KILL":
            try:
                pid = int(cmd[1])
                if pid in LANZADOS:
                    subprocess.run(["kill", str(pid)]); LANZADOS.discard(pid); f.write(b"OK\n")
                else: f.write(b"ERROR PID no lanzado\n")
            except: f.write(b"ERROR PID invalido\n")
        elif acc == "LAUNCHED": f.write((" ".join(map(str, sorted(LANZADOS)))+"\n").encode())
        else: f.write(b"ERROR\n")
        f.flush()
    conn.close()

def servidor_tcp():
    with socket.create_server((HOST, PORT), reuse_port=True) as s:
        print(f"Servidor en {HOST}:{PORT}")
        while True:
            c, _ = s.accept()
            threading.Thread(target=atender, args=(c,), daemon=True).start()

def descubrir_udp():
    # Responde al broadcast "DISCOVER" en UDP/9999 con "SRV <PORT>"
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("", 9999))
    while True:
        msg, peer = sock.recvfrom(1024)
        if msg.strip() == b"DISCOVER":
            sock.sendto(f"SRV {PORT}".encode(), peer)
        time.sleep(0.01)

if __name__ == "__main__":
    threading.Thread(target=descubrir_udp, daemon=True).start()
    servidor_tcp()


