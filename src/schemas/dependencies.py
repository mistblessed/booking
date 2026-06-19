from fastapi import Depends, Query
from pydantic import BaseModel
from typing import Annotated

class PaginationParams(BaseModel):
    page: Annotated[int | None, Query(1, description='Номер страницы', ge=1)]
    per_page: Annotated[int | None, Query(3, description='Сколько данных на странице', lt=40, ge=1)]

PaginationDep = Annotated[PaginationParams, Depends()]