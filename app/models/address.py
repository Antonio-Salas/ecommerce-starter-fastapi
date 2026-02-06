from sqlmodel import SQLModel, Field


class Address(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    phone: str
    line1: str
    line2: str
    city: str
    state: str
    zip: str
    country: str
    is_default: bool

    user_id: int | None = Field(default=None, foreign_key="user.id")
