from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, ConfigDict, EmailStr, Field, AfterValidator


# client data
class CustomerRequest(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    email: Annotated[EmailStr, AfterValidator(str.lower)] = Field(max_length=150)
    contact_number: str = Field(pattern = r"^07(?:0|1|2|4|5|6|7|8)[0-9]{7}$")
    delivery_address: str = Field(min_length=5, max_length=255)



# API data
class CustomerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    customer_id: int
    full_name: str
    email: str
    contact_number: str
    delivery_address: str
    created_date: datetime