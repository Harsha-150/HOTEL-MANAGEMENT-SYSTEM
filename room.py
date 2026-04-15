from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Hotel data
total_rooms = 100
rooms = [{"id": i+1, "available": True, "guest": None} for i in range(total_rooms)]

@app.route("/")
def index():
    available = sum(1 for r in rooms if r["available"])
    occupied = total_rooms - available
    return render_template("index.html", rooms=rooms, available=available, occupied=occupied, total=total_rooms)

@app.route("/checkin", methods=["POST"])
def checkin():
    room_id = int(request.form["room_id"])
    guest_name = request.form["guest_name"]
    room = rooms[room_id-1]
    if room["available"]:
        room["available"] = False
        room["guest"] = guest_name
    return redirect(url_for("index"))

@app.route("/checkout", methods=["POST"])
def checkout():
    room_id = int(request.form["room_id"])
    room = rooms[room_id-1]
    room["available"] = True
    room["guest"] = None
    return redirect(url_for("index"))

@app.route("/checkroom", methods=["POST"])
def checkroom():
    room_id = int(request.form["room_id"])
    room = rooms[room_id-1]
    status = "Available" if room["available"] else f"Occupied by {room['guest']}"
    return render_template("room_status.html", room=room, status=status)

if __name__ == "__main__":
    app.run(debug=True)