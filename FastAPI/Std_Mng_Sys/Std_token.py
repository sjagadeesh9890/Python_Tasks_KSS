import os
import secrets
from datetime import datetime, timedelta, timezone
from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, HTTPException
from fastapi.routing import APIRoute
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt

from Std_sqlite import app as sqlite_app

app = FastAPI(title="Student Management with SQLite and JWT")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")
jwt_secret = os.environ["STUDENT_JWT_SECRET"]
admin_password = os.environ["STUDENT_ADMIN_PASSWORD"]


@app.post("/login")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()]):
    password_matches = secrets.compare_digest(
        form.password.encode("utf-8"), admin_password.encode("utf-8")
    )
    if form.username != "admin" or not password_matches:
        raise HTTPException(status_code=401, detail="Invalid login")

    expires_at = datetime.now(timezone.utc) + timedelta(minutes=30)
    token = jwt.encode({"sub": form.username, "exp": expires_at}, jwt_secret, algorithm="HS256")
    return {"access_token": token, "token_type": "bearer"}


def verify_token(token: Annotated[str, Depends(oauth2_scheme)]):
    try:
        claims = jwt.decode(
            token, jwt_secret, algorithms=["HS256"], options={"require_exp": True}
        )
        if claims.get("sub") == "admin":
            return
    except JWTError:
        pass

    raise HTTPException(
        status_code=401,
        detail="Invalid or expired token",
        headers={"WWW-Authenticate": "Bearer"},
    )


# Reuse the original student routes with token verification.
student_routes = APIRouter(
    routes=[
        route
        for route in sqlite_app.routes
        if isinstance(route, APIRoute) and route.path.split("/")[1:2] == ["students"]
    ]
)
app.include_router(student_routes, dependencies=[Depends(verify_token)])
