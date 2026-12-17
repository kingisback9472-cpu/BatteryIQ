from flask import Blueprint, request, jsonify

from app.prediction_service import (
    predict_battery_soh,
    predict_ev_range,
    get_battery_health_status,
    get_ev_range_category
)

api = Blueprint("api", __name__)


@api.route("/api/predict/soh", methods=["POST"])
def predict_soh():
    try:
        input_data = request.get_json(silent=True)

        if not isinstance(input_data, dict):
            return jsonify({
                "success": False,
                "error": "Request body must be a JSON object."
            }), 400

        soh = predict_battery_soh(input_data)
        status = get_battery_health_status(soh)

        return jsonify({
            "success": True,
            "predicted_soh": soh,
            "health_status": status
        })

    except ValueError as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 400

    except Exception:
        return jsonify({
            "success": False,
            "error": "An internal prediction error occurred."
        }), 500


@api.route("/api/predict/range", methods=["POST"])
def predict_range():
    try:
        input_data = request.get_json(silent=True)

        if not isinstance(input_data, dict):
            return jsonify({
                "success": False,
                "error": "Request body must be a JSON object."
            }), 400

        predicted_range = predict_ev_range(input_data)
        category = get_ev_range_category(predicted_range)

        return jsonify({
            "success": True,
            "predicted_range_km": predicted_range,
            "range_category": category
        })

    except ValueError as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 400

    except Exception:
        return jsonify({
            "success": False,
            "error": "An internal prediction error occurred."
        }), 500