from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from app.schemas import category as cat_schemas
from app.models import category as cat_model
from app.models import transaction as txn_model


class CategoryNameAlreadyExists(Exception):
    pass

class CategoryNotFound(Exception):
    pass

class CategoryTypeChangeNotAllowed(Exception):
    pass

def create_category(db: Session, category_details: cat_schemas.CategoryCreate) -> cat_model.Category:
    new_category = cat_model.Category(**category_details.model_dump())
    db.add(new_category)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        if exc.orig.sqlstate == "23505":
            raise CategoryNameAlreadyExists(category_details.name) from exc
        raise        
    db.refresh(new_category)
    return new_category

def get_categories(db: Session) -> list[cat_model.Category]: 
    all_categories = db.scalars(select(cat_model.Category).order_by(cat_model.Category.id)).all()
    return list(all_categories)

def get_category(db: Session, category_id: int) -> cat_model.Category:    
    requested_category = db.get(cat_model.Category, category_id)
    if requested_category is None:
        raise CategoryNotFound(category_id)
    return requested_category

def update_category(db: Session, category_id: int, category_details: cat_schemas.CategoryUpdate) -> cat_model.Category:   
    requested_category = get_category(db, category_id)
    update_data = category_details.model_dump(exclude_unset=True)
    if  ("category_type" in update_data) and (update_data["category_type"] != requested_category.category_type):
        has_transactions = db.scalar(select(txn_model.Transaction.id).where(txn_model.Transaction.category_id == category_id).limit(1)) is not None
        if has_transactions:
            raise CategoryTypeChangeNotAllowed(category_details.category_type)
    for key, value in update_data.items():
        setattr(requested_category, key, value)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        if exc.orig.sqlstate == "23505":
            raise CategoryNameAlreadyExists(category_details.name) from exc
        raise
    db.refresh(requested_category)
    return requested_category


def delete_category(db: Session, category_id: int) -> None:        
    requested_category = get_category(db, category_id)
    try:
        db.delete(requested_category)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise
   


