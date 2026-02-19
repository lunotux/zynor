from flask import Flask, request, jsonify
import re
from google_play_scraper import app as gp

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

        return jsonify({

    "basic":{
        "name": data.get("title"),
        "package": data.get("appId"),
        "developer": data.get("developer"),
        "developerEmail": data.get("developerEmail"),
        "category": data.get("genre"),
        "icon": data.get("icon")
    },

    "version":{
        "latestVersion": data.get("version"),
        "updatedOn": data.get("updated"),
        "releasedOn": data.get("released"),
        "changelog": data.get("recentChanges"),
        "androidRequired": data.get("androidVersion")
    },

    "stats":{
        "rating": data.get("score"),
        "ratings": data.get("ratings"),
        "reviews": data.get("reviews"),
        "installs": data.get("installs"),
        "realInstalls": data.get("realInstalls")
    },

    "description":{
        "short": data.get("summary"),
        "full": data.get("description")
    }

})

    except Exception as e:
        return {"error":str(e)},500


app = app
