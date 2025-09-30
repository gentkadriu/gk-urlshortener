from flask import Flask, render_template, request, redirect, jsonify, send_file
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta
import os
import io
import secrets
import string
import qrcode

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///data.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class Link(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    original_url = db.Column(db.String(2048), nullable=False)
    short_code = db.Column(db.String(16), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    expires_at = db.Column(db.DateTime, nullable=True)
    click_count = db.Column(db.Integer, default=0, nullable=False)

def generate_code(length=8):
    alphabet = string.ascii_letters + string.digits
    return "".join(secrets.choice(alphabet) for _ in range(length))

def ensure_db():
    with app.app_context():
        db.create_all()

def get_short_url(code):
    try:
        base_url = request.host_url.rstrip("/")
    except RuntimeError:
        base_url = "http://localhost:5000"
    return f"{base_url}/{code}"


@app.route("/")
def index():
    return render_template("index.html", links=[])


@app.post("/shorten")
def shorten():
    data = request.get_json() if request.is_json else request.form
    original_url = data.get("original_url")
    expires_in_minutes = data.get("expires_in_minutes")
    
    if not original_url:
        return jsonify({"error": "original_url required"}), 400
    
    try:
        expires_in_minutes = int(expires_in_minutes) if expires_in_minutes else None
    except (ValueError, TypeError):
        expires_in_minutes = None
    
    code = generate_code()
    while Link.query.filter_by(short_code=code).first() is not None:
        code = generate_code()
    
    if expires_in_minutes:
        expires_at = datetime.utcnow() + timedelta(minutes=expires_in_minutes)
    else:
        expires_at = datetime.utcnow() + timedelta(hours=24)
    
    link = Link(original_url=original_url, short_code=code, expires_at=expires_at)
    db.session.add(link)
    db.session.commit()
    
    return jsonify({
        "id": link.id, 
        "short_url": get_short_url(code),
        "short_code": code
    })


@app.get("/<code>")
def redirect_code(code):
    link = Link.query.filter_by(short_code=code).first()
    if not link:
        return jsonify({"error": "Link not found"}), 404
    
    if link.expires_at and datetime.utcnow() > link.expires_at:
        return jsonify({"error": "Link has expired"}), 410
    
    link.click_count += 1
    db.session.commit()
    return redirect(link.original_url)


@app.delete("/links/<int:link_id>")
def delete_link(link_id):
    link = Link.query.get(link_id)
    if not link:
        return jsonify({"error": "Link not found"}), 404
    
    db.session.delete(link)
    db.session.commit()
    return jsonify({"success": True})


@app.delete("/links")
def delete_all_links():
    Link.query.delete()
    db.session.commit()
    return jsonify({"success": True})


@app.get("/stats/<int:link_id>")
def stats(link_id):
    link = Link.query.get(link_id)
    if not link:
        return jsonify({"error": "Link not found"}), 404
    
    return jsonify({
        "id": link.id,
        "original_url": link.original_url,
        "short_url": get_short_url(link.short_code),
        "click_count": link.click_count,
        "expires_at": link.expires_at.isoformat() if link.expires_at else None,
        "created_at": link.created_at.isoformat()
    })


@app.get("/qr/<int:link_id>")
def qr_for_link(link_id):
    link = Link.query.get(link_id)
    if not link:
        return jsonify({"error": "Link not found"}), 404
    
    short_url = get_short_url(link.short_code)
    img = qrcode.make(short_url)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return send_file(buf, mimetype="image/png", download_name=f"{link.short_code}.png")


@app.get("/list")
def list_links():
    links = Link.query.order_by(Link.created_at.desc()).all()
    items = []
    for link in links:
        items.append({
            "id": link.id,
            "short_url": get_short_url(link.short_code),
            "short_code": link.short_code,
            "clicks": link.click_count,
            "expires_at": link.expires_at.isoformat() if link.expires_at else None
        })
    return jsonify(items)


def create_app():
    ensure_db()
    return app


if __name__ == "__main__":
    ensure_db()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)


