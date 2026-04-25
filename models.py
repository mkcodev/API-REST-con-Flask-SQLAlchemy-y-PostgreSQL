# =============================================================
# ARCHIVO 2 DE 4 — models.py
# Lee este archivo después de config.py.
# Aquí definimos cómo son nuestros datos: qué campos tiene un
# usuario, qué tipo de dato es cada campo, y qué operaciones
# podemos hacer con él (guardar, actualizar, borrar...).
# Un "modelo" es la representación en Python de una tabla SQL.
# =============================================================


# 9. SQLAlchemy es el ORM (Object Relational Mapper) que usamos.
#    Un ORM es una librería que nos permite hablar con la base de datos
#    usando Python en vez de escribir SQL a mano.
#    Sin ORM escribiríamos: "INSERT INTO users (name, email) VALUES ('Juan', '...')"
#    Con ORM escribimos: user.save() — mucho más limpio y seguro.
from flask_sqlalchemy import SQLAlchemy

# 10. werkzeug es una librería que viene incluida con Flask.
#     Importamos dos funciones para manejar contraseñas de forma segura:
#     - generate_password_hash: convierte "1234" en un hash ilegible
#     - check_password_hash: compara una contraseña con su hash sin desencriptarla
#     Esto evita guardar contraseñas en texto plano en la base de datos.
from werkzeug.security import generate_password_hash, check_password_hash

# 11. Creamos una instancia (un objeto) de SQLAlchemy.
#     "db" es el objeto que usaremos en todo el proyecto para hablar
#     con la base de datos. Por ahora está vacío — se conectará a Flask
#     más adelante en app.py con db.init_app(app).
db = SQLAlchemy()

# 12. Definimos la clase "Usuario" que hereda de "db.Model".
#     Heredar (el paréntesis con db.Model) significa que nuestra clase
#     toma todos los poderes de un modelo de SQLAlchemy: sabe crear
#     tablas, hacer consultas, guardar datos, etc.
#     Cada instancia de esta clase = una fila en la tabla de la base de datos.
class Usuario(db.Model):

    # 13. __tablename__ le dice a SQLAlchemy cómo se llama la tabla
    #     en PostgreSQL. Sin esto, SQLAlchemy usaría el nombre de la clase
    #     en minúsculas ("usuario"). Aquí elegimos llamarla "users".
    __tablename__ = 'users'

    # 14. Definimos las columnas de la tabla. Cada línea = una columna en SQL.
    #     db.Column() crea una columna con el tipo y restricciones que indiquemos.

    # 15. "id" es el identificador único de cada usuario.
    #     db.Integer = número entero (1, 2, 3...)
    #     primary_key=True = es la clave principal, no puede repetirse ni ser nulo.
    #     PostgreSQL lo autoincrementa: el primer usuario es 1, el segundo 2, etc.
    id = db.Column(db.Integer, primary_key=True)

    # 16. "name" guarda el nombre del usuario.
    #     db.String(100) = texto de máximo 100 caracteres.
    #     No tiene nullable=False, así que es opcional (puede estar vacío).
    name = db.Column(db.String(100))

    # 17. "email" guarda el correo electrónico.
    #     nullable=False = es obligatorio, no puede guardarse sin email.
    #     unique=True = no pueden existir dos usuarios con el mismo email.
    #     Si intentas guardar un email repetido, PostgreSQL lanzará un error.
    email = db.Column(db.String(120), nullable=False, unique=True)

    # 18. "password" guarda la contraseña ya hasheada (nunca en texto plano).
    #     String(256) porque el hash generado por werkzeug es un texto largo
    #     (más largo que la contraseña original).
    #     nullable=False = obligatorio, no se puede crear usuario sin contraseña.
    password = db.Column(db.String(256), nullable=False)

    # 19. "active" indica si el usuario está activo o dado de baja.
    #     db.Boolean() = solo puede ser True o False.
    #     default=True = si no se especifica, el usuario se crea activo por defecto.
    active = db.Column(db.Boolean(), default=True)

    # 20. "phone" guarda el teléfono del usuario.
    #     nullable=True = es opcional, puede no tener teléfono.
    phone = db.Column(db.String(20), nullable=True)

    # 21. "direction" guarda la dirección del usuario como texto.
    #     nullable=True = es opcional.
    direction = db.Column(db.String(200), nullable=True)

    # 22. "to_dict" es un método que convierte el objeto Usuario en un
    #     diccionario de Python (clave: valor).
    #     Necesitamos esto porque Flask no puede enviar objetos Python
    #     directamente como respuesta — primero hay que convertirlos a JSON.
    #     JSON es básicamente un diccionario de texto que entienden todos los lenguajes.
    #     IMPORTANTE: no incluimos "password" aquí a propósito — nunca
    #     enviamos la contraseña (ni hasheada) en las respuestas de la API.
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'active': self.active,
            'phone': self.phone,
            'direction': self.direction
        }

    # 23. "set_password" recibe la contraseña en texto plano ("1234")
    #     y la convierte en un hash antes de guardarla.
    #     Llamamos a este método en vez de asignar self.password directamente
    #     para asegurarnos de que NUNCA se guarda la contraseña original.
    def set_password(self, plain_password):
        self.password = generate_password_hash(plain_password)

    # 24. "check_password" compara la contraseña que escribe el usuario
    #     al hacer login con el hash guardado en la base de datos.
    #     Devuelve True si coinciden, False si no.
    #     No desencripta el hash — vuelve a hashear la contraseña y compara.
    def check_password(self, plain_password):
        return check_password_hash(self.password, plain_password)

    # 25. "save" añade este usuario a la base de datos por primera vez.
    #     db.session es como una "cesta de compra" de cambios pendientes.
    #     db.session.add(self) mete el usuario en la cesta.
    #     db.session.commit() ejecuta todos los cambios en PostgreSQL de golpe.
    #     Equivale en SQL a: INSERT INTO users (...) VALUES (...)
    def save(self):
        db.session.add(self)
        db.session.commit()

    # 26. "update" guarda los cambios de un usuario que ya existe.
    #     No necesita .add() porque el usuario ya está en la sesión de SQLAlchemy
    #     (lo trajimos de la base de datos con .query.get()).
    #     Solo hace commit para confirmar los cambios que ya modificamos.
    #     Equivale en SQL a: UPDATE users SET name=... WHERE id=...
    def update(self):
        db.session.commit()

    # 27. "delete" elimina este usuario de la base de datos.
    #     db.session.delete(self) marca el usuario para borrar.
    #     db.session.commit() ejecuta el borrado en PostgreSQL.
    #     Equivale en SQL a: DELETE FROM users WHERE id=...
    def delete(self):
        db.session.delete(self)
        db.session.commit()