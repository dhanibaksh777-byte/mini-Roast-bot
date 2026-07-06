from pydantic import BaseModel

class RoastRequest(BaseModel):
    query : str

class RoastResponse(BaseModel):
    roast : str



