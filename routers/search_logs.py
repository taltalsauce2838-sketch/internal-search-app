from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
import models, schemas

router = APIRouter()


@router.post("/")
def create_search_log(log: schemas.SearchLogCreate, db: Session = Depends(get_db)):

    new_log = models.SearchLog(
        query=log.query,
        category_id=log.category_id,
        result=log.result
    )

    db.add(new_log)
    db.commit()
    db.refresh(new_log)

    return new_log