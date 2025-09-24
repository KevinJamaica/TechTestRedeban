import uuid

from sqlmodel import Field, SQLModel


# Shared properties
class Param(SQLModel):
    name: str = Field(min_length=1, max_length=255)
    value: str | None = Field(default=None, max_length=255)
    

# Properties to receive via API on creation
class ParamCreate(Param):
    name: str = Field(min_length=1, max_length=255)
    value: str | None = Field(default=None, max_length=255)

