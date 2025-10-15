from flask import Flask, render_template
from extensions import db
from routes import main

# Initialize Flask app
app = Flask(__name__)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///pos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db.init_app(app)

# Register routes blueprint
app.register_blueprint(main)

# Home route
@app.route('/')
def home():
    return render_template('index.html')

# Run the app
if __name__ == '__main__':
    # host='0.0.0.0' allows access from other devices on the same Wi-Fi
    # port=5000 is the default Flask port
    # debug=True enables auto-reload during development
    app.run(host='0.0.0.0', port=5000, debug=True)

