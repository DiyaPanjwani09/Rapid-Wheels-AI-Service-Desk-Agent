import json

REGISTER = json.load(open("register_start.json", encoding="utf-8"))

def save_register():
    with open("register.json", "w", encoding="utf-8") as f:
        json.dump(REGISTER, f, indent=2)

def reset_register():
    global REGISTER
    REGISTER = json.load(open("register_start.json", encoding="utf-8"))

def book_service(customer_id, slot_id):
    if customer_id not in REGISTER["customers"]:
        return "Refused: customer does not exist."
    if slot_id not in REGISTER["slots"]:
        return "Refused: slot does not exist."
    person = REGISTER["customers"][customer_id]
    if person["booked_slot"] != "":
            return "Refused: customer already has a booking."
    if person["free_services_left"] <= 0:
        return "Needs person: no free services remaining."
    slot = REGISTER["slots"][slot_id]
    if slot["places_left"] <= 0:
        return "Refused: slot is full."
    person["free_services_left"] -= 1
    person["booked_slot"] = slot_id
    slot["places_left"] -= 1
    save_register()
    return "Done: service booked successfully."

def cancel_service(customer_id):
    if customer_id not in REGISTER["customers"]:
        return "Refused: customer does not exist."
    person = REGISTER["customers"][customer_id]
    if person["booked_slot"] == "":
        return "Refused: no booking exists."
    slot_id = person["booked_slot"]
    slot = REGISTER["slots"][slot_id]
    person["free_services_left"] += 1
    person["booked_slot"] = ""
    slot["places_left"] += 1
    save_register()
    return "Done: booking cancelled successfully."
