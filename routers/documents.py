from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models, schemas

router = APIRouter()


# =========================
# 登録
# =========================
@router.post("/", response_model=schemas.Document)
def create_document(document: schemas.DocumentCreate, db: Session = Depends(get_db)):

    # カテゴリ存在チェック
    category = db.query(models.Category).filter(
        models.Category.id == document.category_id
    ).first()

    if category is None:
        raise HTTPException(
            status_code=400,
            detail="指定されたカテゴリは存在しません"
        )

    new_doc = models.Document(
        category_id=document.category_id,
        title=document.title,
        content=document.content
    )

    db.add(new_doc)
    db.commit()
    db.refresh(new_doc)

    return new_doc


# =========================
# 更新
# =========================
@router.put("/{document_id}", response_model=schemas.Document)
def update_document(document_id: int, document: schemas.DocumentCreate, db: Session = Depends(get_db)):

    # document存在チェック
    db_doc = db.query(models.Document).filter(
        models.Document.id == document_id
    ).first()

    if db_doc is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    # カテゴリ存在チェック
    category = db.query(models.Category).filter(
        models.Category.id == document.category_id
    ).first()

    if category is None:
        raise HTTPException(
            status_code=400,
            detail="指定されたカテゴリは存在しません"
        )

    db_doc.title = document.title
    db_doc.content = document.content
    db_doc.category_id = document.category_id

    db.commit()
    db.refresh(db_doc)

    return db_doc


# =========================
# 削除
# =========================
@router.delete("/{document_id}", response_model=dict)
def delete_document(document_id: int, db: Session = Depends(get_db)):

    doc = db.query(models.Document).filter(
        models.Document.id == document_id
    ).first()

    if doc is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    db.delete(doc)
    db.commit()

    return {"message": "Document deleted"}


# =========================
# カテゴリ検索
# =========================
@router.get("/category/{category_id}", response_model=list[schemas.Document])
def search_documents_by_category(category_id: int, db: Session = Depends(get_db)):

    # カテゴリ存在チェック
    category = db.query(models.Category).filter(
        models.Category.id == category_id
    ).first()

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    documents = db.query(models.Document).filter(
        models.Document.category_id == category_id
    ).all()

    return documents