# T1 PyFastAPI

API REST desarrollada con FastAPI para gestionar información de aprendices, almacenada en MongoDB Atlas.

## API desplegada

https://t1-pyfastapi-02yu.onrender.com/

## Descripción

Este proyecto permite registrar, consultar, actualizar y eliminar datos de aprendices a través de endpoints HTTP. La API está construida con Python y FastAPI, y usa MongoDB como base de datos NoSQL.

## Tecnologías

- Python 3.12
- FastAPI
- Uvicorn
- Pydantic
- PyMongo
- MongoDB Atlas

## Estructura del proyecto

```text
.
├── .env
├── requirements.txt
├── src/
│   ├── main.py
│   ├── models/
│   │   ├── database.py
│   │   └── model.py
│   ├── templates/
│   │   └── controlles.py
│   └── views/
│       └── Views.py
├── test/
│   └── test_main.py
└── README.md
```

## Requisitos

- Python 3.12 o superior
- pip
- Acceso a una base de datos MongoDB (local o MongoDB Atlas)

## Instalación

1. Clona el repositorio:

```bash
git clone https://github.com/angieet17/t1_pyfastapi.git
cd t1_pyfastapi
```

2. Crea un entorno virtual:

```bash
python -m venv venv
source venv/bin/activate
```

3. Instala las dependencias:

```bash
pip install -r requirements.txt
```

## Configuración de variables de entorno

El proyecto usa un archivo `.env` para la configuración de la base de datos. Si tu proyecto usa una conexión distinta, asegúrate de completar la variable correspondiente antes de iniciar la API.

Ejemplo:

```env
MONGO_URL=mongodb+srv://<usuario>:<password>@<cluster>.mongodb.net/<database>?retryWrites=true&w=majority
```

> No compartas credenciales reales en el repositorio ni en el README.

## Ejecución

Inicia la aplicación con:

```bash
uvicorn src.main:app --reload
```

La API quedará disponible por defecto en:

```text
http://127.0.0.1:8000
```

También puedes consultar la documentación interactiva en:

```text
http://127.0.0.1:8000/docs
```

## Endpoints

### Ruta raíz

- `GET /`  
  Devuelve un mensaje de bienvenida.

### Aprendices

- `POST /trainee/`  
  Registra un nuevo aprendiz.

- `GET /trainee/`  
  Obtiene la lista de aprendices.

- `GET /trainees/{id}`  
  Obtiene un aprendiz por su ID.

- `PUT /trainees/{id}`  
  Actualiza los datos de un aprendiz por su ID.

- `DELETE /trainees/{id}`  
  Elimina un aprendiz por su ID.

## Modelo de datos

El modelo principal de aprendiz incluye los siguientes campos:

```json
{
  "document": "123456789",
  "firstname": "Ana",
  "lastname": "García",
  "email": "ana@example.com",
  "age": 20,
  "program": "Desarrollo de software",
  "record_number": 101
}
```

## Base de datos

La conexión se define en `src/models/database.py` y apunta a la colección `trainee` dentro de la base de datos `dataap`.

## Pruebas

El proyecto incluye pruebas básicas en la carpeta `test/`.

Para ejecutarlas:

```bash
pytest
```

## Contribución

Si deseas contribuir al proyecto:

1. Haz un fork del repositorio.
2. Crea una rama para tu cambio.
3. Realiza tus modificaciones.
4. Envía un pull request con una descripción clara.

## Licencia

Este proyecto no especifica una licencia explícita en el repositorio por lo que se recomienda consultar con el propietario antes de usarlo en producción o compartirlo públicamente.
