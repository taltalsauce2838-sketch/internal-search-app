from pydantic import BaseModel
from datetime import datetime 


# =========================
# Category
# =========================

class CategoryBase(BaseModel):
    name: str


class CategoryCreate(CategoryBase):
    pass


class Category(CategoryBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# =========================
# Document
# =========================

class DocumentBase(BaseModel):
    category_id: int
    title: str
    content: str


class DocumentCreate(DocumentBase):
    pass


class Document(DocumentBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# =========================
# SearchLog
# =========================

class SearchLogBase(BaseModel):
    query: str
    category_id: int | None = None
    result: int


class SearchLogCreate(SearchLogBase):
    pass


class SearchLog(SearchLogBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True