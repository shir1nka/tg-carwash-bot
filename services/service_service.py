"""
services/service_service.py — business logic for car wash services
"""
from repositories.service_repo import service_repo
from entities.models import Service

async def create_service_with_prices(name: str, prices: dict[str, float]) -> int:
    service_id = await service_repo.add(name)
    for v_type, price in prices.items():
        await service_repo.set_price(service_id, v_type, price)
    return service_id

async def update_service_price(service_id: int, vehicle_type: str, price: float) -> None:
    await service_repo.set_price(service_id, vehicle_type, price)
