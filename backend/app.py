print("step 1 - starting")
from flask import Flask
print("step 2 - flask imported")
from flask_cors import CORS
print("step 3 - cors imported")
from config import Config
print("step 4 - config imported")
from database import init_db
print("step 5 - database imported")
from routes import bp
print("step 6 - routes imported")

def create_app():
    app = Flask(__name__)
    print("step 7 - app created")
    app.config.from_object(Config)
    print("step 8 - config loaded")
    CORS(app)
    print("step 9 - cors done")
    init_db(app)
    print("step 10 - db initialized")
    app.register_blueprint(bp, url_prefix="/api")
    print("step 11 - blueprint registered")
    return app

if __name__ == "__main__":
    app = create_app()
    print("step 12 - running server")
    app.run(debug=True, port=5000)