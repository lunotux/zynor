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
        "developerId": data.get("developerId"),
        "developerEmail": data.get("developerEmail"),
        "developerWebsite": data.get("developerWebsite"),
        "developerAddress": data.get("developerAddress"),
        "category": data.get("genre"),
        "categoryId": data.get("genreId"),
        "icon": data.get("icon"),
        "headerImage": data.get("headerImage")
    },

    "stats":{
        "rating": data.get("score"),
        "ratings": data.get("ratings"),
        "reviews": data.get("reviews"),
        "installs": data.get("installs"),
        "realInstalls": data.get("realInstalls"),
        "minInstalls": data.get("minInstalls"),
        "histogram": data.get("histogram")
    },

    "version":{
        "version": data.get("version"),
        "updated": data.get("updated"),
        "released": data.get("released"),
        "recentChanges": data.get("recentChanges")
    },

    "media":{
        "screenshots": data.get("screenshots"),
        "video": data.get("video"),
        "videoImage": data.get("videoImage")
    },

    "description":{
        "short": data.get("summary"),
        "full": data.get("description")
    },

    "extra":{
        "androidVersion": data.get("androidVersion"),
        "contentRating": data.get("contentRating"),
        "privacyPolicy": data.get("privacyPolicy"),
        "adSupported": data.get("adSupported"),
        "containsAds": data.get("containsAds"),
        "free": data.get("free"),
        "price": data.get("price"),
        "currency": data.get("currency"),
        "sale": data.get("sale"),
        "saleTime": data.get("saleTime"),
        "originalPrice": data.get("originalPrice")
    }

})

    except Exception as e:
        return {"error":str(e)},500


app = app
