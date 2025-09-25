from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# In-memory event storage
events = []

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/events", methods=["GET"])
def get_events():
    return jsonify(events)

@app.route("/api/events", methods=["POST"])
def add_event():
    data = request.get_json()
    title = data.get("title")
    date = data.get("date")
    if not title or not date:
        return jsonify({"error": "Missing fields"}), 400
    event = {"id": len(events) + 1, "title": title, "date": date}
    events.append(event)
    return jsonify(event)

@app.route("/api/events/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):
    global events
    events = [e for e in events if e["id"] != event_id]
    return jsonify({"success": True})

if __name__ == "__main__":
    app.run(debug=True)
