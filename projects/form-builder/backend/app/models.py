from .models_base import TimestampMixin
from .extensions import db
from datetime import datetime, timezone


class Form(db.Model, TimestampMixin):
    __tablename__ = "forms"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=False)

    fields = db.relationship("FormField", backref="form", cascade="all, delete")
    entries = db.relationship("FormEntry", backref="form", cascade="all, delete")


class FormField(db.Model, TimestampMixin):
    __tablename__ = "form_fields"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    form_id = db.Column(
        db.Integer,
        db.ForeignKey("forms.id", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )

    label = db.Column(db.String(255), nullable=False)
    type = db.Column(db.String(255), nullable=False)
    required = db.Column(db.Boolean, default=False, nullable=False)
    order = db.Column(db.Integer, nullable=False)

class FormEntry(db.Model, TimestampMixin):
    __tablename__ = "form_entries"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    form_id = db.Column(
        db.Integer,
        db.ForeignKey("forms.id", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )

    data = db.Column(db.Text, nullable=False)
