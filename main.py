from datetime import date
from uuid import UUID, uuid4

from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator


class ItemRequest(BaseModel):
    nome: str = Field(max_length=25)
    valor: float
    data: date

    @field_validator("data")
    @classmethod
    def date_must_not_be_in_the_future(cls, value: date) -> date:
        if value > date.today():
            raise ValueError("data must be on or before the current date")
        return value


class ItemResponse(BaseModel):
    nome: str
    valor: float
    data: date
    id: UUID


app = FastAPI()


@app.post("/items", response_model=ItemResponse)
async def create_item(item: ItemRequest) -> ItemResponse:
    return ItemResponse(
        nome=item.nome,
        valor=item.valor,
        data=item.data,
        id=uuid4(),
    )
