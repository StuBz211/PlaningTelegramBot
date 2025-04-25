from sqlalchemy import Column, BigInteger, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from app.db.base import Base


class User(Base):
    __tablename__ = "users"

    user_id = Column(BigInteger, primary_key=True, unique=True, autoincrement=False)
    tasks = relationship('Tasks', back_populates='user')


# class Note(Base):
#     __tablename__ = "notes"


class Tasks(Base):
    __tablename__ = "tasks"

    pk = Column(Integer, primary_key=True, unique=True, autoincrement=True)
    title = Column(String, nullable=False)
    is_done = Column(Boolean, default=False)

    user_id = Column(BigInteger, ForeignKey("users.user_id"))
    user = relationship("User", back_populates="tasks")
