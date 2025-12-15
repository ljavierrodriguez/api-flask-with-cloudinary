from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class Gallery(db.Model):
    __tablename__ = 'galleries'
    
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.String(200), default="")
    path_image = db.Column(db.String(200), nullable=False)
    public_id = db.Column(db.String(100), nullable=False)
    
    def serialize(self):
        return {
            "id": self.id,
            "description": self.description,
            "path_image": self.path_image,
            "public_id": self.public_id
        }
        
    def save(self):
        db.session.add(self)
        db.session.commit()
        
    def update(self):
        db.session.commit()
        
    def delete(self):
        db.session.delete(self)
        db.session.commit()