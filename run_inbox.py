INBOX_FILE = "inbox_client_test.json"

import json
from agent import run_agent, check_report
from workshop import reset_register, save_register

INBOX = json.load(open(INBOX_FILE, encoding="utf-8"))

def run_inbox():
    reset_register()
    rows = []
    for message in INBOX:
        print("\nPROCESSING:", message["id"])
        try:
            answer = run_agent(message)
            print("RAW AI RESPONSE:", repr(answer))
            if answer is None:
                raise ValueError("AI returned an empty response.")
            row = json.loads(answer)
        except Exception as e:
            print("AGENT ERROR:", type(e).__name__, str(e))
            row = None
        checked = check_report(row, message["id"])
        if checked is None:
            print("REPORT VALIDATION FAILED:", message["id"])
            checked = {
                "id": message["id"],
                "status": "needs_person",
                "summary": "Could not produce a valid report."
            }

        rows.append(checked)

    save_register()
    with open("report.json", "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2)
    print("\nInbox processing complete.")
    print("Messages processed:", len(rows))

if __name__ == "__main__":
    run_inbox()
