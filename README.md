# <div align="center">

# 🚀 API REST con Flask, SQLAlchemy y PostgreSQL

### Una API RESTful robusta para gestión de usuarios

[![Python](https://img.shields.io/badge/Python-3.14-blue?style=flat-square&logo=python)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.x-green?style=flat-square&logo=flask)](https://flask.palletsprojects.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Latest-336791?style=flat-square&logo=postgresql)](https://www.postgresql.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)

[📖 Documentación](#-documentación) • [🛠️ Instalación](#️-instalación) • [🚀 Inicio Rápido](#-inicio-rápido) • [📝 Endpoints](#-endpoints)

</div>

---

## 📋 Descripción

Una **API REST profesional** construida con **Flask**, **SQLAlchemy** y **PostgreSQL** para la gestión completa de usuarios. Incluye validación de datos, migraciones de base de datos, manejo de errores robusto y estructura escalable.

### ✨ Características

- ✅ **CRUD completo** de usuarios (Create, Read, Update, Delete)
- ✅ **Base de datos PostgreSQL** containerizada con Docker
- ✅ **Migraciones automáticas** con Flask-Migrate/Alembic
- ✅ **Validación de datos** robusta
- ✅ **Manejo de errores** profesional con respuestas JSON
- ✅ **CORS habilitado** para frontend integrado
- ✅ **Estructura modular** y fácil de escalar
- ✅ **Documentación completa** del código

---

## 🛠️ Stack Tecnológico

| Componente | Versión | Descripción |
|-----------|---------|-------------|
| **Python** | 3.14 | Lenguaje de programación |
| **Flask** | 2.x | Framework web ligero |
| **SQLAlchemy** | Latest | ORM para manejo de BD |
| **Flask-Migrate** | Latest | Migraciones de BD |
| **PostgreSQL** | Latest | Base de datos relacional |
| **Docker** | Latest | Containerización |
| **Pipenv** | Latest | Gestor de dependencias |

---

## 📦 Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:

| Herramienta | Enlace | Comando (si aplica) |
|------------|--------|-------------------|
| **Python 3.14** | [Descargar](https://www.python.org/downloads/) | `python --version` |
| **Pipenv** | [Instalación](https://pipenv.pypa.io/) | `pip install pipenv` |
| **Docker Desktop** | [Descargar](https://www.docker.com/products/docker-desktop/) | `docker --version` |
| **Git** | [Descargar](https://git-scm.com/) | `git --version` |
| **Postman** (opcional) | [Descargar](https://www.postman.com/downloads/) | Para probar la API |

---

## 🚀 Instalación

### 1️⃣ Clonar el Repositorio

```bash
git clone https://github.com/mkcodev/API-REST-con-Flask-SQLAlchemy-y-PostgreSQL.git
cd "API REST con Flask"
```

### 2️⃣ Crear el Archivo `.env`

El archivo `.env` **NO se sube al repositorio** por razones de seguridad. Créalo manualmente en la raíz del proyecto:

```bash
# .env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/appflask
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=tu-clave-secreta-super-segura-cambiar-en-produccion
```

### 3️⃣ Instalar Dependencias

```bash
pipenv install
```

### 4️⃣ Activar el Entorno Virtual

```bash
pipenv shell
```

> 💡 **Nota:** El prompt mostrará el nombre del entorno entre paréntesis. Debes hacer esto **cada vez** que abras una terminal nueva.

---

## 🐘 Base de Datos con Docker

### 5️⃣ Iniciar Docker Desktop

1. Abre el **menú inicio** de Windows
2. Busca "Docker Desktop" y haz clic
3. Espera a que cargue completamente (icono de la ballena en la barra de tareas)

### 6️⃣ Levantar el Contenedor PostgreSQL

```bash
docker run --name postgres-flask \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=appflask \
  -p 5432:5432 \
  -d postgres
```

**Esto crea un contenedor con:**
- 👤 Usuario: `postgres`
- 🔐 Contraseña: `postgres`
- 📊 Base de datos: `appflask`
- 🔌 Puerto: `5432`

**Verificar que está corriendo:**

```bash
docker ps
```

Debes ver `postgres-flask` con estado **Up** ✅

> 💡 **Próximas veces:** El contenedor ya existe, solo arráncalo con:
> ```bash
> docker start postgres-flask
> ```

### 7️⃣ Crear las Tablas (Primera Vez)

```bash
flask db init
flask db migrate -m "Crear tabla inicial de usuarios"
flask db upgrade
```

**¿Qué hace cada comando?**
- `flask db init` → Inicializa la carpeta de migraciones
- `flask db migrate` → Detecta cambios en modelos y genera SQL
- `flask db upgrade` → Ejecuta las migraciones en PostgreSQL

---

## 🚀 Inicio Rápido

### Ejecutar el Servidor de Desarrollo

```bash
flask run
```

El servidor estará disponible en: **http://localhost:5000** 🎉

**Deberías ver algo como:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * WARNING in werkzeug: This is a development server.
 * Running on http://127.0.0.1:5000
```

---

## 📁 Estructura del Proyecto

```
API REST con Flask/
├── app.py                 # Punto de entrada de la aplicación
├── config.py              # Configuración global
├── models.py              # Modelos de datos (ORM)
├── routes.py              # Rutas de la API (endpoints)
├── Pipfile                # Dependencias del proyecto
├── Pipfile.lock           # Lock de versiones exactas
├── .env                   # Variables de entorno (NO subir a Git)
├── .gitignore             # Archivos ignorados por Git
├── README.md              # Este archivo 📄
└── migrations/            # Migraciones de base de datos
    ├── alembic.ini
    ├── env.py
    ├── script.py.mako
    └── versions/          # Historial de migraciones
        ├── 0b8c3f5e5332_añadir_campo_phone.py
        └── dfac8f3c1584_crear_tabla_users.py
```

---

## 📝 Endpoints

### 👥 Usuarios

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `GET` | `/api/users` | Obtener todos los usuarios |
| `GET` | `/api/users/<id>` | Obtener un usuario específico |
| `POST` | `/api/users` | Crear un nuevo usuario |
| `PUT` | `/api/users/<id>` | Actualizar un usuario |
| `DELETE` | `/api/users/<id>` | Eliminar un usuario |

### 📋 Ejemplo: Crear un Usuario

```bash
curl -X POST http://localhost:5000/api/users \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Juan Pérez",
    "email": "juan@example.com",
    "phone": "+34 666 123 456"
  }'
```

**Respuesta esperada:**
```json
{
  "id": 1,
  "name": "Juan Pérez",
  "email": "juan@example.com",
  "phone": "+34 666 123 456",
  "created_at": "2026-04-25T10:30:00"
}
```

---

## 🧪 Probar la API

### Opción 1: Postman (Recomendado)

1. Abre **Postman**
2. Crea una nueva solicitud `GET`
3. URL: `http://localhost:5000/api/users`
4. Haz clic en **Send**

### Opción 2: curl (Terminal)

```bash
# Obtener todos los usuarios
curl http://localhost:5000/api/users

# Crear un usuario
curl -X POST http://localhost:5000/api/users \
  -H "Content-Type: application/json" \
  -d '{"name":"Test","email":"test@test.com"}'
```

### Opción 3: Visual Studio Code

Usa la extensión **REST Client** y crea un archivo `test.rest`:

```
### Obtener usuarios
GET http://localhost:5000/api/users HTTP/1.1

### Crear usuario
POST http://localhost:5000/api/users HTTP/1.1
Content-Type: application/json

{
  "name": "Juan",
  "email": "juan@example.com",
  "phone": "+34 666 123 456"
}
```

---

## 🔧 Comandos Útiles

```bash
# Activar entorno virtual
pipenv shell

# Salir del entorno virtual
exit

# Ver dependencias instaladas
pipenv graph

# Instalar una nueva dependencia
pipenv install nombre-libreria

# Crear una nueva migración
flask db migrate -m "Descripción del cambio"

# Aplicar migraciones
flask db upgrade

# Revertir última migración
flask db downgrade

# Ver estado de Docker
docker ps

# Detener el contenedor
docker stop postgres-flask

# Borrar el contenedor (cuidado: borra los datos)
docker rm postgres-flask
```

---

## 📖 Documentación

Para más información sobre las tecnologías utilizadas:

- 📚 [Documentación Flask](https://flask.palletsprojects.com/)
- 🐍 [Documentación SQLAlchemy](https://docs.sqlalchemy.org/)
- 🗄️ [Documentación PostgreSQL](https://www.postgresql.org/docs/)
- 🐳 [Documentación Docker](https://docs.docker.com/)
- 📦 [Documentación Pipenv](https://pipenv.pypa.io/)

---

## ⚙️ Configuración de Desarrollo

### Variables de Entorno Importantes

```env
# Base de datos
DATABASE_URL=postgresql://usuario:contraseña@localhost:5432/nombre_bd

# Flask
FLASK_APP=app.py
FLASK_ENV=development  # cambiar a 'production' en deploy
DEBUG=True

# Seguridad
SECRET_KEY=cambiar-esto-por-algo-seguro-en-produccion
```

---

## 🚨 Solución de Problemas

### ❌ Error: "No module named 'flask'"

```bash
# Solución: Instalar dependencias
pipenv install

# Luego activar el entorno
pipenv shell
```

### ❌ Error: "connection refused" a PostgreSQL

```bash
# Verificar que Docker está corriendo
docker ps

# Si no aparece postgres-flask, iniciar el contenedor
docker start postgres-flask
```

### ❌ Error: "port 5432 already in use"

```bash
# Ver qué proceso está usando el puerto
netstat -ano | findstr :5432

# O usar otro puerto:
docker run --name postgres-flask -p 5433:5432 ... postgres
```

---

## 📝 Notas Importantes

- ⚠️ **Nunca** subas el archivo `.env` a Git (está en `.gitignore`)
- 🔐 Cambia `SECRET_KEY` en producción
- 📊 Haz backups de la base de datos regularmente
- 🐛 Para debugging, establece `FLASK_ENV=development`
- 💾 Las migraciones son tu historial de cambios en la BD

---

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama con tu feature (`git checkout -b feature/MiFeature`)
3. Commit tus cambios (`git commit -am 'Añado MiFeature'`)
4. Push a la rama (`git push origin feature/MiFeature`)
5. Abre un Pull Request

---

## 📄 Licencia

Este proyecto está bajo la licencia **MIT**. Ver archivo `LICENSE` para más detalles.

---

## 👨‍💻 Autor

**mkcodev** — [GitHub](https://github.com/mkcodev)

---

<div align="center">

### ⭐ Si te fue útil, ¡deja una estrella!

Made with ❤️ by mkcodev

</div>

---

## Arrancar el servidor

### 8. Correr Flask

```bash
flask run
```

El servidor queda disponible en `http://127.0.0.1:5000`

---

## Probar la API con Postman

Abre Postman, crea una nueva request y usa los siguientes endpoints:

### Listar usuarios
```
GET http://127.0.0.1:5000/api/users
```

### Crear usuario
```
POST http://127.0.0.1:5000/api/users
```
Body → raw → JSON:
```json
{
  "name": "Juan",
  "email": "juan@gmail.com",
  "password": "1234",
  "phone": "612345678",
  "direction": "Calle Mayor 10",
  "active": true
}
```

### Actualizar usuario
```
PUT http://127.0.0.1:5000/api/users/1
```
Body → raw → JSON (solo los campos que quieres cambiar):
```json
{
  "name": "Juan Editado"
}
```

### Eliminar usuario
```
DELETE http://127.0.0.1:5000/api/users/1
```
Sin body.

---

## Ver la base de datos con TablePlus

1. Abre TablePlus y haz clic en **"Create a new connection"**
2. Selecciona **PostgreSQL**
3. Rellena los datos:

| Campo | Valor |
|-------|-------|
| Host | `localhost` |
| Port | `5432` |
| User | `postgres` |
| Password | `postgres` |
| Database | `appflask` |

4. Pulsa **Test** — si aparece verde, pulsa **Connect**
5. Verás la tabla `users` con todos los registros

---

## Flujo completo resumido

```
1. docker start postgres-flask   ← arranca la BD
2. pipenv shell                  ← activa el entorno
3. flask run                     ← arranca el servidor
4. Postman / TablePlus           ← prueba y visualiza
```