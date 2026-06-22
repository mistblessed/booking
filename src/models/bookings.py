from sqlalchemy.ext.hybrid import hybrid_property
from datetime import date, datetime
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import ForeignKey, String, func
from src.database import Base

class BookingsORM(Base):
    __tablename__ = 'bookings'

    id: Mapped[int] = mapped_column(primary_key=True)
    users_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    rooms_id: Mapped[int] = mapped_column(ForeignKey('rooms.id'))
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    date_from: Mapped[date] = mapped_column()
    date_to: Mapped[date] = mapped_column()
    price: Mapped[int]  = mapped_column()


    @hybrid_property
    def total_cost(self) -> int:
        return self.price * (self.date_to - self.date_from).days
