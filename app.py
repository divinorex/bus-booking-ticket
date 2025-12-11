from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# ------------------- SAMPLE SCHEDULE DATA -------------------
SCHEDULES = [
    {
        "id": 1,
        "bus": "Bus A",
        "origin": "City A",
        "destination": "City B",
        "date": "2025-01-15",
        "seats": [str(i) for i in range(1, 21)]
    },
    {
        "id": 2,
        "bus": "Bus B",
        "origin": "City C",
        "destination": "City D",
        "date": "2025-01-15",
        "seats": [str(i) for i in range(1, 16)]
    }
]

# ------------------- IN-MEMORY BOOKINGS -------------------
BOOKINGS = []

# ------------------- HOME REDIRECT -------------------
@app.route("/")
def home():
    return redirect(url_for("show_schedule"))

# ------------------- SHOW BUS SCHEDULE -------------------
@app.route("/schedule")
def show_schedule():
    return render_template("schedule.html", schedules=SCHEDULES)

# ------------------- SHOW SEATS -------------------
@app.route("/seats/<int:schedule_id>")
def show_seats(schedule_id):
    schedule = next((s for s in SCHEDULES if s["id"] == schedule_id), None)
    if not schedule:
        return "Schedule not found", 404

    # Seats already booked
    booked_seats = [
        b["seat"]
        for b in BOOKINGS
        if b["bus"] == schedule["bus"] and b["date"] == schedule["date"]
    ]

    return render_template(
        "seats.html",
        schedule=schedule,
        booked_seats=booked_seats
    )

# ------------------- BOOK SEAT -------------------
@app.route("/book", methods=["POST"])
def book_seat():
    passenger = request.form.get("passenger")
    bus = request.form.get("bus")
    origin = request.form.get("origin")
    destination = request.form.get("destination")
    date = request.form.get("date")
    seat = request.form.get("seat")

    if not all([passenger, bus, origin, destination, date, seat]):
        return "All fields are required", 400

    # Check if seat already booked
    for b in BOOKINGS:
        if b["bus"] == bus and b["date"] == date and b["seat"] == seat:
            return f"Seat {seat} is already booked for {bus} on {date}", 400

    # Save booking
    booking = {
        "passenger": passenger,
        "bus": bus,
        "origin": origin,
        "destination": destination,
        "date": date,
        "seat": seat
    }
    BOOKINGS.append(booking)

    # Render success page
    return render_template("success.html", booking=booking)

# ------------------- VIEW ALL BOOKINGS -------------------
@app.route("/bookings")
def view_bookings():
    return render_template("bookings.html", bookings=BOOKINGS)

# ------------------- RUN APP -------------------
if __name__ == "__main__":
    app.run(debug=True)
