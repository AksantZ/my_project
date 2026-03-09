import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

'''


@app.post("/animals")
def create_animal(body: AnimalCreateSchema) -> AnimalSchema:
    return AnimalSchema(id=1, type=body.type, name=body.name)

@app.get("/animals/{id}")
def get_animal_by_id(id: int) -> AnimalSchema:
    return AnimalSchema( id=1, type='cat', name='Мурзик')

@app.get("/animals")
def get_all_animals(
    name: str | None = None, type: str | None = None
) -> list [AnimalSchema]:
    return [
        AnimalSchema(id=1, type='cat', name='Мурзик'),
        AnimalSchema(id=2, type='dog', name='Барсик'),
        AnimalSchema(id=3, type='dog', name='Шарик')
    ]
###########################
@app.delete("/animals/{id}")
def delete_animal_by_id(id: int) -> AnimalSchema:
    return None

@app.put("/animals/{id}")
def obnova_animal(id:int) -> AnimalSchema:
    return None
########################
if name == "main":
    uvicorn.run(app)
'''

from typing import Annotated

from pydantic import StringConstraints




@app.get("/animals")
def get_all_animals(
    name: Annotated[str, StringConstraints(max_length=30)] | None = None, type: str | None = None
) -> list[AnimalSchema]:
    return [
        AnimalSchema(id=1, type="cat", name="Мурзик"),
        AnimalSchema(id=2, type="cat", name="Барсик"),
        AnimalSchema(id=3, type="dog", name="Шарик"),
    ]


from annotated_types import Ge, Le, Lt, Gt

@app.get("/animals/{id}")
def get_animal_by_id(id: Annotated[int, Ge(1)]) -> AnimalSchema:
    return AnimalSchema(id=1, type="cat", name="Мурзик")

from fastapi import Depends
from pydantic import PositiveInt, NonNegativeInt, NegativeInt, NonPositiveInt

@app.get("/animals/{id}")
def get_animal_by_id(id: PositiveInt) -> AnimalSchema:
    return AnimalSchema(id=1, type="cat", name="Мурзик")


type AnimalName = Annotated[str, StringConstraints(min_length=1,max_length=100)]

class AnimalCreateSchema(BaseModel):
    type: Literal["cat"] | Literal["dog"]
    name: AnimalName

class AnimalSchema(BaseModel):
    id: int
    type: str
    name: AnimalName



   

from fastapi.security.http import HTTPBasic, HTTPBasicCredentials
from fastapi import Depends, FastAPI, HTTPException, status

BasicSchema = HTTPBasic()


class UserSchema(BaseModel):
    name: str
    login: str


def authenticate_user(
    credentials: Annotated[HTTPBasicCredentials | None, Depends(BasicSchema)],
) -> UserSchema | None:
    if credentials is None:
        return None

    if credentials.username != "admin" or credentials.password != "qwerty12":
        raise HTTPException(status.HTTP_401_UNAUTHORIZED)

    return UserSchema(name="Иван", login="admin")


@app.get("/users/me")
def get_me(user: Annotated[UserSchema, Depends(authenticate_user)]) -> UserSchema:
    return user