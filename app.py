from flask import Flask, request, jsonify
import re
from google_play_scraper import app as gp
from datetime import datetime, timezone, timedelta

app = Flask(__name__)

def pkg(url):
    m = re.search(r"id=([a-zA-Z0-9._]+)", url)
    return m.group(1) if m else None


@app.route("/")
def home():
    return {"status":"running"}


@app.route("/fetch")
def fetch():
    link = request.args.get("link")

    if not link:
        return {"error":"missing link"},400

    package = pkg(link)
    if not package:
        return {"error":"invalid url"},400

    try:
        data = gp(package, lang="en", country="in")

        # convert timestamp → IST
        ist = timezone(timedelta(hours=5, minutes=30))
        updated = data.get("updated")

        if updated:
            updated = datetime.fromtimestamp(updated, ist).strftime("%d %B %Y %I:%M %p IST")

        return jsonify({
            "name": data.get("title"),
            "icon": data.get("icon"),
            "package": data.get("appId"),
            "latest_version": data.get("version"),
            "updated_on": updated
        })

    except Exception as e:
        return {"error":str(e)},500


app = app
