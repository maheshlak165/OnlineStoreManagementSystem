from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

# client data
class CategoryRequest(BaseModel):
    category_name: str = Field(min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=500)

# API data
class CategoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    category_id: int
    category_name: str
    description: str | None
    created_date: datetime