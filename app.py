from flask import Flask, request, jsonify
from flask_restful import Resource, Api

app = Flask(__name__)
api = Api(app)

# In-memory contact list
contacts = []


# -------------------------
# Contact List Resource
# -------------------------
class ContactListResource(Resource):
    def get(self):
        return {"status": 200, "count": len(contacts), "data": contacts}, 200

    def post(self):
        data = request.get_json()

        if not data or not data.get("name") or not data.get("phone"):
            return {"status": 400, "message": "Name and phone are required"}, 400

        # Phone validation: must be exactly 10 digits
        if not str(data["phone"]).isdigit() or len(str(data["phone"])) != 10:
            return {"status": 400, "message": "Phone must be exactly 10 digits"}, 400

        contact = {
            "id": len(contacts) + 1,
            "name": data["name"],
            "phone": str(data["phone"]),
            "email": data.get("email", "")
        }
        contacts.append(contact)
        return {"status": 201, "message": "Contact added", "data": contact}, 201


# -------------------------
# Single Contact Resource
# -------------------------
class ContactResource(Resource):
    def get(self, contact_id):
        contact = next((c for c in contacts if c["id"] == contact_id), None)
        if not contact:
            return {"status": 404, "message": "Contact not found"}, 404
        return {"status": 200, "data": contact}, 200

    def put(self, contact_id):
        contact = next((c for c in contacts if c["id"] == contact_id), None)
        if not contact:
            return {"status": 404, "message": "Contact not found"}, 404

        data = request.get_json()

        if "name" in data:
            contact["name"] = data["name"]

        if "phone" in data:
            if not str(data["phone"]).isdigit() or len(str(data["phone"])) != 10:
                return {"status": 400, "message": "Phone must be exactly 10 digits"}, 400
            contact["phone"] = str(data["phone"])

        if "email" in data:
            contact["email"] = data["email"]

        return {"status": 200, "message": "Contact updated", "data": contact}, 200

    def delete(self, contact_id):
        global contacts
        contact = next((c for c in contacts if c["id"] == contact_id), None)
        if not contact:
            return {"status": 404, "message": "Contact not found"}, 404

        contacts = [c for c in contacts if c["id"] != contact_id]
        return {"status": 200, "message": "Contact deleted"}, 200


# -------------------------
# Routes
# -------------------------
api.add_resource(ContactListResource, "/contacts")
api.add_resource(ContactResource, "/contacts/<int:contact_id>")


# -------------------------
# Home
# -------------------------
@app.route("/")
def home():
    return {
        "status": 200,
        "message": "📒 Welcome to Contact Directory API",
        "endpoints": {
            "GET /contacts": "List all contacts",
            "POST /contacts": "Add new contact",
            "GET /contacts/<id>": "Get single contact",
            "PUT /contacts/<id>": "Update contact",
            "DELETE /contacts/<id>": "Delete contact"
        }
    }


if __name__ == "__main__":
    app.run(debug=True)
