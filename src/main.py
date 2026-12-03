from src.templates.controlles import create_trainee,get_all_trainees,get_trainee_by_id, update_trainee,delete_trainee

from src.models.model import TraineeModel, TraineeUpdateModel
from fastapi import FastAPI, HTTPException, status

#uvicorn src.main:app --reload
app = FastAPI(
    title="Gestion de datos de los aprendices",
    description="API simple con FastApi para consumir los datos de los aprendices",
    version="1.0.0",
    
)

@app.get("/")
async def root():
    return {"message": "Hello World"}

#REGISTRAR APRENDICES
@app.post(
    "/trainee/", response_description="Registrar un nuevo aprendiz",
    status_code=status.HTTP_201_CREATED,
)

def create_trainee_api(trainee: TraineeModel):
    #validar si ya existe el documento
    return create_trainee(trainee)

#OBTENER LA LISTA DE APRENDICES
@app.get(
    "/trainee/", response_description="Listar todos los aprendiz"
)
def get_all_trainee_api():
    return get_all_trainees()

#OBTENER UN APRENDIZ POR SU ID
@app.get(
    "/trainees/{id}", response_description="Obtener un aprendiz por su ID"
)
def get_trainee_by_id_api(id: str):
    trainee = get_trainee_by_id(id)
    if not trainee:
        raise HTTPException(status_code=404, detail="Aprendiz no encontrado")
    return trainee

#ACTUALIZAR DATOS DE UN APRENDIZ POR SU ID
@app.put(
    "/trainees/{id}", response_description="Actualizar datos de un aprendiz por su ID"
)
def update_trainee_api(id: str, trainee: TraineeUpdateModel):
    trainee_upd = update_trainee(id, trainee)
    if not trainee_upd:
        raise HTTPException(
            status_code=404, detail="Aprendiz no encontrado o sin datos a actualizar",
        )
    return trainee_upd

#Eliminar un aprendiz
@app.delete(
    "/trainees/{id}", response_description="Eliminar datos de un aprendiz"
)
def delete_trainee_api(id: str):
    delete_deleet = delete_trainee(id)
    if not delete_deleet:
        raise HTTPException(
            status_code=404, detail="Aprendiz o encontrado"
        )
    return {"mensaje": "Aprendiz eliminado"}