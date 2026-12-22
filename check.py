
import workshop

from workshop import (
    book_service,
    cancel_service,
    reset_register,
    save_register
)

def check_test(name, actual, expected):

    if actual == expected:
        print(name, "| PASS")
    else:
        print(name, "| FAIL")
        print("Expected:", expected)
        print("Got:", actual)


def register_check():

    return (
        workshop.REGISTER["customers"]["C202"]["free_services_left"] == 1
        and workshop.REGISTER["customers"]["C202"]["booked_slot"] == "TUE-PM"
        and workshop.REGISTER["slots"]["TUE-PM"]["places_left"] == 1
    )


def register_check_cancel():

    return (
        workshop.REGISTER["customers"]["C205"]["free_services_left"] == 2
        and workshop.REGISTER["customers"]["C205"]["booked_slot"] == ""
        and workshop.REGISTER["slots"]["WED-AM"]["places_left"] == 2
    )


# TEST 1: Unknown customer
reset_register()
result = book_service("C999", "TUE-PM")
check_test("Unknown customer", result, "Refused: customer does not exist.")


# TEST 2: Unknown slot
reset_register()
result = book_service("C201", "MON-AM")
check_test("Unknown slot", result, "Refused: slot does not exist.")


# TEST 3: Full slot
reset_register()
result = book_service("C201", "TUE-AM")
check_test("Full slot", result, "Refused: slot is full.")


# TEST 4: No free services remaining
reset_register()
result = book_service("C203", "WED-AM")
check_test("No free services", result, "Needs person: no free services remaining.")


# TEST 5: Cancel without booking
reset_register()
result = cancel_service("C201")
check_test("Cancel without booking", result, "Refused: no booking exists.")


# TEST 6: Successful booking
reset_register()
result = book_service("C202", "TUE-PM")
check_test("Successful booking", result, "Done: service booked successfully.")
check_test("Booking register update", register_check(), True)


# TEST 7: Successful cancellation
reset_register()
result = cancel_service("C205")
check_test("Successful cancellation", result, "Done: booking cancelled successfully.")
check_test("Cancellation register update", register_check_cancel(), True)


# Restore original register
reset_register()
save_register()

print("\nAll no-model tests completed.")
