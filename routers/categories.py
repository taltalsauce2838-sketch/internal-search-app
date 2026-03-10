from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models, schemas

router = APIRouter()

# =========================
# 一覧取得
# =========================
@router.get("/", response_model=list[schemas.Category])
def get_categories(db: Session = Depends(get_db)):
    categories = db.query(models.Category).all()
    return categories


# =========================
# 登録
# =========================
@router.post("/", response_model=schemas.Category)
def create_category(category: schemas.CategoryCreate, db: Session = Depends(get_db)):

    # 同名カテゴリチェック
    existing = db.query(models.Category).filter(
        models.Category.name == category.name
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="同じ名前のカテゴリが既に存在します"
        )

    new_category = models.Category(name=category.name)

    db.add(new_category)
    db.commit()
    db.refresh(new_category)

    return new_category


# =========================
# 更新
# =========================
@router.put("/{category_id}", response_model=schemas.Category)
def update_category(category_id: int, category: schemas.CategoryCreate, db: Session = Depends(get_db)):

    db_category = db.query(models.Category).filter(
        models.Category.id == category_id
    ).first()

    if db_category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    # 同名カテゴリチェック（自分以外）
    existing = db.query(models.Category).filter(
        models.Category.name == category.name,
        models.Category.id != category_id
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="同じ名前のカテゴリが既に存在します"
        )

    db_category.name = category.name

    db.commit()
    db.refresh(db_category)

    return db_category


# =========================
# 削除
# =========================
@router.delete("/{category_id}", response_model=schemas.Category)
def delete_category(category_id: int, db: Session = Depends(get_db)):

    category = db.query(models.Category).filter(
        models.Category.id == category_id
    ).first()

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    # このカテゴリを使用しているドキュメントがあるかチェック
    document_exists = db.query(models.Document).filter(
        models.Document.category_id == category_id
    ).first()

    if document_exists:
        raise HTTPException(
            status_code=400,
            detail="このカテゴリはドキュメントで使用されているため削除できません"
        )

    db.delete(category)
    db.commit()

    return {"message": "Category deleted"}