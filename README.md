# ✅ API de Tareas

API REST para gestionar tareas, construida con FastAPI y SQLite.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![Estado](https://img.shields.io/badge/Estado-en%20desarrollo-orange)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?logo=sqlalchemy&logoColor=white)


![Documentación de la API](images/docs.png)

## ✨ Características

- CRUD completo de tareas (crear, listar, obtener, reemplazar, modificar y eliminar)
- Validación automática de datos con Pydantic
- Manejo de errores con códigos HTTP correctos (404, 422)
- Persistencia en una base de datos SQLite
- Documentación interactiva generada automáticamente
- Registro de usuarios con la contraseña guardada como hash (bcrypt), sin devolverla nunca

## 🚀 Instalación

```bash
# 1. Crea y activa un entorno virtual
python -m venv venv
venv\Scripts\activate

# 2. Instala las dependencias
python -m pip install -r requirements.txt
```

## ▶️ Ejecución

```bash
python -m uvicorn app.main:app --reload
```

La documentación interactiva queda en http://127.0.0.1:8000/docs

## 📚 Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| `GET` | `/tareas` | Lista todas las tareas |
| `GET` | `/tareas/{id}` | Obtiene una tarea |
| `POST` | `/tareas` | Crea una tarea |
| `PUT` | `/tareas/{id}` | Reemplaza una tarea completa |
| `PATCH` | `/tareas/{id}` | Modifica solo los campos enviados |
| `DELETE` | `/tareas/{id}` | Elimina una tarea |
| `POST` | `/usuarios` | Registra un usuario (la contraseña se guarda hasheada) |

## 📝 Ejemplo

```json
{
  "titulo": "Estudiar FastAPI",
  "descripcion": "Terminar el CRUD",
  "completada": false
}
```

Registrar un usuario (`POST /usuarios`):

```json
{
  "nombre": "carlos",
  "contrasena": "clave123"
}
```

La respuesta devuelve solo el `id` y el `nombre`: nunca la contraseña ni su hash.

## 🗺️ Próximos pasos

- [x] Reorganizar el código en módulos
- [x] Migrar a SQLAlchemy
- [x] Agregar pruebas con pytest
- [x] Registro de usuarios
- [ ] Inicio de sesión con token
- [ ] Proteger las rutas de tareas
- [ ] Que cada usuario vea solo sus tareas

## 🧪 Pruebas

```bash
python -m pytest -v
```

