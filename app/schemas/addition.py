from pydantic import BaseModel, Field


class AdditionRequest(BaseModel):
    a: float = Field(strict=True, allow_inf_nan=False)
    b: float = Field(strict=True, allow_inf_nan=False)


class AdditionResponse(BaseModel):
    result: float
