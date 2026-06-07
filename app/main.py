from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from app.api.v1.router import api_router

app = FastAPI(title="BlueSky ABA Core")


# When entering http://127.0.0.1:8000, it redirects you directly to Swagger
@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")


app.include_router(api_router)
