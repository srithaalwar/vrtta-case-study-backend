from pydantic import BaseModel, Field, validator
from typing import List, Optional

class ScoreRequest(BaseModel):
    product_name: str = Field(..., min_length=1)
    materials: List[str] = Field(default_factory=list)
    weight_grams: float = Field(..., gt=0)
    transport: str
    packaging: str
    gwp: float = Field(..., ge=0)
    cost: float = Field(..., ge=0)
    circularity: float = Field(..., ge=0, le=100)

    @validator("transport")
    def validate_transport(cls, v):
        if v.lower() not in ["air", "sea", "road", "rail"]:
            raise ValueError("transport must be one of: air, sea, road, rail")
        return v
