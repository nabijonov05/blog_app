from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, joinedload
from models import Author, Post, Category, Tag, Base

DATABASE_URL = 'sqlite:///database.db'
DATA_ECHO = True

engine = create_engine(DATABASE_URL, echo=DATA_ECHO)

# Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

SessionLocal = sessionmaker(bind=engine)
session = SessionLocal()

try:

    authors = session.query(Author).all()

    for author in authors:
        for post in author.posts:
            print(f"{author} - {author.posts}")

    
    result = session.query(Author).options(joinedload(Author.posts)).all()

    for item in result:
        print(f"{item} - {item.posts}\n")



    # for i in range(100):
    #     author = Author(name = f"username{i}",
    #                     bio = f"username's {i} bio"
    #                     )
    
    #     session.add(author)
    #     session.commit()


    # for i in range(10):

    #     category = Category(name = f"category {i}")

    #     post = Post(title = f"Post{i}",
    #                 content = f"Content{i}",
    #                 author = author,
    #                 category =category
    #                 )
        
    #     session.add_all([post, category])
    #     session.commit()

    # tag1 = Tag(name = "#tenologiya")
    # tag2 = Tag(name = "#SQLAlchemy")
    # tag3 = Tag(name = "#FastAPI")

    # post.tags.append(tag1)
    # post.tags.append(tag2)
    # post.tags.append(tag3)

    # session.add_all([tag1, tag2, tag3])
    # session.commit()


except Exception as error:
    session.rollback()
    print(f"Nimadir xato ketdi: {error}")

finally:
    session.close()