from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from pathlib import Path
import sqlite3
import hashlib
import secrets

router = APIRouter()

BASE_DIR = Path(__file__).resolve().parents[2]
DB_PATH = BASE_DIR / "users.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


init_db()


@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    from fastapi.templating import Jinja2Templates

    templates = Jinja2Templates(directory="templates")
    return templates.TemplateResponse(
        request=request,
        name="login.html"
    )


@router.post("/login")
async def login(
    request: Request,
    email: str = Form(...),
    password: str = Form(...)
):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, name, password_hash FROM users WHERE email = ?",
        (email.lower().strip(),)
    )

    user = cursor.fetchone()
    conn.close()

    if not user or user[2] != hash_password(password):
        return RedirectResponse(
            url="/auth/login?error=Invalid%20email%20or%20password",
            status_code=303
        )

    response = RedirectResponse(url="/builder", status_code=303)

    response.set_cookie(
        key="user_id",
        value=str(user[0]),
        httponly=True,
        samesite="lax"
    )

    return response


@router.get("/signup", response_class=HTMLResponse)
async def signup_page(request: Request):
    from fastapi.templating import Jinja2Templates

    templates = Jinja2Templates(directory="templates")
    return templates.TemplateResponse(
        request=request,
        name="signup.html"
    )


@router.post("/signup")
async def signup(
    name: str = Form(...),
    email: str = Form(...),
    password: str = Form(...)
):
    name = name.strip()
    email = email.lower().strip()

    if len(password) < 6:
        return RedirectResponse(
            url="/auth/signup?error=Password%20must%20be%20at%20least%206%20characters",
            status_code=303
        )

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO users (name, email, password_hash)
            VALUES (?, ?, ?)
            """,
            (name, email, hash_password(password))
        )

        conn.commit()

    except sqlite3.IntegrityError:
        conn.close()

        return RedirectResponse(
            url="/auth/signup?error=Email%20already%20registered",
            status_code=303
        )

    conn.close()

    return RedirectResponse(
        url="/auth/login?success=Account%20created%20successfully",
        status_code=303
    )


@router.get("/logout")
async def logout():
    response = RedirectResponse(url="/", status_code=303)
    response.delete_cookie("user_id")
    return response