
from bson import ObjectId
from src.models.database import collection
from src.models.model import TraineeModel, TraineeUpdateModel


# AYUDANTE: ORGANIZAR LOS DATOS DE UN APRENDIZ
def helper_trainee(trainee) -> dict:
    return {
        "_id": str(trainee["_id"]),
        "document": str(trainee["document"]),
        "firstname": trainee["firstname"],
        "lastname": trainee["lastname"],
        "email": trainee["email"],
        "age": trainee["age"],
        "program": trainee["program"],
        "record_number": trainee["record_number"]
    }


# CREAR DATOS DE UN APRENDIZ
def create_trainee(trainee: TraineeModel):
    trainee_dict = trainee.model_dump()
    result = collection.insert_one(trainee_dict)
    new_trainee = collection.find_one({"_id": result.inserted_id})
    return helper_trainee(new_trainee)


# OBTENER TODOS LOS APRENDICES
def get_all_trainees():
    trainees = []
    for trainee in collection.find():
        trainees.append(helper_trainee(trainee))
    return trainees


# OBTENER DATOS DEL APRENDIZ POR ID
def get_trainee_by_id(id: str):
    if not ObjectId.is_valid(id):
        return None

    trainee = collection.find_one({"_id": ObjectId(id)})
    if trainee:
        return helper_trainee(trainee)
    return None


# ACTUALIZAR DATOS DEL APRENDIZ
def update_trainee(id: str, data: TraineeUpdateModel):
    if not ObjectId.is_valid(id):
        return None

    data_update = {
        k: v
        for k, v in data.model_dump().items()
        if v is not None
    }

    if data_update:
        collection.update_one(
            {"_id": ObjectId(id)},
            {"$set": data_update}
        )
        trainee_updated = collection.find_one({"_id": ObjectId(id)})

        if trainee_updated:
            return helper_trainee(trainee_updated)

    return None


# ELIMINAR DATOS DEL APRENDIZ
def delete_trainee(id: str):
    if not ObjectId.is_valid(id):
        return False

    trainee = collection.find_one({"_id": ObjectId(id)})

    if trainee:
        collection.delete_one({"_id": ObjectId(id)})
        return True

    return False
