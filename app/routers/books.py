from typing import Literal
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func

from ..database import get_db
from ..models import Book, User
from ..schemas import BookCreate, BookOut, BookUpdate
from ..deps import get_current_user, require_role

router = APIRouter(prefix="/libros", tags=["libros"])

@router.get(
    "/",
    response_model=list[BookOut],
    summary="Listar libros",
    description="Lista libros con filtros opcionales: 'search' (título), 'skip', 'limit' y 'order' (asc/desc).",
)
def list_books(
    search: str | None = Query(default=None, description="Búsqueda por título"),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=100),
    order: Literal["asc", "desc"] = Query(default="desc"),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    q = db.query(Book)
    if search:
        q = q.filter(func.lower(Book.title).like(f"%{search.lower()}%"))
    q = q.order_by(Book.created_at.asc() if order == "asc" else Book.created_at.desc())
    return q.offset(skip).limit(limit).all()

@router.get("/{book_id}", response_model=BookOut, summary="Obtener un libro")
def get_book(book_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return book

@router.post("/", response_model=BookOut, status_code=201, summary="Crear libro")
def create_book(payload: BookCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    book = Book(**payload.model_dump(), owner_id=user.id)
    db.add(book)
    db.commit()
    db.refresh(book)
    return book

@router.put("/{book_id}", response_model=BookOut, summary="Actualizar libro")
def update_book(book_id: int, payload: BookUpdate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(book, k, v)
    db.commit()
    db.refresh(book)
    return book

@router.delete("/{book_id}", status_code=204, summary="Eliminar libro (solo admin)")
def delete_book(book_id: int, db: Session = Depends(get_db), admin: User = Depends(require_role("admin"))):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    db.delete(book)
    db.commit()
    return
