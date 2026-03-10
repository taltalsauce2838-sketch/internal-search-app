from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


# =========================
# categories（カテゴリ）
# =========================
class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    # リレーション
    documents = relationship("Document", back_populates="category")


# =========================
# documents（ナレッジ）
# =========================
class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    category_id = Column(Integer, ForeignKey("categories.id"))
    title = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    # リレーション
    category = relationship("Category", back_populates="documents")


# =========================
# search_logs（検索ログ）
# =========================
class SearchLog(Base):
    __tablename__ = "search_logs"

    id = Column(Integer, primary_key=True, index=True)
    query = Column(Text, nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=True)
    result = Column(Integer, default=0)  # 0=成功, 1=失敗
    created_at = Column(DateTime, default=datetime.utcnow)

    category = relationship("Category")


# =========================
# users（ユーザー）
# =========================
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String(100), unique=True, index=True)
    user_name = Column(String(255))
    password = Column(String(255))
    user_role = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
