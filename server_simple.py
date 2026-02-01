# server_simple.py
import socket, threading, subprocess, shlex

LAUNZ = set()
HOST, PORT = "0.0.0.0", 5000

def ejecutar_ps():
    out = subprocess.check_output(["ps","-eo","pid,comm,pcpu,pmem","--no-header"])
    return out.decode()

def manejar(conn):
    f = conn.makefile("rwb")
    while True:
        linea = f.readline()
        if not linea:
            break
        cmd = linea.decode().strip().split()
        if not cmd:
            continue

        accion = cmd[0].upper()

        if accion == "LIST":
            resp = ejecutar_ps()

        elif accion == "START":
            comando = shlex.split(" ".join(cmd[1:]))
            p = subprocess.Popen(comando)
            LAUNZ.add(p.pid)
            resp = f"OK PID {p.pid}"

        elif accion == "KILL":
            pid = int(cmd[1])
            if pid in LAUNZ:
                subprocess.run(["kill", str(pid)])
                LAUNZ.remove(pid)
                resp = "OK"
            else:
                resp = "ERROR PID NO INICIADO"

        elif accion == "LAUNCHED":
            resp = " ".join(map(str, LAUNZ))

        else:
            resp = "ERROR COMANDO DESCONOCIDO"

        f.write((resp + "\n").encode())
        f.flush()
    conn.close()

def servidor():
    with socket.create_server((HOST, PORT), reuse_port=True) as s:
        print("Servidor listo en puerto", PORT)
        while True:
            c, a = s.accept()
            threading.Thread(target=manejar, args=(c,), daemon=True).start()

if __name__ == "__main__":
    servidor()