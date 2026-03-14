from flask import Blueprint, request, jsonify

from utils.url_features import extract_url_features
from utils.predictor import predict_url, predict_sms, predict_email

from database.db import history_collection

scan_bp = Blueprint("scan", __name__)


@scan_bp.route("/scan-url", methods=["POST"])
def scan_url():

    data = request.json
    url = data["url"]

    features = extract_url_features(url)

    result, confidence = predict_url(features)

    history_collection.insert_one({
        "type":"url",
        "input":url,
        "result":result,
        "confidence":confidence
    })

    return jsonify({
        "result":result,
        "confidence":confidence
    })


@scan_bp.route("/scan-email", methods=["POST"])
def scan_email():

    data = request.json
    text = data["text"]

    result, confidence = predict_email(text)

    history_collection.insert_one({
        "type":"email",
        "input":text,
        "result":result,
        "confidence":confidence
    })

    return jsonify({
        "result":result,
        "confidence":confidence
    })


@scan_bp.route("/scan-sms", methods=["POST"])
def scan_sms():

    data = request.json
    text = data["text"]

    result, confidence = predict_sms(text)

    history_collection.insert_one({
        "type":"sms",
        "input":text,
        "result":result,
        "confidence":confidence
    })

    return jsonify({
        "result":result,
        "confidence":confidence
    })