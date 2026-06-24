from flask import Flask
from flask_cors import CORS
from routes.user_routes import user_routes
from models.user_model import create_table

app = Flask(__name__)
CORS(app)

create_table()
app.register_blueprint(user_routes)

if __name__ == "__main__":
    app.run(debug=True)
