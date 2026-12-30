import os
import secrets
import subprocess
from contextlib import contextmanager
from pathlib import Path

import psycopg2
from psycopg2.extras import RealDictCursor

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / ".hospital"
DATA = STATE / "pgdata"
BIN = Path(os.getenv("HOSPITAL_PG_BIN", ROOT / "node_modules/@embedded-postgres/darwin-arm64/native/bin"))
DB = "teaching_hospital"
PORT = 55437


def private_file(path, content):
    with os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w") as f:
        f.write(content)


def connection(user="portal", db=DB):
    return psycopg2.connect(host=str(STATE), port=PORT, user=user, dbname=db,
                            password=(STATE / user).read_text().strip(),
                            cursor_factory=RealDictCursor, connect_timeout=3)


@contextmanager
def transaction(user="portal", db=DB):
    conn = connection(user, db)
    try:
        with conn, conn.cursor() as cur:
            yield cur
    finally:
        conn.close()


def pg_ctl(*args, **kwargs):
    return subprocess.run([BIN / "pg_ctl", "-D", DATA, *args], cwd=STATE, **kwargs)


def start():
    STATE.mkdir(exist_ok=True, mode=0o700)
    STATE.chmod(0o700)
    if not (DATA / "PG_VERSION").exists():
        if not (STATE / "owner").exists():
            private_file(STATE / "owner", secrets.token_urlsafe(32))
        subprocess.run([BIN / "initdb", "-D", DATA, "-U", "owner", "--encoding=UTF8",
                        "--locale=C", "--auth=scram-sha-256", "--pwfile", STATE / "owner"],
                       check=True, cwd=STATE)
        with (DATA / "postgresql.conf").open("a") as config:
            config.write(f"""
listen_addresses=''
port={PORT}
unix_socket_directories='..'
unix_socket_permissions=0700
log_min_error_statement=panic
log_parameter_max_length_on_error=0
""")
    if pg_ctl("status", capture_output=True).returncode != 0:
        pg_ctl("-l", STATE / "postgres.log", "-w", "start", check=True)


def provision():
    start()
    if not (STATE / "portal").exists():
        private_file(STATE / "portal", secrets.token_urlsafe(32))
    conn = connection("owner", "postgres")
    try:
        conn.autocommit = True
        with conn.cursor() as cur:
            cur.execute("SELECT 1 FROM pg_roles WHERE rolname='portal'")
            if not cur.fetchone():
                cur.execute("CREATE ROLE portal LOGIN PASSWORD %s", ((STATE / "portal").read_text(),))
            cur.execute("SELECT 1 FROM pg_database WHERE datname=%s", (DB,))
            if not cur.fetchone():
                cur.execute("CREATE DATABASE teaching_hospital")
    finally:
        conn.close()
