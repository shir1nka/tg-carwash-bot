"""
entities/models.py — typed dataclasses (DTOs) for all domain objects.

These are plain Python objects that travel between repository ↔ service ↔ handler.
No DB logic lives here.
"""
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Employee:
    id: int
    telegram_id: int
    name: str
    is_active: bool
    total_orders: int
    total_revenue: float
    avg_duration_min: float
    created_at: str


@dataclass
class CarType:
    id: int
    slug: str
    name_ru: str
    name_uz: str
    icon: str
    is_builtin: bool
    sort_order: int
    is_active: bool


@dataclass
class Service:
    id: int
    name: str
    is_active: bool
    prices: dict = field(default_factory=dict)


@dataclass
class ServicePrice:
    id: int
    service_id: int
    vehicle_type: str
    price: float


@dataclass
class Shift:
    id: int
    opened_at: str
    closed_at: Optional[str]
    total_cash: float
    total_card: float
    total_transfer: float
    is_open: bool


@dataclass
class Order:
    id: int
    shift_id: Optional[int]
    employee_id: int
    client_name: Optional[str]
    car_number: Optional[str]
    vehicle_type: str
    status: str
    payment_type: str
    total_price: float
    created_at: str
    started_at: Optional[str]
    completed_at: Optional[str]
    # Joined fields (populated on demand)
    employee_name: Optional[str] = None
    services: list = field(default_factory=list)
    # Photo of completed work
    photo_file_id: Optional[str] = None


@dataclass
class OrderService:
    id: int
    order_id: int
    service_id: int
    price_at_time: float
    service_name: Optional[str] = None


@dataclass
class Customer:
    id: int
    name: Optional[str]
    car_number: Optional[str]
    visit_count: int
    last_visit: Optional[str]


@dataclass
class Session:
    telegram_id: int
    role: str
    language: str
    expires_at: str
    last_activity: str
    display_name: Optional[str] = None
