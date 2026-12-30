"""Local lifecycle controls for this project's three web workers."""
import fcntl
import signal
import socket
import subprocess
import sys
import time
from contextlib import closing
from urllib.request import build_opener, ProxyHandler

from .db import ROOT, STATE, start
from .roster import PORTS

CONTROL = STATE / "web.sock"


def ready():
    opener = build_opener(ProxyHandler({}))
    try:
        for site, port in PORTS.items():
            with opener.open(f"http://127.0.0.1:{port}/{site}/session", timeout=1) as res:
                if res.status != 200:
                    return False
        return True
    except OSError:
        return False


def signal_server(command):
    with closing(socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)) as client:
        client.settimeout(3)
        try:
            client.connect(str(CONTROL))
        except (FileNotFoundError, ConnectionRefusedError):
            return False
        client.sendall(command)
        return client.recv(10) == b"ok"


def background():
    start()
    if not signal_server(b"status"):
        with (STATE / "web.log").open("ab") as log:
            child = subprocess.Popen([sys.executable, "-m", "hospital", "serve"], cwd=ROOT,
                start_new_session=True, stdin=subprocess.DEVNULL, stdout=log, stderr=log)
        for _ in range(80):
            if child.poll() is not None:
                raise SystemExit("启动失败，请查看 .hospital/web.log")
            if ready() and signal_server(b"status"):
                break
            time.sleep(.15)
    if not ready():
        raise SystemExit("工作台未全部启动，请检查 .hospital/web.log")
    for site, port in PORTS.items():
        print(site, f"http://127.0.0.1:{port}/")


def supervise(workers):
    def terminate(*_):
        raise KeyboardInterrupt
    signal.signal(signal.SIGTERM, terminate)
    with (STATE / "web.lock").open("a") as lock, closing(socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)) as sock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        CONTROL.unlink(missing_ok=True)
        sock.bind(str(CONTROL))
        sock.listen()
        sock.settimeout(1)
        try:
            for worker in workers:
                worker.start()
            while all(worker.is_alive() for worker in workers):
                try:
                    conn, _ = sock.accept()
                    with conn:
                        conn.settimeout(1)
                        stop = conn.recv(16) == b"stop"
                        conn.sendall(b"ok")
                        if stop:
                            break
                except (TimeoutError, ConnectionError):
                    continue
            if any(worker.exitcode for worker in workers):
                raise SystemExit("请检查端口占用")
        except KeyboardInterrupt:
            pass
        finally:
            for worker in workers:
                if worker.is_alive():
                    worker.terminate()
            for worker in workers:
                if worker.pid:
                    worker.join(timeout=4)
            CONTROL.unlink(missing_ok=True)
