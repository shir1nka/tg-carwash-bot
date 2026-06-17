"""
repositories/order_repo.py — orders, junction table, and analytics
"""
from typing import Optional
from db.database import Database, db
from entities.models import Order, OrderService
from utils.helpers import now_str


def _row_to_order(row) -> Order:
    return Order(
        id=row["id"],
        shift_id=row["shift_id"],
        employee_id=row["employee_id"],
        client_name=row["client_name"],
        car_number=row["car_number"],
        vehicle_type=row["vehicle_type"],
        status=row["status"],
        payment_type=row["payment_type"],
        total_price=row["total_price"],
        created_at=row["created_at"],
        started_at=row["started_at"],
        completed_at=row["completed_at"],
        employee_name=row["employee_name"] if "employee_name" in row.keys() else None,
        photo_file_id=row["photo_file_id"] if "photo_file_id" in row.keys() else None,
    )


class OrderRepository:
    def __init__(self, database: Database | None = None):
        self.db = database or db

    async def create(
        self,
        shift_id: int,
        employee_id: int,
        client_name: Optional[str],
        car_number: Optional[str],
        vehicle_type: str,
        payment_type: str,
    ) -> int:
        return await self.db.lastrowid(
            """
            INSERT INTO orders (
                shift_id, employee_id, client_name, car_number, 
                vehicle_type, status, payment_type, total_price, created_at
            )
            VALUES (?, ?, ?, ?, ?, 'pending', ?, 0.0, ?)
            """,
            (
                shift_id,
                employee_id,
                client_name,
                car_number,
                vehicle_type,
                payment_type,
                now_str(),
            ),
        )

    async def add_service(
        self, order_id: int, service_id: int, price_at_time: float
    ) -> None:
        await self.db.execute(
            """
            INSERT INTO order_services (order_id, service_id, price_at_time)
            VALUES (?, ?, ?)
            """,
            (order_id, service_id, price_at_time),
        )
        # Update order total
        await self.db.execute(
            "UPDATE orders SET total_price = total_price + ? WHERE id = ?",
            (price_at_time, order_id),
        )

    async def get_by_id(self, order_id: int) -> Optional[Order]:
        row = await self.db.fetchone(
            """
            SELECT o.*, e.name as employee_name 
            FROM orders o
            JOIN employees e ON o.employee_id = e.id
            WHERE o.id = ?
            """,
            (order_id,),
        )
        if not row:
            return None
        order = _row_to_order(row)
        
        # Fetch services mapping
        srv_rows = await self.db.fetchall(
            """
            SELECT os.*, s.name as service_name
            FROM order_services os
            JOIN services s ON os.service_id = s.id
            WHERE os.order_id = ?
            """,
            (order_id,),
        )
        order.services = [
            OrderService(
                id=r["id"],
                order_id=r["order_id"],
                service_id=r["service_id"],
                price_at_time=r["price_at_time"],
                service_name=r["service_name"]
            )
            for r in srv_rows
        ]
        return order

    async def get_by_status(self, status: str) -> list[Order]:
        rows = await self.db.fetchall(
            """
            SELECT o.*, e.name as employee_name
            FROM orders o
            JOIN employees e ON o.employee_id = e.id
            WHERE o.status = ?
            ORDER BY o.id DESC
            """,
            (status,),
        )
        return [_row_to_order(r) for r in rows]
        
    async def get_by_employee(self, employee_id: int, status: Optional[str] = None) -> list[Order]:
        query = "SELECT * FROM orders WHERE employee_id = ?"
        params = [employee_id]
        if status:
            query += " AND status = ?"
            params.append(status)
        query += " ORDER BY id DESC"
        
        rows = await self.db.fetchall(query, tuple(params))
        return [_row_to_order(r) for r in rows]
        
    async def get_active_orders_count(self) -> int:
        """Get count of orders with status 'in_progress'"""
        result = await self.db.fetchone(
            "SELECT COUNT(*) as count FROM orders WHERE status = 'in_progress'",
            ()
        )
        return result["count"] if result else 0

    async def update_status(self, order_id: int, status: str) -> None:
        updates = {"status": status}
        if status == "in_progress":
            updates["started_at"] = now_str()
        elif status == "completed":
            updates["completed_at"] = now_str()
            
        set_clause = ", ".join([f"{k} = ?" for k in updates.keys()])
        params = tuple(updates.values()) + (order_id,)
        
        await self.db.execute(f"UPDATE orders SET {set_clause} WHERE id = ?", params)

    async def update_total_price(self, order_id: int, total_price: int) -> None:
        """Update order total price (used for applying discounts)."""
        await self.db.execute(
            "UPDATE orders SET total_price = ? WHERE id = ?",
            (total_price, order_id),
        )

    async def save_photo(self, order_id: int, photo_file_id: str) -> None:
        """Save completion photo file_id to order"""
        await self.db.execute(
            "UPDATE orders SET photo_file_id = ? WHERE id = ?",
            (photo_file_id, order_id)
        )

    async def get_shift_orders(self, shift_id: int) -> list[Order]:
        rows = await self.db.fetchall(
            """
            SELECT o.*, e.name as employee_name
            FROM orders o
            JOIN employees e ON o.employee_id = e.id
            WHERE o.shift_id = ?
            ORDER BY o.id DESC
            """,
            (shift_id,)
        )
        return [_row_to_order(r) for r in rows]

    async def get_in_progress_orders(self) -> list[Order]:
        """Get orders with status 'in_progress'"""
        rows = await self.db.fetchall(
            """
            SELECT o.*, e.name as employee_name
            FROM orders o
            JOIN employees e ON o.employee_id = e.id
            WHERE o.status = 'in_progress'
            ORDER BY o.id DESC
            """
        )
        return [_row_to_order(r) for r in rows]

    async def get_all(self) -> list[Order]:
        """Get all orders"""
        rows = await self.db.fetchall(
            """
            SELECT o.*, e.name as employee_name
            FROM orders o
            JOIN employees e ON o.employee_id = e.id
            ORDER BY o.id DESC
            """
        )
        return [_row_to_order(r) for r in rows]

    async def update_field(self, order_id: int, field: str, value) -> None:
        """Update a single field on an order."""
        allowed = {"car_number", "client_name", "employee_id", "vehicle_type"}
        if field not in allowed:
            raise ValueError(f"Field '{field}' is not allowed for update")
        await self.db.execute(
            f"UPDATE orders SET {field} = ? WHERE id = ?",
            (value, order_id),
        )

    async def replace_services(
        self, order_id: int, service_ids: list[int],
        prices: dict[str, float], vehicle_type: str,
    ) -> None:
        """Replace all services on an order and recalculate total_price."""
        await self.db.execute(
            "DELETE FROM order_services WHERE order_id = ?", (order_id,)
        )
        total = 0.0
        for sid in service_ids:
            price = prices.get(sid, 0.0) or 0.0
            await self.db.execute(
                "INSERT INTO order_services (order_id, service_id, price_at_time) VALUES (?, ?, ?)",
                (order_id, sid, price),
            )
            total += price
        await self.db.execute(
            "UPDATE orders SET total_price = ? WHERE id = ?",
            (total, order_id),
        )

    async def add_service_to_order(self, order_id: int, service_id: int, price: float) -> None:
        """Add a single service to an existing order and update total."""
        await self.db.execute(
            "INSERT INTO order_services (order_id, service_id, price_at_time) VALUES (?, ?, ?)",
            (order_id, service_id, price),
        )
        await self.db.execute(
            "UPDATE orders SET total_price = total_price + ? WHERE id = ?",
            (price, order_id),
        )

    async def remove_service_from_order(self, order_id: int, service_id: int) -> None:
        """Remove a single service from an existing order and update total."""
        row = await self.db.fetchone(
            "SELECT price_at_time FROM order_services WHERE order_id = ? AND service_id = ?",
            (order_id, service_id),
        )
        if row:
            await self.db.execute(
            "DELETE FROM order_services WHERE order_id = ? AND service_id = ?",
            (order_id, service_id),
        )
            await self.db.execute(
                "UPDATE orders SET total_price = MAX(0, total_price - ?) WHERE id = ?",
                (row["price_at_time"], order_id),
            )

    async def recalc_total(self, order_id: int) -> None:
        """Recalculate total_price from order_services."""
        row = await self.db.fetchone(
            "SELECT COALESCE(SUM(price_at_time), 0) as total FROM order_services WHERE order_id = ?",
            (order_id,),
        )
        total = float(row["total"]) if row else 0.0
        await self.db.execute(
            "UPDATE orders SET total_price = ? WHERE id = ?",
            (total, order_id),
        )


order_repo = OrderRepository()
