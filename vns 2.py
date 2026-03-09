from typing import Annotated

from pydantic import StringConstraints


@app.get("/animals")
def get_all_animals(
    name: Annotated[str, StringConstraints(max_length=30)] | None = None,
    type: str | None = None,
) -> list[AnimalSchema]:
    return [
        AnimalSchema(id=1, type="cat", name="Мурзик"),
        AnimalSchema(id=2, type="cat", name="Барсик"),
        AnimalSchema(id=3, type="dog", name="Шарик"),
    ]