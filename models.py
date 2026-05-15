from sqlalchemy import Integer, String, DateTime, Table, Column, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from datetime import datetime

class Base(DeclarativeBase):
    pass


tag_post_association = Table(
    'tag_post',
    Base.metadata,
    Column('post_id', Integer, ForeignKey('posts.id'), primary_key=True),
    Column('tag_id', Integer, ForeignKey('tags.id'), primary_key=True)
)


class Author(Base):
    __tablename__ = 'authors'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(length=50), index=True)
    bio: Mapped[str] = mapped_column(String(length=50), default='')
    
    #Post table bilan one to many bog'lanish
    posts: Mapped[list["Post"]] = relationship("Post", back_populates="author", cascade="all, delete-orphan")

    def __repr__(self):
        return f"Author: {self.name}"


class Post(Base):
    __tablename__ = 'posts'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(length=50), index=True)
    content: Mapped[str] = mapped_column(String(length=100))
    created_at: Mapped[DateTime] = mapped_column(DateTime, default=datetime.now())
    
    #Author table bilan relationship bog'lanish
    author_id: Mapped[int] = mapped_column(Integer, ForeignKey("authors.id"))
    author: Mapped["Author"] = relationship("Author", back_populates="posts")
    
    #Category table bilan relationship bog'lanish
    category_id: Mapped[int] = mapped_column(Integer, ForeignKey("categories.id"))
    category: Mapped["Category"] = relationship("Category", back_populates="posts")
    
    #Tag table bilan many to many bog'lanish
    tags: Mapped[list["Tag"]] = relationship("Tag", secondary=tag_post_association, back_populates="posts")
    
    def __repr__(self):
        return f"Post: {self.title}"


class Category(Base):
    __tablename__ = 'categories'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(length=50), index=True)
    
    #Post table bilan one to many bog'lanish
    posts: Mapped[list["Post"]] = relationship("Post", back_populates="category", cascade="all, delete-orphan")


class Tag(Base):
    __tablename__ = 'tags'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(length=50), index=True)
    
    #Post table bilan many to many bog'lanish
    posts: Mapped[list["Post"]] = relationship("Post", secondary=tag_post_association, back_populates="tags")