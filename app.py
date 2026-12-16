
import sys
from pathlib import Path
from functools import lru_cache
from flask import Flask, request, Response

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "Layer3"))

from Layer3.app import initialize, dispatch
import database as db

# Vercel temporary SQLite storage
db.DB = Path("/tmp/acadinsight.db")

app = Flask(__name__, static_folder=None)

@lru_cache(maxsize=1)
def get_predictor():
    return initialize()

@app.route("/", defaults={"path": ""}, methods=["GET", "POST", "DELETE"])
@app.route("/<path:path>", methods=["GET", "POST", "DELETE"])
def route(path):
    status, mime, body = dispatch(
        request.method,
        "/" + path,
        request.get_json(silent=True) or {},
        get_predictor()
    )
    return Response(body, status=status, content_type=mime)
