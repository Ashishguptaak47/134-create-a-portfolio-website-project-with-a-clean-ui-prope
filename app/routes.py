import json
import os
from flask import Blueprint, render_template, jsonify, request
from app.data import PORTFOLIO_DATA

bp = Blueprint('main', __name__)
MESSAGES_FILE = os.path.join(os.path.dirname(__file__), '..', 'messages.json')

@bp.route('/')
def index():
    return render_template('index.html', data=PORTFOLIO_DATA)

@bp.route('/api/projects', methods=['GET'])
def get_projects():
    category = request.args.get('category')
    projects = PORTFOLIO_DATA['projects']
    if category and category.lower() != 'all':
        projects = [p for p in projects if p['category'].lower() == category.lower()]
    return jsonify({"status": "success", "projects": projects})

@bp.route('/api/contact', methods=['POST'])
def submit_contact():
    data = request.get_json() or {}
    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    message = data.get('message', '').strip()

    if not name or not email or not message:
        return jsonify({"status": "error", "message": "All fields (name, email, message) are required."}), 400

    contact_entry = {"name": name, "email": email, "message": message}

    messages = []
    if os.path.exists(MESSAGES_FILE):
        try:
            with open(MESSAGES_FILE, 'r') as f:
                messages = json.load(f)
        except Exception:
            messages = []

    messages.append(contact_entry)
    with open(MESSAGES_FILE, 'w') as f:
        json.dump(messages, f, indent=2)

    return jsonify({"status": "success", "message": "Thank you! Your message has been received."}), 201
