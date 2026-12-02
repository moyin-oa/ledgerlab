from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Annotated
from app.database import get_db
from app.schemas import category as cat_schemas
from app.services import category as cat_services


router = APIRouter(
    prefix="/categories",
    tags=["Categories"],
)

DBSession = Annotated[Session, Depends(get_db)]

@router.get("", response_model=list[cat_schemas.CategoryResponse])
def read_categories(db: DBSession):
    return cat_services.get_categories(db)

@router.get("/{category_id}", response_model=cat_schemas.CategoryResponse)
def read_category(db: DBSession, category_id: int):
    try:
        return cat_services.get_category(db, category_id)
    except cat_services.CategoryNotFound:
        raise HTTPException(status_code=404, detail="Category not found")

@router.post("", response_model=cat_schemas.CategoryResponse, status_code=201)
def create_category(db: DBSession, category_details: cat_schemas.CategoryCreate):
    try:
        return cat_services.create_category(db, category_details)
    except cat_services.CategoryNameAlreadyExists:
        raise HTTPException(status_code=409, detail="An category with this name already exists")


@router.patch("/{category_id}", response_model=cat_schemas.CategoryResponse)
def update_category(db: DBSession, category_id: int, category_details: cat_schemas.CategoryUpdate):
    try:
        return cat_services.update_category(db, category_id, category_details)
    except cat_services.CategoryNotFound:
        raise HTTPException(status_code=404, detail="Category not found")
    except cat_services.CategoryNameAlreadyExists:
        raise HTTPException(status_code=409, detail="A category with this name already exists")
    except cat_services.CategoryTypeChangeNotAllowed:
        raise HTTPException(status_code=409, detail="Cannot change the type of a category with associated transactions.")
    

@router.delete("/{category_id}", status_code=204)
def delete_category(db: DBSession, category_id: int):
    try:
        cat_services.delete_category(db, category_id)
    except cat_services.CategoryNotFound:
        raise HTTPException(status_code=404, detail="Category not found")

