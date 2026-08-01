from typing import TypeVar

from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..config import get_settings
from ..database import get_db
from ..models import Lead, Package, Post, Project, Service
from ..schemas import (
    LeadOut,
    Message,
    PackageCreate,
    PackageOut,
    PostCreate,
    PostOut,
    ProjectCreate,
    ProjectOut,
    ServiceCreate,
    ServiceOut,
)

router = APIRouter(prefix="/api/admin", tags=["Admin"])
settings = get_settings()
ModelT = TypeVar("ModelT")


def require_admin(x_admin_key: str = Header(default="")) -> None:
    if not settings.admin_api_key or x_admin_key != settings.admin_api_key:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid admin key")


def get_or_404(db: Session, model, item_id: int):
    item = db.get(model, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


def update_record(item, payload):
    for key, value in payload.model_dump().items():
        setattr(item, key, value)
    return item


@router.get("/leads", response_model=list[LeadOut], dependencies=[Depends(require_admin)])
def list_leads(db: Session = Depends(get_db)):
    return db.scalars(select(Lead).order_by(Lead.created_at.desc())).all()


@router.post("/services", response_model=ServiceOut, dependencies=[Depends(require_admin)])
def create_service(payload: ServiceCreate, db: Session = Depends(get_db)):
    item = Service(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.put("/services/{item_id}", response_model=ServiceOut, dependencies=[Depends(require_admin)])
def update_service(item_id: int, payload: ServiceCreate, db: Session = Depends(get_db)):
    item = update_record(get_or_404(db, Service, item_id), payload)
    db.commit()
    db.refresh(item)
    return item


@router.delete("/services/{item_id}", response_model=Message, dependencies=[Depends(require_admin)])
def delete_service(item_id: int, db: Session = Depends(get_db)):
    db.delete(get_or_404(db, Service, item_id))
    db.commit()
    return Message(message="Service deleted")


@router.post("/packages", response_model=PackageOut, dependencies=[Depends(require_admin)])
def create_package(payload: PackageCreate, db: Session = Depends(get_db)):
    item = Package(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.put("/packages/{item_id}", response_model=PackageOut, dependencies=[Depends(require_admin)])
def update_package(item_id: int, payload: PackageCreate, db: Session = Depends(get_db)):
    item = update_record(get_or_404(db, Package, item_id), payload)
    db.commit()
    db.refresh(item)
    return item


@router.delete("/packages/{item_id}", response_model=Message, dependencies=[Depends(require_admin)])
def delete_package(item_id: int, db: Session = Depends(get_db)):
    db.delete(get_or_404(db, Package, item_id))
    db.commit()
    return Message(message="Package deleted")


@router.post("/projects", response_model=ProjectOut, dependencies=[Depends(require_admin)])
def create_project(payload: ProjectCreate, db: Session = Depends(get_db)):
    item = Project(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.put("/projects/{item_id}", response_model=ProjectOut, dependencies=[Depends(require_admin)])
def update_project(item_id: int, payload: ProjectCreate, db: Session = Depends(get_db)):
    item = update_record(get_or_404(db, Project, item_id), payload)
    db.commit()
    db.refresh(item)
    return item


@router.delete("/projects/{item_id}", response_model=Message, dependencies=[Depends(require_admin)])
def delete_project(item_id: int, db: Session = Depends(get_db)):
    db.delete(get_or_404(db, Project, item_id))
    db.commit()
    return Message(message="Project deleted")


@router.post("/posts", response_model=PostOut, dependencies=[Depends(require_admin)])
def create_post(payload: PostCreate, db: Session = Depends(get_db)):
    data = payload.model_dump(exclude_none=True)
    item = Post(**data)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.put("/posts/{item_id}", response_model=PostOut, dependencies=[Depends(require_admin)])
def update_post(item_id: int, payload: PostCreate, db: Session = Depends(get_db)):
    item = get_or_404(db, Post, item_id)
    for key, value in payload.model_dump(exclude_none=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.delete("/posts/{item_id}", response_model=Message, dependencies=[Depends(require_admin)])
def delete_post(item_id: int, db: Session = Depends(get_db)):
    db.delete(get_or_404(db, Post, item_id))
    db.commit()
    return Message(message="Post deleted")
