from database import db
from datetime import datetime

class Patient(db.Model):
    id           = db.Column(db.Integer, primary_key=True)
    full_name    = db.Column(db.String(100), nullable=False)
    dob          = db.Column(db.Date, nullable=False)
    email        = db.Column(db.String(120), unique=True, nullable=False)
    glucose      = db.Column(db.Float, nullable=False)
    haemoglobin  = db.Column(db.Float, nullable=False)
    cholesterol  = db.Column(db.Float, nullable=False)
    remarks      = db.Column(db.Text, default="")
    created_at   = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id":          self.id,
            "full_name":   self.full_name,
            "dob":         self.dob.isoformat(),
            "email":       self.email,
            "glucose":     self.glucose,
            "haemoglobin": self.haemoglobin,
            "cholesterol": self.cholesterol,
            "remarks":     self.remarks,
            "created_at":  self.created_at.isoformat()
        }