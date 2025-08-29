from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido a la API de la tienda"}


@app.get("/cliente/{nombre}")
def cliente(nombre: str):
    return {"mensaje": f"Hola {nombre}, gracias por visitarnos."}


@app.get("/producto")
def producto(nombre: str, precio: float):
    return {"mensaje": f"Producto {nombre} cuesta ${precio}"}


@app.get("/descuento")
def descuento(precio: float, porcentaje: float):
    precio_final = precio - (precio * porcentaje / 100)
    return {"mensaje": f"Precio final: ${precio_final}"}
