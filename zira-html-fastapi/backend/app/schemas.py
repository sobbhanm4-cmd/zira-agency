from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class ServiceBase(BaseModel):
    title: str
    slug: str
    short_description: str
    description: str
    icon: str = "sparkles"
    order: int = 0


class ServiceCreate(ServiceBase):
    pass


class ServiceOut(ServiceBase, ORMModel):
    id: int


class PackageBase(BaseModel):
    name: str
    tagline: str
    description: str
    price: int = Field(ge=0)
    features: list[str]
    popular: bool = False
    order: int = 0


class PackageCreate(PackageBase):
    pass


class PackageOut(PackageBase, ORMModel):
    id: int


class ProjectBase(BaseModel):
    title: str
    slug: str
    category: str
    client_type: str
    summary: str
    image: str
    metrics: list[dict]
    featured: bool = False
    order: int = 0


class ProjectCreate(ProjectBase):
    pass


class ProjectOut(ProjectBase, ORMModel):
    id: int


class PostBase(BaseModel):
    title: str
    slug: str
    excerpt: str
    content: str
    category: str
    image: str
    author: str = "Zira Team"
    published_at: datetime | None = None
    reading_time: int = 6
    featured: bool = False


class PostCreate(PostBase):
    pass


class PostOut(PostBase, ORMModel):
    id: int
    published_at: datetime


class StatOut(ORMModel):
    id: int
    label: str
    value: str
    detail: str
    icon: str
    order: int


class LeadCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    company: str | None = Field(default=None, max_length=180)
    budget: str | None = Field(default=None, max_length=80)
    message: str = Field(min_length=10, max_length=3000)


class LeadOut(LeadCreate, ORMModel):
    id: int
    status: str
    created_at: datetime


class NewsletterCreate(BaseModel):
    email: EmailStr


class NewsletterOut(ORMModel):
    id: int
    email: EmailStr
    active: bool
    created_at: datetime


class Message(BaseModel):
    message: str
