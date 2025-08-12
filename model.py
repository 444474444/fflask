from db import db 

class user(db.Model):
    __tablename__="users"
    
    id=db.Column(db.Integer, primary_key=True)
    name=db.column(db.String(100), nullable=False)
    email=db.Column(db.String(100), unique=True,nullable=False)
    boards=db.relationship("Board", back_populates='authot',lazy="dynamic")

class Board(db.Model):
    __tablename__="boards"

    id=db.Column(db.Integer, primary_key=True)
    title=db.column(db,String(100),nullable=False)
    content=db.Column(db.string(300))
    user_id=db.Column(db.Integer,db.ForeignKey("users.id"),nullable=False)
    author=db.relationship('User', back_populates="boards")