from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

# Conectar carpetas
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Página principal
@app.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# Procesar formulario
@app.post("/registro")
def registro(nombre: str = Form(...), correo: str = Form(...)):
    return {"mensaje": f"Gracias {nombre}, tu correo {correo} fue registrado correctamente"}