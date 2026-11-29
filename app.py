
from flask import Flask, render_template
from database import initialize_database
from routes.students import student_routes
from logger_config import logger

app = Flask(__name__)

# Register student routes
app.register_blueprint(student_routes)

# Home page
@app.route("/")
def home():
    return render_template("index.html")

# Initialize database
initialize_database()

logger.info("Student Management Application started")

if __name__ == "__main__":
    app.run(debug=True)
