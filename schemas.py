from sqlalchemy import Column, String
from database import Base

class UserSchema(Base):
   __tablename__ = "users"

   username = Column(String, primary_key=True, index=True)
   password = Column(String, nullable=False)

   model_dump = lambda self: {"username": self.username, "password": self.password}