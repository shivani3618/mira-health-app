from flask import Blueprint, request, jsonify
from models import Patient
from database import db
from ai_service import predict_health
from datetime import date
import re

bp = Blueprint("patients", __name__)

def validate_patient(data):
    errors = []
    if not data.get("full_name", "").strip():
        errors.append("Full name is required.")
    try:
        dob = date.fromisoformat(data["dob"])
        if dob >= date.today():
            errors.append("Date of birth cannot be today or in the future.")
    except (KeyError, ValueError):
        errors.append("Valid date of birth required (YYYY-MM-DD).")
    if not re.match(r"[^@]+@[^@]+\.[^@]+", data.get("email", "")):
        errors.append("Valid email address required.")
    for field in ["glucose", "haemoglobin", "cholesterol"]:
        try:
            float(data[field])
        except (KeyError, ValueError, TypeError):
            errors.append(f"{field.capitalize()} must be a number.")
    return errors

@bp.route("/patients", methods=["GET"])
def get_all():
    return jsonify([p.to_dict() for p in Patient.query.order_by(Patient.created_at.desc()).all()])

@bp.route("/patients/<int:pid>", methods=["GET"])
def get_one(pid):
    p = Patient.query.get_or_404(pid)
    return jsonify(p.to_dict())

@bp.route("/patients", methods=["POST"])
def create():
    data = request.json
    errors = validate_patient(data)
    if errors:
        return jsonify({"errors": errors}), 400
    remarks = predict_health(data["glucose"], data["haemoglobin"], data["cholesterol"])
    p = Patient(
        full_name   = data["full_name"].strip(),
        dob         = date.fromisoformat(data["dob"]),
        email       = data["email"].strip(),
        glucose     = float(data["glucose"]),
        haemoglobin = float(data["haemoglobin"]),
        cholesterol = float(data["cholesterol"]),
        remarks     = remarks
    )
    db.session.add(p)
    db.session.commit()
    return jsonify(p.to_dict()), 201

@bp.route("/patients/<int:pid>", methods=["PUT"])
def update(pid):
    p = Patient.query.get_or_404(pid)
    data = request.json
    errors = validate_patient(data)
    if errors:
        return jsonify({"errors": errors}), 400
    p.full_name   = data["full_name"].strip()
    p.dob         = date.fromisoformat(data["dob"])
    p.email       = data["email"].strip()
    p.glucose     = float(data["glucose"])
    p.haemoglobin = float(data["haemoglobin"])
    p.cholesterol = float(data["cholesterol"])
    p.remarks     = predict_health(p.glucose, p.haemoglobin, p.cholesterol)
    db.session.commit()
    return jsonify(p.to_dict())

@bp.route("/patients/<int:pid>", methods=["DELETE"])
def delete(pid):
    p = Patient.query.get_or_404(pid)
    db.session.delete(p)
    db.session.commit()
    return jsonify({"message": "Deleted successfully."})