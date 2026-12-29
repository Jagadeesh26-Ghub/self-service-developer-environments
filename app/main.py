
import os
from datetime import datetime, timezone

import psycopg
from flask import Flask, jsonify

app = Flask(__name__)

# Environment configuration
ENVIRONMENT_NAME = os.getenv(
    "ENVIRONMENT_NAME",
    "local-development"
)

PR_NUMBER = os.getenv(
    "PR_NUMBER",
    "local"
)

EXPIRES_AT = os.getenv(
    "EXPIRES_AT",
    "Not configured"
)

# PostgreSQL configuration
DB_HOST = os.getenv("DB_HOST", "db")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "previewdb")
DB_USER = os.getenv("DB_USER", "previewuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "previewpassword")


@app.route("/")
def home():
    return jsonify({
        "application": "Self-Service Developer Environment",
        "message": "Application is running successfully",
        "environment": ENVIRONMENT_NAME,
        "pull_request": PR_NUMBER,
        "expires_at": EXPIRES_AT
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "preview-app",
        "environment": ENVIRONMENT_NAME,
        "timestamp": datetime.now(timezone.utc).isoformat()
    })


@app.route("/db-check")
def database_check():

    try:
        with psycopg.connect(
            host=DB_HOST,
            port=DB_PORT,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            connect_timeout=3
        ) as connection:

            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                result = cursor.fetchone()

        return jsonify({
            "database_status": "connected",
            "query_result": result[0],
            "environment": ENVIRONMENT_NAME
        })

    except Exception:
        return jsonify({
            "database_status": "unavailable",
            "message": "Database connection could not be established"
        }), 503


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
