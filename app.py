from flask import Flask, render_template
from config import *
from models import db
from routes.auth import auth
from routes.opportunity import opportunity

app = Flask(__name__)
app.config.from_object("config")

db.init_app(app)

app.register_blueprint(auth)
app.register_blueprint(opportunity)

# ✅ UI ROUTE (must be before running server)
@app.route("/ui")
def ui():
    return render_template("index.html")

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)