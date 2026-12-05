from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import database, tables, schemas, auth

app = FastAPI()

database.base.metadata.create_all(bind=database.engine)

def get_db():
    db= database.sessionLocal()
    try:
        yield db
    finally:
        db.close()






@app.get("/")
def home():
    return "connected"



@app.post("/login")
def login(form_data: auth.OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(tables.User).filter(tables.User.username == form_data.username).first()

    if not user or not auth.verify_password(form_data.password, user.password):
        raise HTTPException(
            status_code=400,
            detail="Invalid username or password"
        )
    access_token = auth.create_token({"sub":form_data.username})

    return {
        "access_token":access_token,
        "token_type":"bearer"
    }





#sign up page
@app.post("/signup")
def signup(username: str, password: str, db: Session = Depends(get_db)):
    user = tables.User(
        username = username, 
        password = auth.hash_password(password)
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return f"new user created"







@app.post("/create_blog")
def create_blog(title: str, content: str, db: Session = Depends(get_db), user: Session = Depends(auth.verify_token)):
    blog = tables.Blog(
        title = title,
        content = content
    )

    db.add(blog)
    db.commit()
    db.refresh(blog)

    return "new blog added"



@app.get("/get_all_blogs")
def get_all_blogs(db: Session = Depends(get_db)):
    blogs = db.query(tables.Blog).all()
    return blogs



@app.get("/get_blog_by_id")
def get_blog_by_id(id: int, db: Session = Depends(get_db)):
    blog = db.query(tables.Blog).filter(tables.Blog.id == id).first()
    
    if not blog:
        raise HTTPException(
            status_code= 404,
            detail= "incorrect blog id"
        )

    return blog




@app.put("/update_blog")
def update_blog(id: int, new_title: str, new_content: str, db: Session = Depends(get_db)):
    blog = db.query(tables.Blog).filter(tables.Blog.id == id).first()

    if not blog:
        raise HTTPException(
        status_code= 404,
        detail= "incorrect blog id"
    )

    blog.title = new_title
    blog.content = new_content

    db.commit()
    db.refresh(blog)
    return "blog updated"




@app.delete("/delete_blog")
def delete_blog(id: int, db: Session = Depends(get_db)):
    blog = db.query(tables.Blog).filter(tables.Blog.id == id).first()

    if not blog:
        raise HTTPException(
        status_code= 404,
        detail= "incorrect blog id"
    )

    db.delete(blog)
    db.commit()
    return "blog deleted"
