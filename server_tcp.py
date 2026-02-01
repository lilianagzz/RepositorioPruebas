# server_tcp.py
import socket, threading, subprocess, shlex

HOST, PORT = "0.0.0.0", 5000
LANZADOS = set()  # PIDs iniciados por ESTE servidor (seguridad)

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
            f.write(b"ERROR comando vacio\n"); f.flush(); continue

        acc = cmd[0].upper()
        if acc == "LIST":
            f.write((ps_texto()+"\n").encode())

        elif acc == "START":
            try:
                p = subprocess.Popen(shlex.split(" ".join(cmd[1:])))
                LANZADOS.add(p.pid)
                f.write(f"OK PID {p.pid}\n".encode())
            except Exception as e:
                f.write(f"ERROR {e}\n".encode())

        elif acc == "KILL":
            try:
                pid = int(cmd[1])
                if pid in LANZADOS:
                    subprocess.run(["kill", str(pid)], check=False)
                    LANZADOS.discard(pid)
                    f.write(b"OK\n")
                else:
                    f.write(b"ERROR PID no fue iniciado por este servidor\n")
            except:
                f.write(b"ERROR PID invalido\n")

        elif acc == "LAUNCHED":
            f.write((" ".join(map(str, sorted(LANZADOS)))+"\n").encode())

        else:
            f.write(b"ERROR comando desconocido\n")
        f.flush()
    conn.close()

def main():
    with socket.create_server((HOST, PORT), reuse_port=True) as s:
        print(f"Servidor en {HOST}:{PORT}")
        while True:
            c, _ = s.accept()
            threading.Thread(target=atender, args=(c,), daemon=True).start()

if __name__ == "__main__":
    main()