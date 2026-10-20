
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
from urllib.parse import quote_plus

USUARIO = "angiejohana8614_db_user"
CONTRASENA = quote_plus("@HhbC9TC6f$KHka")

MONGO_URI = (
    f"mongodb+srv://{USUARIO}:{CONTRASENA}"
    "@cluster0.cjy8drz.mongodb.net/"
    "?retryWrites=true&w=majority&appName=Cluster0"
)

client = MongoClient(
    MONGO_URI,
    serverSelectionTimeoutMS=5000
)

db = client["dataap"]
collection = db["trainee"]

try:
    client.admin.command("ping")
    print("Conexión exitosa a MongoDB")
except (ConnectionFailure, ServerSelectionTimeoutError) as e:
    print(f"Error al conectar a MongoDB: {e}")
