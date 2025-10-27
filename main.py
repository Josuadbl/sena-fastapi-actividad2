from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

@app.get("/")
def root():
    return {"mensaje": "Hola mundo"}

# Modelo de datos
class Producto(BaseModel):
    id: int
    nombre: str
    precio: float

# Simulación de base de datos
inventario: List[Producto] = []

# Listar productos
@app.get("/productos", response_model=List[Producto])
def listar_productos():
    return inventario

# Crear producto
@app.post("/productos", response_model=Producto)
def crear_producto(producto: Producto):
    for p in inventario:
        if p.id == producto.id:
            raise HTTPException(
                status_code=400,
                detail=f"Ya existe un producto con el ID {producto.id}"
            )
    inventario.append(producto)
    return producto

# Obtener producto por ID
@app.get("/productos/{id}", response_model=Producto)
def obtener_producto(id: int):
    for p in inventario:
        if p.id == id:
            return p
    raise HTTPException(status_code=404, detail="Producto no encontrado")

# Actualizar producto
@app.put("/productos/{id}", response_model=Producto)
def actualizar_producto(id: int, datos_actualizados: Producto):
    for i, p in enumerate(inventario):
        if p.id == id:
            inventario[i] = datos_actualizados
            return datos_actualizados
    raise HTTPException(status_code=404, detail="Producto no encontrado")

# Eliminar producto
@app.delete("/productos/{id}")
def eliminar_producto(id: int):
    for i, p in enumerate(inventario):
        if p.id == id:
            inventario.pop(i)
            return {"mensaje": "Producto eliminado"}
    raise HTTPException(status_code=404, detail="Producto no encontrado")