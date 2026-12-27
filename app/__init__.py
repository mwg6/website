import os
from datetime import date
from pathlib import Path

from flask import Flask, render_template

RESUME = "resume.pdf"


def create_app():
    app = Flask(__name__)

    @app.context_processor
    def site_context():
        return {
            # Set at deploy time by deploy.sh; falls back to today when run locally.
            "last_updated": os.environ.get("DEPLOYED_ON") or date.today().isoformat(),
            # The link appears once app/static/resume.pdf exists.
            "resume": RESUME if (Path(app.static_folder) / RESUME).is_file() else None,
        }

    @app.get("/")
    def home():
        return render_template("home.html")

    @app.errorhandler(404)
    def not_found(_error):
        return render_template("404.html"), 404

    return app
