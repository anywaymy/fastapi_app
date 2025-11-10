from fastapi import FastAPI, HTTPException, Query
from typing import Optional
from schemas import DogCreate, DogUpdate
import uvicorn


app = FastAPI()

# Я сущности представил в виде собак

# Хранилище данных
dogs = [
    {"id": 1, "name": "Альфред", "breed": "овчарка"},
    {"id": 2, "name": "Лорд", "breed": "дворняжка"}
]


# Получить список всех собак
@app.get("/dogs/", summary="Получить список собак", tags=["Собаки 🐕"])
# Создал поиск по ключевым словам и ограничение видимых элементов
def list_dogs(
    limit: int = Query(10, description="Максимальное количество возвращаемых элементов"),
    search: Optional[str] = Query(None, description="Ключевое слово для поиска по имени или породе")
):
    result = dogs
    if search:
        result = [
            dog for dog in result
            if search.lower() in dog["name"].lower() or search.lower() in dog["breed"].lower()
        ]
    return result[:limit]


# Получить одну собаку по ID
@app.get("/dogs/{dog_id}", summary="Получить одну собаку по ID", tags=["Собаки 🐕"])
def get_dog(dog_id: int):
    for dog in dogs:
        if dog["id"] == dog_id:
            return dog
    raise HTTPException(status_code=404, detail="Собака не найдена")


# Создать новую собаку
@app.post("/dogs/", status_code=201, summary="Создать новую собаку", tags=["Собаки 🐕"])
def create_dog(dog: DogCreate):
    dogs.append({
        "id": len(dogs) + 1,
        'name': dog.name,
        "breed": dog.breed
    })

    return {"success": True, "message": "Собака успешно добавлена"}


# Обновить собаку
@app.put("/dogs/{dog_id}", summary="Обновить собаку", tags=["Собаки 🐕"])
def update_dog(dog_id: int, update: DogUpdate):
    for index, dog in enumerate(dogs):
        if dog["id"] == dog_id:
            update_data = update.dict(exclude_unset=True)
            dogs[index] = {**dog, **update_data}
            return dogs[index]
    raise HTTPException(status_code=404, detail="Собака не найдена")


# Удалить собаку
@app.delete("/dogs/{dog_id}", status_code=204, summary="Удалить собаку", tags=["Собаки 🐕"])
def delete_dog(dog_id: int):
    for index, dog in enumerate(dogs):
        if dog["id"] == dog_id:
            removed_dog = dogs.pop(index)
            return removed_dog
    raise HTTPException(status_code=404, detail="Собака не найдена")


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)