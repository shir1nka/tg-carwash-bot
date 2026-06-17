"""
repositories/service_repo.py — services & prices per vehicle type
"""
from typing import Optional
from db.database import db
from entities.models import Service, ServicePrice


def _build_service(row, price_rows) -> Service:
    prices = {p["vehicle_type"]: p["price"] for p in price_rows}
    return Service(
        id=row["id"],
        name=row["name"],
        is_active=bool(row["is_active"]),
        prices=prices,
    )


class ServiceRepository:

    async def add(self, name: str) -> int:
        return await db.lastrowid(
            "INSERT INTO services (name, is_active) VALUES (?, 1)", (name,)
        )

    async def set_price(self, service_id: int, vehicle_type: str, price: float) -> None:
        await db.execute(
            """
            INSERT INTO service_prices (service_id, vehicle_type, price)
            VALUES (?, ?, ?)
            ON CONFLICT(service_id, vehicle_type) DO UPDATE SET price = excluded.price
            """,
            (service_id, vehicle_type, price),
        )

    async def get_by_id(self, service_id: int) -> Optional[Service]:
        row = await db.fetchone(
            "SELECT * FROM services WHERE id = ?", (service_id,)
        )
        if not row:
            return None
        price_rows = await db.fetchall(
            "SELECT * FROM service_prices WHERE service_id = ?", (service_id,)
        )
        return _build_service(row, price_rows)

    async def get_all_active(self) -> list[Service]:
        rows = await db.fetchall("SELECT * FROM services WHERE is_active = 1 ORDER BY name")
        result = []
        for row in rows:
            price_rows = await db.fetchall(
                "SELECT * FROM service_prices WHERE service_id = ?", (row["id"],)
            )
            result.append(_build_service(row, price_rows))
        return result

    async def update_name(self, service_id: int, name: str) -> None:
        await db.execute("UPDATE services SET name = ? WHERE id = ?", (name, service_id))

    async def deactivate(self, service_id: int) -> None:
        await db.execute("UPDATE services SET is_active = 0 WHERE id = ?", (service_id,))

    async def get_price(self, service_id: int, vehicle_type: str) -> float:
        row = await db.fetchone(
            "SELECT price FROM service_prices WHERE service_id = ? AND vehicle_type = ?",
            (service_id, vehicle_type),
        )
        return row["price"] if row else 0.0


service_repo = ServiceRepository()
