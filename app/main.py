from fastapi import FastAPI
from fastapi.responses import RedirectResponse  # Importamos la respuesta de redirección

from app.api.v1.router import api_router

app = FastAPI(title="BlueSky ABA Core")


# Al entrar a http://127.0.0.1:8000, te manda directo a Swagger
@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")


app.include_router(api_router)
