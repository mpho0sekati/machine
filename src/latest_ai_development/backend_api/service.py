from typing import Dict

from .schemas import ItemCreate, ItemResponse


class ItemService:
    """In-memory store for starter API behavior."""

    def __init__(self) -> None:
        self._items: Dict[int, ItemResponse] = {}
        self._next_id = 1

    def list_items(self) -> list[ItemResponse]:
        return list(self._items.values())

    def create_item(self, payload: ItemCreate) -> ItemResponse:
        item = ItemResponse(id=self._next_id, **payload.model_dump())
        self._items[self._next_id] = item
        self._next_id += 1
        return item

