from  pydantic import BaseModel

#Pet
class Category(BaseModel):
    id: int
    name: str
class Tag(BaseModel):
    id: int
    name: str

class Pet(BaseModel):
    id: int
    category: Category
    name: str
    photoUrls: list[str]
    tags:list[Tag]
    status: str