from flask import jsonify, request
from flasgger import swag_from
from .extensions import db
from .models import Form, FormField, FormEntry


def register_routes(app):

    @app.route("/forms", methods=["GET"])
    @swag_from({
        "tags": ["Forms"],
        "responses": {
            200: {
                "description": "Lista di tutti i moduli",
            }
        }
    })
    def get_forms():
        forms = Form.query.all()

        risultato = [
            {
                "id": f.id,
                "name": f.name,
                "description": f.description
            }
            for f in forms
        ]

        return jsonify(risultato)

    @app.route("/forms", methods=["POST"])
    @swag_from({
        "tags": ["Forms"],
        "parameters": [
            {
                "name": "body",
                "in": "body",
                "required": True,
                "schema": {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string"},
                        "description": {"type": "string"},
                        "fields": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "label": {"type": "string"},
                                    "type": {"type": "string"},
                                    "required": {"type": "boolean"},
                                    "order": {"type": "integer"}
                                }
                            }
                        }
                    },
                    "required": ["name", "description", "fields"]
                }
            }
        ],
        "responses": {
            201: {
                "description": "Modulo e campi creati con successo"
            },
            400: {
                "description": "Dati non validi"
            }
        }
    })
    def create_complete_form():
        data = request.json

        if not data or "name" not in data or "description" not in data or "fields" not in data:
            return jsonify({"error": "Dati non validi"}), 400

        form = Form(
            name=data["name"],
            description=data["description"]
        )

        db.session.add(form)
        db.session.commit()

        for field in data["fields"]:
            new_field = FormField(
                form_id=form.id,
                label=field["label"],
                type=field["type"],
                required=field.get("required", False),
                order=field.get("order", 0)
            )

            db.session.add(new_field)

        db.session.commit()

        return jsonify({
            "message": "Modulo completo creato con successo!",
            "form_id": form.id
        }), 201

    @app.route("/forms/<int:id>", methods=["GET"])
    @swag_from({
        "tags": ["Forms"],
        "parameters": [
            {
                "name": "id",
                "in": "path",
                "type": "integer",
                "required": True
            }
        ],
        "responses": {
            200: {"description": "Dettagli del modulo"}
        }
    })
    def get_form(id):
        form = Form.query.get_or_404(id)

        return jsonify({
            "id": form.id,
            "name": form.name,
            "description": form.description
        })

    @app.route("/forms/<int:id>", methods=["PUT"])
    @swag_from({
        "tags": ["Forms"],
        "parameters": [
            {
                "name": "id",
                "in": "path",
                "type": "integer",
                "required": True
            },
            {
                "name": "body",
                "in": "body",
                "required": True,
                "schema": {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string"},
                        "description": {"type": "string"},
                        "fields": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "id": {"type": "integer"},
                                    "label": {"type": "string"},
                                    "type": {"type": "string"},
                                    "required": {"type": "boolean"},
                                    "order": {"type": "integer"}
                                }
                            }
                        }
                    },
                    "required": ["name", "description", "fields"]
                }
            }
        ],
        "responses": {
            200: {"description": "Modulo e campi aggiornati con successo"},
            400: {"description": "Dati non validi"}
        }
    })
    def update_complete_form(id):
        form = Form.query.get_or_404(id)

        data = request.json

        if not data or "name" not in data or "description" not in data or "fields" not in data:
            return jsonify({"error": "Dati non validi"}), 400

        form.name = data["name"]
        form.description = data["description"]

        FormField.query.filter_by(form_id=form.id).delete()

        db.session.commit()

        for field in data["fields"]:
            new_field = FormField(
                form_id=form.id,
                label=field["label"],
                type=field["type"],
                required=field.get("required", False),
                order=field.get("order", 0)
            )

            db.session.add(new_field)

        db.session.commit()

        return jsonify({
            "message": "Modulo e campi aggiornati con successo!"
        })