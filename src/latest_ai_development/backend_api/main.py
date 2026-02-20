from fastapi import FastAPI

from .schemas import HealthResponse, ItemCreate, ItemResponse
from .service import ItemService


app = FastAPI(title="Latest AI Development API", version="0.1.0")
service = ItemService()


@app.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    return HealthResponse()


@app.get("/items", response_model=list[ItemResponse])
def list_items() -> list[ItemResponse]:
    return service.list_items()


@app.post("/items", response_model=ItemResponse, status_code=201)
def create_item(payload: ItemCreate) -> ItemResponse:
    return service.create_item(payload)

