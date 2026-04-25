# =============================================================
# ARCHIVO 4 DE 4 — routes.py
# Lee este archivo el último.
# Aquí están los endpoints de la API: las "ventanillas" a las
# que Postman (o cualquier cliente) hace peticiones.
# Cada función recibe una petición, hace algo con la base de
# datos y devuelve una respuesta JSON.
# =============================================================


# 42. Importamos herramientas de Flask:
#     - Blueprint: permite agrupar rutas en un módulo separado de app.py
#     - jsonify: convierte diccionarios Python en respuestas JSON
#     - request: objeto que contiene todo lo que nos manda el cliente
#       (el body en JSON, parámetros de URL, headers, etc.)
from flask import Blueprint, jsonify, request

# 43. Importamos el modelo Usuario de models.py (archivo 2).
#     Lo necesitamos para hacer consultas a la base de datos:
#     buscar usuarios, crearlos, actualizarlos, borrarlos.
from models import Usuario

# 44. Creamos el Blueprint llamado 'api'.
#     Un Blueprint es como una mini-aplicación Flask que agrupa rutas.
#     Lo registramos en app.py con app.register_blueprint(api, url_prefix='/api')
#     así que todas las rutas aquí definidas tendrán el prefijo /api.
api = Blueprint('api', __name__)


# =============================================================
# ENDPOINT 1: Listar todos los usuarios
# Método: GET
# URL completa: GET http://localhost:5000/api/users
# =============================================================

# 45. El decorador @api.route define la URL y el método HTTP aceptado.
#     methods=['GET'] significa que solo responde a peticiones GET.
#     GET se usa para LEER datos, no modifica nada en la base de datos.
@api.route('/users', methods=['GET'])
def list_users():

    # 46. Usuario.query.all() hace esta consulta en PostgreSQL:
    #     SELECT * FROM users;
    #     Devuelve una lista de objetos Usuario: [<Usuario 1>, <Usuario 2>, ...]
    users = Usuario.query.all()

    # 47. No podemos enviar objetos Python como respuesta JSON directamente.
    #     Esta línea recorre la lista y llama a .to_dict() en cada usuario,
    #     convirtiéndolos en diccionarios: [{"id": 1, "name": "Juan"}, ...]
    #     Es una "list comprehension", forma compacta de Python para transformar listas.
    users = [user.to_dict() for user in users]

    # 48. jsonify() envuelve el diccionario en una respuesta HTTP con
    #     el header Content-Type: application/json.
    #     El 200 indica que todo fue bien (OK).
    return jsonify({"users": users}), 200


# =============================================================
# ENDPOINT 2: Crear un usuario nuevo
# Método: POST
# URL completa: POST http://localhost:5000/api/users
# Body (JSON): { "name": "...", "email": "...", "password": "..." }
# =============================================================

# 49. POST se usa para CREAR datos nuevos.
#     La URL es la misma que GET /users, pero el método es diferente.
#     Flask sabe cuál función llamar según el método HTTP de la petición.
@api.route('/users', methods=['POST'])
def add_user():

    # 50. request.json contiene el body JSON que mandó el cliente (Postman).
    #     .get('name', "") intenta leer la clave 'name' del JSON.
    #     Si no existe, devuelve "" como valor por defecto (segundo parámetro).
    #     Así no crashea si el cliente no manda algún campo opcional.
    name = request.json.get('name', "")
    email = request.json.get('email', "")
    password = request.json.get('password', "")
    active = request.json.get('active', True)   # por defecto True si no se manda
    phone = request.json.get('phone', None)     # por defecto None si no se manda

    # 51. Validaciones: comprobamos que los campos obligatorios estén presentes.
    #     "if not email" es True cuando email es "" (cadena vacía) o None.
    #     Devolvemos un error 400 (Bad Request) — fue culpa del cliente, no del servidor.
    if not email:
        return jsonify({"error": "Email is required"}), 400
    if not password:
        return jsonify({"error": "Password is required"}), 400

    # 52. Comprobamos que el email no esté ya registrado.
    #     filter_by(email=email) genera: SELECT * FROM users WHERE email = '...'
    #     .first() devuelve el primer resultado o None si no encuentra nada.
    #     Si encuentra algo, el email ya existe y devolvemos error 400.
    if Usuario.query.filter_by(email=email).first():
        return jsonify({"error": "Email already in use"}), 400

    # 53. El campo "active" puede llegar como boolean (true/false en JSON)
    #     o como texto ("true"/"false"). Manejamos los dos casos:
    #     - isinstance(active, bool) comprueba si ya es un booleano de Python
    #     - si no, lo convertimos: "true" → True, cualquier otra cosa → False
    if isinstance(active, bool):
        isActive = active
    else:
        isActive = str(active).lower() == 'true'

    # 54. Creamos un objeto Usuario en memoria con los datos recibidos.
    #     Aún no está en la base de datos, solo existe en Python.
    #     Nota: no pasamos password aquí porque lo hasheamos en el siguiente paso.
    user = Usuario(name=name, email=email, active=isActive, phone=phone)

    # 55. Hasheamos la contraseña antes de guardar.
    #     set_password() convierte "1234" en el hash largo que viste en TablePlus.
    #     Siempre hay que hacer esto ANTES de .save().
    user.set_password(password)

    # 56. Guardamos el usuario en PostgreSQL.
    #     Esto ejecuta: INSERT INTO users (name, email, password, active, phone) VALUES (...)
    user.save()

    # 57. Respondemos con el usuario creado (sin la password) y código 201.
    #     201 significa "Created" — algo fue creado correctamente.
    #     Es más específico que 200 y es la convención correcta para POST.
    return jsonify({"status": "User created successfully", "user": user.to_dict()}), 201


