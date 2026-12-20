#Group members:
# Name : Juri Ahmed | ID: 4510502
# Name : Zaina Eyad | ID: 252610330
# Name : Shahad Mohamed | ID: 4510002

from lostAndFound import LostAndFoundSystem

def strip_prefix(text, prefix):
    text = text.strip().upper()
    if len(text) < 2 or text[0] != prefix or not text[1:].isdigit():
        raise ValueError(f"Invalid ID. It should look like {prefix}101")
    return int(text[1:])


def show_menu():
    print("\n===== Airport Lost & Found =====")
    print("1. Record Found Item")
    print("2. Submit Lost Report")
    print("3. View Found Items / Reports")
    print("4. Find Possible Matches")
    print("5. Submit Claim")
    print("6. Review Pending Claim")
    print("7. View Claim Summary")
    print("8. View Transaction History")
    print("9. Exit")


def record_found_item(system):
    category = input("Category: ")
    color = input("Color: ")
    location = input("Found location: ")
    date = input("Found date (DD-MM-YYYY): ")
    item = system.add_found_item(category, color, location, date)
    print(f"Found item recorded with ID: F{item.get_item_id()}")



def submit_lost_report(system):

    print("\n--- Select Report Type ---")
    print("1. Ordinary Lost Item")
    print("2. Important Document")

    report_choice = input("Enter report type: ").strip()

    if report_choice == "1":
        report_type = "Ordinary"

    elif report_choice == "2":
        report_type = "Important Document"

    else:
        raise ValueError("Invalid report type.")

    name = input("Reporter name: ")
    contact = input("Contact reference: ")
    category = input("Category: ")
    color = input("Color: ")
    last_seen = input("Last seen location: ")
    date = input("Lost date (DD-MM-YYYY): ")

    report = system.submit_lost_report(
        name, contact, category, color, last_seen, date, report_type
    )

    print(f"Lost report submitted with ID: R{report.get_report_id()}")
    print(f"Report type: {report_type}")
    print(f"Priority: {report.get_priority()}")



def view_records(system):
    items = system.get_found_items()
    reports = system.get_lost_reports()

    print("\n--- Found Items ---")
    if not items:
        print("No found items recorded.")
    for item in items:
        print(item)
        print()

    print("--- Lost Reports ---")
    if not reports:
        print("No lost reports submitted.")
    for report in reports:
        print(report)
        print(f"Report Type: {type(report).__name__}")
        print(f"Priority: {report.get_priority()}")
        print()


def find_matches(system):
    report_id = strip_prefix(input("Enter lost report ID: "), "R")
    report = system.find_report(report_id)
    if report is None:
        raise ValueError("Lost report not found.")

    matches = system.find_possible_matches(report)
    print(f"\n--- Possible Matches for R{report_id} ---")
    if not matches:
        print("No possible matches found.")
    for item in matches:
        print(item.match_summary(report))
        print()


def submit_claim(system):
    report_id = strip_prefix(input("Enter report ID: "), "R")
    item_id = strip_prefix(input("Enter found item ID: "), "F")
    claim = system.submit_claim(report_id, item_id)
    print(f"Generated claim ID: C{claim.get_claim_id()}")
    print(f"Claim C{claim.get_claim_id()} created with status: {claim.get_status()}.")


def review_claim(system):
    claim_id = strip_prefix(input("Enter claim ID: "), "C")
    claim = system.find_claim(claim_id)
    if claim is None:
        raise ValueError("Claim not found.")
    print(claim)

    if not claim.is_pending():
        raise ValueError(f"Claim C{claim_id} is no longer Pending.")

    decision = input("Desk decision (approve/reject): ").strip().lower()
    item, auto_rejected = system.review_claim(claim_id, decision)
    if decision == "approve":
        print(f"Claim C{claim_id} approved.")
        print(f"Item F{item.get_item_id()} status updated to Returned.")
        for c in auto_rejected:
            print(f"Claim C{c.get_claim_id()} automatically rejected "
                  f"(item already returned).")
    else:
        print(f"Claim C{claim_id} rejected.")


def view_claim_summary(system):
    print("\n--- Found Items Report ---")
    items = system.get_found_items()
    if not items:
        print("No found items recorded.")
    for item in items:
        print(item)
        print()

    summary, returned = system.get_claim_summary()
    print("--- Claim Summary ---")
    print(f"Pending: {summary['Pending']} | Approved: {summary['Approved']} "
          f"| Rejected: {summary['Rejected']}")
    print(f"Returned items: {returned}")


def view_history(system):
    print("\n--- Transaction History ---")
    history = system.get_transaction_history()
    if not history:
        print("No transactions yet.")
    for entry in history:
        print(entry)


def main():
    system = LostAndFoundSystem()

    try:
        system.load_data()
    except (ValueError, KeyError, TypeError, AttributeError) as error:
        print(f"Unable to load saved data: {error}")
        return

    while True:
        show_menu()
        choice = input("Enter choice: ").strip()

        try:
            if choice == "1":
                record_found_item(system)

            elif choice == "2":
                submit_lost_report(system)

            elif choice == "3":
                view_records(system)

            elif choice == "4":
                find_matches(system)

            elif choice == "5":
                submit_claim(system)

            elif choice == "6":
                review_claim(system)

            elif choice == "7":
                view_claim_summary(system)

            elif choice == "8":
                view_history(system)

            elif choice == "9":
                try:
                    system.save_data()
                    print("Data saved successfully.")
                    print("Goodbye.")
                    break

                except OSError as error:
                    print(f"Error saving data: {error}")

            else:
                print("Invalid choice. Please enter a number between 1 and 9.")

        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()