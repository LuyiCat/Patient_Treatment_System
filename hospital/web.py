import hashlib
import secrets
import uvicorn
from uuid import UUID

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse, Response
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel, ConfigDict, Field

from .db import ROOT, transaction
from .roster import PORTS, password_proof

STATIC = ROOT / "hospital" / "static"
DUMMY = secrets.token_hex(16)


class Login(BaseModel):
    model_config = ConfigDict(extra="forbid")
    login: str = Field(min_length=1, max_length=64)
    password: str = Field(min_length=1, max_length=128)


class Task(BaseModel):
    model_config = ConfigDict(extra="forbid")
    task: str = Field(max_length=40)


def digest(token):
    return hashlib.sha256(token.encode()).hexdigest()


def create_app(site):
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    cookie = f"hospital_{site}"
    prefix = "/" + site
    host = f"127.0.0.1:{PORTS[site]}"

    @app.middleware("http")
    async def local(request, call_next):
        if request.headers.get("host") != host:
            return Response(status_code=400)
        if request.method != "GET" and (request.headers.get("origin") != "http://" + host
                                         or request.headers.get("x-hospital") != site):
            return Response(status_code=403)
        res = await call_next(request)
        res.headers.update({
            "Cache-Control": "no-store",
            "Referrer-Policy": "no-referrer",
            "X-Content-Type-Options": "nosniff",
            "Content-Security-Policy": "default-src 'self'; object-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'",
            "Cross-Origin-Resource-Policy": "same-origin",
        })
        return res

    @app.exception_handler(RequestValidationError)
    async def invalid(request, exc):
        return JSONResponse({}, status_code=400)

    @app.get("/")
    def page():
        return FileResponse(STATIC / "index.html")

    @app.get("/icons.js")
    def icons():
        return FileResponse(ROOT / "node_modules/lucide/dist/umd/lucide.min.js")

    @app.get("/app.js")
    def script():
        return FileResponse(STATIC / "app.js")

    @app.get("/style.css")
    def style():
        return FileResponse(STATIC / "style.css")

    @app.get("/favicon.ico")
    def favicon():
        return Response(status_code=204)

    @app.post(prefix + "/login")
    def login(form: Login):
        token = secrets.token_urlsafe(32)
        with transaction() as cur:
            cur.execute("SELECT api.credential(%s,%s)", (form.login, site))
            salt = cur.fetchone()["credential"]
            proof = password_proof(form.password, salt or DUMMY)
            cur.execute("SELECT api.sign_in(%s,%s,%s,%s)", (form.login, site, proof, digest(token)))
            valid = cur.fetchone()["sign_in"]
        res = JSONResponse({}, status_code=200 if valid else 401)
        if valid:
            res.set_cookie(cookie, token, path=prefix, httponly=True, samesite="strict", max_age=28800)
        return res

    def dispatch(req, op, case=None, task=None):
        key = digest(req.cookies.get(cookie, ""))
        with transaction() as cur:
            cur.execute("SELECT api.request(%s,%s,%s,%s,%s)", (key,site,op,str(case) if case else None,task))
            result = cur.fetchone()["request"]
        res = JSONResponse({} if result["data"] is None else result["data"],
                           status_code=result["status"])
        if op == "logout" or result["status"] == 401:
            res.delete_cookie(cookie, path=prefix)
        return res

    @app.get(prefix + "/board")
    def board(request: Request):
        return dispatch(request, "board")

    @app.get(prefix + "/session")
    def presence(request: Request):
        return {"present": bool(request.cookies.get(cookie))}

    @app.get(prefix + "/cases/{case}")
    def detail(request: Request, case: UUID):
        return dispatch(request, "detail", case)

    @app.post(prefix + "/cases/{case}/complete")
    def complete(request: Request, case: UUID, form: Task):
        return dispatch(request, "complete", case, form.task)

    @app.get(prefix + "/audit")
    def audit(request: Request):
        return dispatch(request, "audit")

    @app.post(prefix + "/logout")
    def logout(request: Request):
        return dispatch(request, "logout")

    return app


def serve(site):
    uvicorn.run(create_app(site), host="127.0.0.1", port=PORTS[site], access_log=False,
                proxy_headers=False)