# =============================================================
# ENDPOINT 3: Actualizar un usuario existente
# Método: PUT
# URL completa: PUT http://localhost:5000/api/users/1
# Body (JSON): { "name": "..." }  ← solo los campos que quieres cambiar
# =============================================================

# 58. <int:id> es un parámetro dinámico en la URL.
#     "int:" indica que debe ser un número entero.
#     Flask extrae ese número de la URL y lo pasa como parámetro "id" a la función.
#     Ejemplo: PUT /api/users/3 → id = 3
@api.route('/users/<int:id>', methods=['PUT'])
def edit_user(id):

    # 59. Buscamos el usuario por su ID en la base de datos.
    #     .query.get(id) genera: SELECT * FROM users WHERE id = <id> LIMIT 1
    #     Si no existe ningún usuario con ese ID, devuelve None.
    user = Usuario.query.get(id)

    # 60. Si no se encontró el usuario, devolvemos error 404 (Not Found).
    #     Es la convención: cuando algo no existe, se responde con 404.
    if not user:
        return jsonify({"error": "User not found"}), 404

    # 61. request.json contiene todos los campos que mandó el cliente.
    #     Guardamos el diccionario completo en "data" para consultarlo varias veces.
    data = request.json

    # 62. Solo actualizamos los campos que el cliente manda.
    #     "'name' in data" comprueba si la clave 'name' existe en el JSON recibido.
    #     Así el cliente puede mandar solo lo que quiere cambiar, sin tocar el resto.
    if 'name' in data:
        user.name = data['name']

    # 63. Si quiere cambiar el email, verificamos que no esté ya en uso por otro usuario.
    #     existing.id != id asegura que no estamos comparando el usuario consigo mismo
    #     (si el email no cambia, encontraría su propio registro y daría error).
    if 'email' in data:
        existing = Usuario.query.filter_by(email=data['email']).first()
        if existing and existing.id != id:
            return jsonify({"error": "Email already in use"}), 400
        user.email = data['email']

    # 64. Si quiere cambiar la contraseña, la hasheamos igual que al crear.
    if 'password' in data:
        user.set_password(data['password'])

    # 65. Si quiere cambiar el estado activo/inactivo, manejamos boolean y string.
    if 'active' in data:
        active = data['active']
        if isinstance(active, bool):
            user.active = active
        else:
            user.active = str(active).lower() == 'true'

    # 66. Guardamos los cambios en PostgreSQL.
    #     update() solo hace commit porque el objeto ya estaba en la sesión de SQLAlchemy.
    #     Genera: UPDATE users SET name=..., email=... WHERE id=...
    user.update()

    # 67. Respondemos con el usuario actualizado y código 200 (OK).
    return jsonify({"status": "User updated successfully", "user": user.to_dict()}), 200


# =============================================================
# ENDPOINT 4: Eliminar un usuario
# Método: DELETE
# URL completa: DELETE http://localhost:5000/api/users/1
# No necesita body
# =============================================================

# 68. DELETE se usa para BORRAR datos.
#     <int:id> funciona igual que en PUT: Flask extrae el ID de la URL.
@api.route('/users/<int:id>', methods=['DELETE'])
def delete_user(id):

    # 69. Buscamos el usuario por ID. Si no existe, devolvemos 404.
    user = Usuario.query.get(id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    # 70. Eliminamos el usuario de la base de datos.
    #     delete() hace: DELETE FROM users WHERE id = <id>
    user.delete()

    # 71. Respondemos confirmando que se eliminó correctamente.
    #     No devolvemos el usuario porque ya no existe.
    return jsonify({"status": "User deleted successfully"}), 200