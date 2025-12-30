"""
WSGI entry point for OpenShift deployment
"""
from app import app, init_db

# Initialize database when app starts
init_db()

if __name__ == "__main__":
    app.run()