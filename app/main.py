from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy import select 
from sqlalchemy.orm import Session
from app import models, schemas
from app.database import Base, engine, get_db 


app = FastAPI()
Base.metadata.create_all(bind=engine)

@app.get("/")
def inicio():
    return {"mensaje": "FUNCIONAAAAAA!!!!!!!!"}


@app.post("/tareas", response_model= schemas.TareaRespuesta)
def crear_tarea(tarea: schemas.TareaCrear, db: Session = Depends(get_db)):
    nueva = models.Tarea(**tarea.model_dump())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva 


@app.get("/tareas", response_model=list[schemas.TareaRespuesta])
def listar_tareas(db: Session = Depends(get_db)):

    return db.scalars(select(models.Tarea)).all()


@app.get("/tareas/{tarea_id}", response_model=schemas.TareaRespuesta)
def obtener_tarea(tarea_id: int, db: Session = Depends(get_db)):
   tarea = db.get(models.Tarea, tarea_id)
   if tarea is None:
       raise HTTPException(status_code=404, detail="Tarea no encontrada")
   return tarea


@app.put("/tareas/{tarea_id}", response_model=schemas.TareaRespuesta)
def actualizar_tarea(tarea_id: int, datos: schemas.TareaCrear, db: Session = Depends(get_db)):
    tarea = db.get(models.Tarea, tarea_id)
    if tarea is None:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")


    tarea.titulo = datos.titulo
    tarea.descripcion = datos.descripcion
    tarea.completada = datos.completada


    db.commit()
    db.refresh(tarea)
    return tarea    



@app.patch("/tareas/{tarea_id}", response_model=schemas.TareaRespuesta)
def modificar_tarea(tarea_id: int, cambios: schemas.TareaParcial, db: Session = Depends(get_db)):
    tarea = db.get(models.Tarea, tarea_id)
    if tarea is None:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    datos = cambios.model_dump(exclude_unset=True)

    if not datos:
        raise HTTPException(status_code=404, detail="No se envio nungun dato para actualizar")

    if "titulo" in datos and datos["titulo"] is None:
        raise HTTPException(status_code=400, detail="El título no puede ser null")

    for campo, valor in datos.items():
        setattr(tarea, campo, valor)

    db.commit()
    db.refresh(tarea)
    return tarea  

@app.delete("/tareas/{tarea_id}")
def borrar_tarea(tarea_id: int, db: Session = Depends(get_db)):
    tarea = db.get(models.Tarea, tarea_id)
    if tarea is None:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    db.delete(tarea)
    db.commit()
    return {"mesaje": f"Tarea {tarea_id} eliminada"}




















