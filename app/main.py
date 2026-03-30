from fastapi import FastAPI
from app.api.routes import user, location, tip

app = FastAPI()

app.include_router(user.router)
app.include_router(location.router)
app.include_router(tip.router)
