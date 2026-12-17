
def test_inicio(client):
    respuesta = client.get("/")
    assert respuesta.status_code == 200

def test_listar_tareas_vacio(client):
    respuesta = client.get("/tareas")
    assert respuesta.status_code == 200
    assert respuesta.json() == []

def test_crear_tarea(client):
    respuesta = client.post("/tareas", json={"titulo": "Probar pytest"})
    assert respuesta.status_code == 200

    datos = respuesta.json()
    assert datos["titulo"] == "Probar pytest"
    assert datos["completada"] is False
    assert "id" in datos 

def test_obtener_tarea(client):
    creada = client.post("/tareas", json={"titulo": "Tarea de prueba"})
    tarea_id = creada.json()["id"]

    respuesta = client.get(f"/tareas/{tarea_id}")

    assert respuesta.status_code == 200
    assert respuesta.json()["titulo"] == "Tarea de prueba"

def test_obtener_tarea_inexistente(client):
    respuesta = client.get("/tareas/999")
    assert respuesta.status_code == 404

def test_modificar_tarea_parcialmente(client):
    titulo = "Tarea original"
    creada = client.post("/tareas", json={"titulo": titulo, "descripcion": "Texto"})
    tarea_id = creada.json()["id"]

    respuesta = client.patch(f"/tareas/{tarea_id}", json={"completada": True})

    assert respuesta.status_code == 200
    assert respuesta.json()["completada"] is True
    assert respuesta.json()["titulo"] == titulo

def test_eliminar_tarea(client):
    creada = client.post("/tareas", json={"titulo": "Tarea a eliminar"})
    tarea_id = creada.json()["id"]

    respuesta = client.delete(f"/tareas/{tarea_id}")
    assert respuesta.status_code == 200
 
    respuesta = client.get(f"/tareas/{tarea_id}")
    assert respuesta.status_code == 404

def test_reemplazar_tarea_completa(client):
    creada = client.post("/tareas", json={"titulo": "Tarea a reemplazar"})
    tarea_id = creada.json()["id"]

    nueva_tarea = {
        "titulo": "Tarea reemplazada",
        "descripcion": "Nueva descripción",
        "completada": True
    }

    respuesta = client.put(f"/tareas/{tarea_id}", json=nueva_tarea)
    assert respuesta.status_code == 200

    datos = respuesta.json()
    assert datos["titulo"] == nueva_tarea["titulo"]
    assert datos["descripcion"] == nueva_tarea["descripcion"]
    assert datos["completada"] is True

def test_registrar_usuario(client):
    respuesta = client.post("/usuarios", json={"nombre": "Carlos", "contraseña": "password123"})

    assert respuesta.status_code == 201
    datos = respuesta.json()
    assert datos["nombre"] == "Carlos"
    assert "id" in datos
    assert "contraseña" not in datos  
    assert "contraseña_hash" not in datos

def test_registrar_usuario_existente(client):
    cuerpo = {"nombre": "Carlos", "contraseña": "password123"}
    client.post("/usuarios", json=cuerpo)
    respuesta = client.post("/usuarios", json=cuerpo)
    assert respuesta.status_code == 409
