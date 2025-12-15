import os
import cloudinary
import cloudinary.uploader
from flask import Flask, request, jsonify
from flask_migrate import Migrate
from flask_cors import CORS
from models import db, Gallery
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

cloudinary.config(
    cloud_name=os.getenv('CLOUDINARY_CLOUD_NAME'),
    api_key=os.getenv('CLOUDINARY_API_KEY'),
    api_secret=os.getenv('CLOUDINARY_API_SECRET'),
    secure=True
)

app.config['DEBUG'] = True
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URI')

db.init_app(app)
Migrate(app, db)
CORS(app)

@app.route('/')
def main():
    return jsonify({
        "status": "Server running successfully"
    }), 200
    
@app.route('/gallery', methods=['GET'])
def gallery():
    
    gallery = Gallery.query.all()
    gallery = [item.serialize() for item in gallery]
    
    return jsonify({
        "gallery": gallery
    }), 200
    

@app.route('/gallery/upload', methods=['POST'])
def upload_image():
    
    description = request.form.get('description')
    
    if 'image' not in request.files:
        return jsonify({ "error": "no se envio ninguna imagen"}), 400
    
    image = request.files['image']
    
    try:
        result = cloudinary.uploader.upload(image, folder="latamft6")
        
        item = Gallery()
        item.description = description
        item.path_image = result['secure_url']
        item.public_id = result['public_id']
        item.save()
        
        return jsonify({ "status": "success", "message": "Imagen cargada con exito"}), 200
    
    except Exception as e:
        return jsonify({ "error": str(e)}), 500
    
    
@app.route('/gallery/<int:id>/delete', methods=['DELETE'])
def delete_image(id):
    
    try:
        
        item = Gallery.query.get(id)
        
        if not item:
            return jsonify({ "error": "Imagen no ha sido encontrada"}), 404
        
        cloudinary.uploader.destroy(item.public_id)
        item.delete()
        
        return jsonify({ "status": "success", "message": "Imagen ha sido eliminada"}), 200
    
    except Exception as e:
        return jsonify({ "error": str(e)}), 500

    
if __name__ == '__main__':
    app.run()