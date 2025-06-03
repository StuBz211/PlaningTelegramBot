import datetime

from sqlalchemy import Column, BigInteger, Integer, String, Boolean, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship


from app.db.base import Base


class User(Base):
    __tablename__ = "users"

    user_id = Column(BigInteger, primary_key=True, unique=True, autoincrement=False)
    username = Column(String(255), unique=True, nullable=False)
    first_name = Column(String(255), nullable=True)
    last_name = Column(String(255), nullable=True)
    timezone = Column(String(255), nullable=True)

    tasks = relationship('Task', back_populates='user')
    notes = relationship("Note", back_populates="user")

    def __repr__(self):
        return f'<User: {self.user_id}>'


class Note(Base):
    __tablename__ = "notes"

    pk = Column(Integer, primary_key=True, unique=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)

    user_id = Column(BigInteger, ForeignKey("users.user_id"))
    user = relationship("User", back_populates="notes")


class Task(Base):
    __tablename__ = "tasks"

    pk = Column(Integer, primary_key=True, unique=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)

    is_done = Column(Boolean, default=False)

    user_id = Column(BigInteger, ForeignKey("users.user_id"))
    user = relationship("User", back_populates="tasks")

    due_date = Column(DateTime, nullable=True, default=None)
    created_at = Column(DateTime, nullable=False, default=lambda: datetime.datetime.now(datetime.UTC))
    # TODO: Решить вопрос с хранением времени в UTC
