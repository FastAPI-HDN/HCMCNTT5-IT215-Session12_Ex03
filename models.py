# thiết lập các kiểu dữ liệu orm khởi tạo từ Base
from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class ShipmentModel(Base):
    __tablename__ = "shipments"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    tracking_code: Mapped[str] = mapped_column(String(50), unique=True)
    receiver_name: Mapped[str] = mapped_column(String(255))
    delivery_address: Mapped[str] = mapped_column(String(255))