
import csv
from datetime import datetime, timedelta
DATA_FILE = "hotel.txt"
FIELDS = ["booking_id", "guest_name", "room_type", "room_no",
          "checkin_date", "planned_checkout", "rate_per_night", "late_charge"]
CHECKOUT_HOUR = 12     
HALF_DAY_HOURS = 6     

def load_bookings(path=DATA_FILE):
    try:
        with open(path, newline="") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        print("Data file not found:", path)
        return []


def save_bookings(bookings, path=DATA_FILE):
    try:
        with open(path, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            w.writeheader()
            w.writerows(bookings)
    except OSError as e:
        print("Could not save data:", e)


def find_booking(bookings, booking_id):
    for b in bookings:
        if b["booking_id"].upper() == booking_id.strip().upper():
            return b
    return None


def parse_datetime(text):
    return datetime.strptime(text.strip(), "%Y-%m-%d %H:%M")


def scheduled_checkout(booking):
    d = datetime.strptime(booking["planned_checkout"], "%Y-%m-%d")
    return d + timedelta(hours=CHECKOUT_HOUR)


def calculate_late_charge(booking, actual):
    rate = float(booking["rate_per_night"])
    due = scheduled_checkout(booking)
    late = actual - due
    hours = max(late.total_seconds() / 3600, 0)
    full_days = int(hours // 24)
    rem = hours - full_days * 24
    if rem == 0:
        part, part_name = 0.0, "none"
    elif rem <= HALF_DAY_HOURS:
        part, part_name = 0.5, "half day"
    else:
        part, part_name = 1.0, "full day"
    units = full_days + part
    return {"due": due, "actual": actual, "hours_late": round(hours, 2),
            "full_days": full_days, "part_name": part_name,
            "units": units, "rate": rate, "charge": units * rate}


def format_calculation(booking, r):
    if r["hours_late"] == 0:
        return "Checked out on time (or early). Late charge = Rs. 0"
    return "\n".join([
        f"Scheduled checkout : {r['due']:%d-%m-%Y %H:%M}",
        f"Actual checkout    : {r['actual']:%d-%m-%Y %H:%M}",
        f"Time late          : {r['hours_late']} hours",
        f"Full days late     : {r['full_days']}",
        f"Remaining part     : {r['part_name']}",
        f"Charge units       : {r['units']}",
        f"Charge = {r['units']} x Rs. {r['rate']:.0f} = Rs. {r['charge']:.0f}"])
