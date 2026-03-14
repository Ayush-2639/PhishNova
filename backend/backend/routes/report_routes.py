from flask import Blueprint, jsonify

from services.history_service import get_history
from services.report_service import generate_report

report_bp = Blueprint("report", __name__)


@report_bp.route("/history", methods=["GET"])
def history():

    data = get_history()

    return jsonify(data)


@report_bp.route("/report", methods=["GET"])
def report():

    data = generate_report()

    return jsonify(data)