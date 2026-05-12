from flask import Flask, request, jsonify
from astral import LocationInfo
from astral.sun import sun
from datetime import date
import pytz

app = Flask(__name__)

@app.route("/json", methods=["GET"])
def get_sun_info():

    # načtení parametrů
    lat = request.args.get("lat")
    lng = request.args.get("lng")

    # kontrola parametrů
    if not lat or not lng:
        return jsonify({
            "error": "Musíte zadat parametry lat a lng"
        }), 400

    try:
        lat = float(lat)
        lng = float(lng)

        # vytvoření lokace
        location = LocationInfo(
            name="Custom location",
            region="Unknown",
            timezone="UTC",
            latitude=lat,
            longitude=lng
        )

        # výpočet pro dnešní datum
        s = sun(
            location.observer,
            date=date.today(),
            tzinfo=pytz.UTC
        )

        # JSON odpověď
        return jsonify({
            "latitude": lat,
            "longitude": lng,
            "date": str(date.today()),
            "timezone": "UTC",
            "sunrise": s["sunrise"].strftime("%Y-%m-%dT%H:%M:%S+00:00"),
            "sunset": s["sunset"].strftime("%Y-%m-%dT%H:%M:%S+00:00")
        })

    except ValueError:
        return jsonify({
            "error": "Neplatné souřadnice"
        }), 400

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=False, port=5020)
