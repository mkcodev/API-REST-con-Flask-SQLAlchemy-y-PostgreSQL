# =============================================================
# ARCHIVO 1 DE 4 — config.py
# Empieza leyendo este archivo. Es el más simple y es la base
# de todo. Aquí se configura la aplicación: le decimos a Flask
# cómo conectarse a la base de datos y otras opciones globales.
# =============================================================


# 1. "import os" nos da acceso a variables del sistema operativo.
#    El sistema operativo (Windows/Linux/Mac) guarda información
#    en "variables de entorno". Por ejemplo, dónde está instalado
#    Python, o en nuestro caso, la contraseña de la base de datos.
#    "os" es una librería que viene incluida en Python, no hay que instalarla.
import os

# 2. "dotenv" es una librería externa que instalamos con Pipenv.
#    Su función es leer el archivo ".env" que tenemos en la carpeta
#    del proyecto y cargar su contenido como variables de entorno.
#    Sin esto, os.getenv() no encontraría nada porque el archivo
#    .env no se carga automáticamente.
from dotenv import load_dotenv

# 3. Esta línea ejecuta la carga del archivo .env.
#    A partir de aquí, todo lo que hay en .env está disponible
#    para leerlo con os.getenv().
#    Si no llamamos a esto, las variables del .env no existen.
load_dotenv()

# 4. Una "clase" en Python es como una plantilla o un molde.
#    Aquí creamos la clase "Config" que agrupa toda la configuración
#    de la aplicación en un solo lugar organizado.
#    Flask sabe leer clases de configuración, por eso usamos este patrón.
class Config:

    # 5. Esta variable le dice a SQLAlchemy (nuestra librería de base de datos)
    #    dónde está la base de datos y cómo conectarse.
    #    El formato es: postgresql://usuario:contraseña@host:puerto/nombre_base_datos
    #    os.getenv('DATABASE_URL') busca la variable DATABASE_URL en el archivo .env
    #    que tiene el valor: postgresql://postgres:postgres@localhost:5432/appflask
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL')

    # 6. SQLAlchemy tiene un sistema que avisa cada vez que algo en la
    #    base de datos cambia. Eso consume memoria innecesariamente.
    #    Ponemos False para desactivarlo y que la app sea más eficiente.
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # 7. El modo DEBUG hace que Flask muestre errores detallados en el navegador
    #    y reinicie el servidor automáticamente cuando cambias el código.
    #    Muy útil mientras desarrollas. En producción (la app real con usuarios)
    #    esto debe ser False porque muestra información sensible del servidor.
    DEBUG = True

    # 8. La SECRET_KEY es una contraseña interna que Flask usa para firmar
    #    cookies y tokens de seguridad. Debe ser una cadena larga y aleatoria.
    #    Si alguien conoce tu SECRET_KEY puede falsificar sesiones de usuario.
    #    Por eso la guardamos en .env y no directamente en el código.
    SECRET_KEY = os.getenv('SECRET_KEY')