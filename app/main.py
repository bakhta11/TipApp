#from fastapi import FastAPI
#from app.api.routes import user, location, tip
#from app.db.database import engine
#from app.db.base import Base
#from app.models import user as user_model, location as location_model, tip as tip_model

#Base.metadata.create_all(bind=engine)

#app = FastAPI()

#app.include_router(user.router)
#app.include_router(location.router)
#app.include_router(tip.router)

from fastapi import FastAPI
from app.api.routes import user, location, tip
from app.db.database import engine, Base

from app.models import user as user_model, location as location_model, tip as tip_model

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(user.router)
app.include_router(location.router)
app.include_router(tip.router)