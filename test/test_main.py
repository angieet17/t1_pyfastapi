
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
from urllib.parse import quote_plus

# Credenciales de MongoDB Atlas
USUARIO = "angiejohana8614_db_user"
CONTRASENA = quote_plus("@HhbC9TC6f$KHka")

# URI de conexión
MONGO_URI = (
    f"mongodb+srv://{USUARIO}:{CONTRASENA}"
    "@cluster0.cjy8drz.mongodb.net/?appName=Cluster0"
)

# Crear el cliente y establecer un tiempo límite de 5 segundos
client = MongoClient(
    MONGO_URI,
    serverSelectionTimeoutMS=3000
)
#CREAR LA BASE DE DATOS Y LA COLECCIÓN
db = client.amb703
collection = db.mesa

#CREAR EL MODELO DE DATOS PARA LA COLLECION
nueva_mesa = {
    "name": "Rick Sanchez",
    "status": "Alive",
    "species": "Human",
    "gender": "Male"
}
#INSERTAR EL MODELO DE DATOS EN LA COLECCIÓN
collection.insert_one(nueva_mesa)
print("Documento insertado en la colección 'mesa'.")
try:
    # Comprobar la conexión con MongoDB Atlas
    client.server_info()  # Esto lanzará una excepción si no se puede conectar
    client.admin.command("ping")
    print("Conexión exitosa a MongoDB")

except (ConnectionFailure, ServerSelectionTimeoutError) as e:
    print(f"Error de conexión a MongoDB: {e}")

finally:
    # Cerrar la conexión
    client.close()

