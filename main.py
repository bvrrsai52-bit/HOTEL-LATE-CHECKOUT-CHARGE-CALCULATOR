
import fines


def show_bookings(bookings):
    print(f"\n{'ID':6}{'Guest':14}{'Room':10}{'No':5}{'Planned out':13}{'Rate':7}{'Late chg'}")
    for b in bookings:
        print(f"{b['booking_id']:6}{b['guest_name']:14}{b['room_type']:10}"
              f"{b['room_no']:5}{b['planned_checkout']:13}{b['rate_per_night']:7}{b['late_charge']}")


def process_checkout(bookings, save):
    bid = input("Booking ID (e.g. B001): ")
    b = fines.find_booking(bookings, bid)
    if b is None:
        print("Error: booking not found.")
        return
    try:
        text = input("Actual checkout (YYYY-MM-DD HH:MM, 24-hour): ")
        actual = fines.parse_datetime(text)
        result = fines.calculate_late_charge(b, actual)
    except ValueError:
        print("Error: use the format YYYY-MM-DD HH:MM, e.g. 2026-12-03 15:30")
        return
    if actual < fines.datetime.strptime(b["checkin_date"], "%Y-%m-%d"):
        print("Error: checkout cannot be before check-in.")
        return
    print("\n--- Late Checkout Calculation ---")
    print(fines.format_calculation(b, result))
    if save:
        b["late_charge"] = f"{result['charge']:.0f}"
        fines.save_bookings(bookings)
        print("Charge saved to file.")


def main():
    bookings = fines.load_bookings()
    while True:
        print("\n=== Hotel Late Checkout Charge Calculator ===")
        print("1. View bookings\n2. Calculate late checkout charge\n"
              "3. Calculate and save charge\n4. Exit")
        try:
            choice = int(input("Choose 1-4: "))
        except ValueError:
            print("Error: enter a number from 1 to 4.")
            continue
        if choice == 1:
            show_bookings(bookings)
        elif choice == 2:
            process_checkout(bookings, False)
        elif choice == 3:
            process_checkout(bookings, True)
        elif choice == 4:
            print("Goodbye!")
            break
        else:
            print("Error: choose between 1 and 4.")


if __name__ == "__main__":
    main()
