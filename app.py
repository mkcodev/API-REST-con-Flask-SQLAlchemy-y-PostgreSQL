# =============================================================
# ARCHIVO 3 DE 4 — app.py
# Lee este archivo después de models.py.
# Este es el punto de entrada de la aplicación. Aquí se crea
# Flask, se conectan todas las piezas del proyecto entre sí
# y se arranca el servidor.
# Cuando ejecutas "flask run", Python empieza aquí.
# =============================================================


# 28. Importamos la clase Config que definimos en config.py (archivo 1).
#     Así tenemos acceso a toda la configuración: la URL de la base
#     de datos, el SECRET_KEY, el modo DEBUG, etc.
from config import Config

# 29. Importamos las herramientas principales de Flask:
#     - Flask: la clase que crea la aplicación web
#     - jsonify: convierte diccionarios de Python en respuestas JSON
from flask import Flask, jsonify

# 30. Flask-Migrate es una librería que gestiona los cambios en la
#     base de datos a lo largo del tiempo (migraciones).
#     Cuando añades un campo nuevo al modelo, Migrate genera el SQL
#     necesario para añadir esa columna en PostgreSQL sin borrar datos.
#     Es la que habilita los comandos: flask db migrate, flask db upgrade...
from flask_migrate import Migrate

# 31. Flask-CORS resuelve el problema de CORS (Cross-Origin Resource Sharing).
#     Por seguridad, los navegadores bloquean peticiones entre dominios distintos.
#     Por ejemplo, si tu frontend está en localhost:3000 y tu API en localhost:5000,
#     el navegador bloquearía las peticiones sin CORS.
#     CORS(app) permite que cualquier origen pueda hacer peticiones a tu API.
from flask_cors import CORS

# 32. Importamos "db" de models.py — el objeto SQLAlchemy que creamos en el paso 11.
#     Lo necesitamos aquí para conectarlo a Flask con db.init_app(app).
from models import db

# 33. Importamos el Blueprint "api" de routes.py (archivo 4).
#     Un Blueprint es un grupo de rutas (endpoints) que se pueden
#     registrar en la app. Separa la lógica de rutas del archivo principal.
from routes import api

# 34. Creamos la aplicación Flask. Este es el objeto central del proyecto.
#     __name__ le dice a Flask en qué archivo está para poder encontrar
#     recursos relativos (plantillas, archivos estáticos, etc.).
app = Flask(__name__)

# 35. Cargamos la configuración desde la clase Config.
#     Esto aplica todas las variables: DATABASE_URI, SECRET_KEY, DEBUG...
#     A partir de aquí Flask sabe cómo conectarse a la base de datos.
app.config.from_object(Config)

# 36. Activamos CORS en toda la aplicación.
#     Ahora cualquier cliente (un frontend en React, Postman, una app móvil)
#     puede hacer peticiones a nuestra API sin que el navegador las bloquee.
CORS(app)

# 37. Conectamos SQLAlchemy ("db") con nuestra aplicación Flask.
#     Hasta este punto, "db" existía pero no sabía nada de Flask ni de
#     la base de datos. Con init_app() le pasamos toda la configuración
#     (especialmente la DATABASE_URI) y queda listo para usarse.
db.init_app(app)

# 38. Conectamos Flask-Migrate con la app y con SQLAlchemy.
#     A partir de aquí están disponibles los comandos:
#     - flask db init    → inicializa la carpeta migrations/
#     - flask db migrate → detecta cambios en models.py y genera el script SQL
#     - flask db upgrade → ejecuta el script y actualiza la base de datos
#     - flask db downgrade → deshace la última migración
Migrate(app, db)

# 39. Registramos el Blueprint "api" en la aplicación.
#     url_prefix='/api' significa que todas las rutas del Blueprint
#     tendrán el prefijo /api. Por ejemplo:
#     - /users en routes.py se convierte en /api/users
#     - /users/<id> se convierte en /api/users/<id>
#     Esto es buena práctica para versionar APIs en el futuro (/api/v2/...).
app.register_blueprint(api, url_prefix='/api')

# 40. Definimos una ruta simple en la raíz del servidor (/).
#     El decorador @app.route('/') le dice a Flask que cuando alguien
#     visite http://localhost:5000/ ejecute la función "main".
#     Sirve como health check: si responde, el servidor está vivo.
@app.route('/')
def main():
    # jsonify convierte el diccionario Python en una respuesta JSON válida.
    # El 200 es el código HTTP que significa "todo OK".
    return jsonify({"status": "Hello World!"}), 200

# 41. Esta condición comprueba si estamos ejecutando este archivo directamente
#     (con "python app.py") en vez de importarlo desde otro archivo.
#     __name__ vale '__main__' solo cuando ejecutas el archivo directamente.
#     app.run() arranca el servidor de desarrollo de Flask.
#     Nota: con "flask run" esta parte no se ejecuta, Flask lo gestiona solo.
if __name__ == '__main__':
    app.run()