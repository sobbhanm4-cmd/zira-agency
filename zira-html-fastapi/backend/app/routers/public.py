from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Lead, NewsletterSubscriber, Package, Post, Project, Service, Stat
from ..schemas import (
    LeadCreate,
    LeadOut,
    Message,
    NewsletterCreate,
    NewsletterOut,
    PackageOut,
    PostOut,
    ProjectOut,
    ServiceOut,
    StatOut,
)

router = APIRouter(prefix="/api", tags=["Public"])


@router.get("/services", response_model=list[ServiceOut])
def list_services(db: Session = Depends(get_db)):
    return db.scalars(select(Service).order_by(Service.order, Service.id)).all()


@router.get("/packages", response_model=list[PackageOut])
def list_packages(db: Session = Depends(get_db)):
    return db.scalars(select(Package).order_by(Package.order, Package.id)).all()


@router.get("/projects", response_model=list[ProjectOut])
def list_projects(
    category: str | None = Query(default=None),
    featured: bool | None = Query(default=None),
    db: Session = Depends(get_db),
):
    query = select(Project)
    if category and category.lower() != "all projects":
        query = query.where(Project.category == category)
    if featured is not None:
        query = query.where(Project.featured == featured)
    return db.scalars(query.order_by(Project.order, Project.id)).all()


@router.get("/projects/{slug}", response_model=ProjectOut)
def get_project(slug: str, db: Session = Depends(get_db)):
    project = db.scalar(select(Project).where(Project.slug == slug))
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@router.get("/posts", response_model=list[PostOut])
def list_posts(
    category: str | None = Query(default=None),
    featured: bool | None = Query(default=None),
    db: Session = Depends(get_db),
):
    query = select(Post)
    if category and category.lower() != "all topics":
        query = query.where(Post.category == category)
    if featured is not None:
        query = query.where(Post.featured == featured)
    return db.scalars(query.order_by(Post.published_at.desc())).all()


@router.get("/posts/{slug}", response_model=PostOut)
def get_post(slug: str, db: Session = Depends(get_db)):
    post = db.scalar(select(Post).where(Post.slug == slug))
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return post


@router.get("/stats", response_model=list[StatOut])
def list_stats(db: Session = Depends(get_db)):
    return db.scalars(select(Stat).order_by(Stat.order, Stat.id)).all()


@router.post("/leads", response_model=LeadOut, status_code=status.HTTP_201_CREATED)
def create_lead(payload: LeadCreate, db: Session = Depends(get_db)):
    lead = Lead(**payload.model_dump())
    db.add(lead)
    db.commit()
    db.refresh(lead)
    return lead


@router.post("/newsletter", response_model=NewsletterOut, status_code=status.HTTP_201_CREATED)
def subscribe(payload: NewsletterCreate, db: Session = Depends(get_db)):
    existing = db.scalar(select(NewsletterSubscriber).where(NewsletterSubscriber.email == payload.email))
    if existing:
        if not existing.active:
            existing.active = True
            db.commit()
            db.refresh(existing)
        return existing

    subscriber = NewsletterSubscriber(email=payload.email)
    db.add(subscriber)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=409, detail="This email is already subscribed") from exc
    db.refresh(subscriber)
    return subscriber


@router.get("/message", response_model=Message)
def message():
    return Message(message="Zira API is ready")
