
from pydantic import BaseModel, ConfigDict


class TaskCreate(BaseModel):

    name: str
    description: str | None = None


class TaskResponse(BaseModel):

    id: int
    name: str
    description: str | None = None
    status: str

    model_config = ConfigDict(from_attributes=True)


class TaskUpdate(BaseModel):

    name: str | None = None
    description: str | None = None
    status: str | None = None
