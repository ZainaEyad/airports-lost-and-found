#Group members:
# Name : Juri Ahmed | ID: 4510502
# Name : Zaina Eyad | ID: 252610330
# Name : Shahad Mohamed | ID: 4510002

from datetime import datetime
from foundItemsAndLostReports import FoundItems, LostReport
from claims import Claim
from importantDocumentReport import ImportantDocumentReport
import json


class LostAndFoundSystem:
    def __init__(self, airport_name="Airport"):
        self.__airport_name = airport_name
        self.__found_items = []
        self.__lost_reports = []
        self.__claims = []
        self.__history = []

    def get_airport_name(self):
        return self.__airport_name

    def get_transaction_history(self):
        return list(self.__history)

    def get_found_items(self):
        return list(self.__found_items)

    def get_lost_reports(self):
        return list(self.__lost_reports)

    def get_claims(self):
        return list(self.__claims)

    def __log(self, message):
        stamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.__history.append(f"[{stamp}] {message}")

    def find_item(self, item_id):
        for item in self.__found_items:
            if item.get_item_id() == item_id:
                return item
        return None

    def find_report(self, report_id):
        for report in self.__lost_reports:
            if report.get_report_id() == report_id:
                return report
        return None

    def find_claim(self, claim_id):
        for claim in self.__claims:
            if claim.get_claim_id() == claim_id:
                return claim
        return None


    def add_found_item(self, category, color, found_location, found_date):
        item = FoundItems(category, color, found_location, found_date)
        self.__found_items.append(item)
        self.__log(f"Found item F{item.get_item_id()} recorded")
        return item

    def submit_lost_report(self, reporter_name, contact_reference, category,
                               color, last_seen, lost_date, report_type="Ordinary"):

        if report_type == "Ordinary":
                report = LostReport(reporter_name, contact_reference, category,
                                    color, last_seen, lost_date)

        elif report_type == "Important Document":
            report = ImportantDocumentReport(
                reporter_name, contact_reference, category,
                color, last_seen, lost_date
            )

        else:
            raise ValueError("Invalid report type.")

        self.__lost_reports.append(report)

        self.__log(f"Lost report R{report.get_report_id()} submitted")

        return report

    def find_possible_matches(self, report):
        results = []
        for needed in (3, 2, 1):
            for item in self.__found_items:
                if item.is_available() and len(item.matched_fields(report)) == needed:
                    results.append(item)
        return results

    def submit_claim(self, report_id, item_id):
        report = self.find_report(report_id)
        item = self.find_item(item_id)
        if report is None:
            raise ValueError("Lost report not found.")
        if item is None:
            raise ValueError("Found item not found.")
        if not item.is_available():
            raise ValueError("This item has already been returned.")
        for c in self.__claims:
            if (c.get_report_id() == report_id and c.get_item_id() == item_id
                    and c.is_pending()):
                raise ValueError("A pending claim already exists for this report and item.")
        claim = Claim(report_id, item_id)
        self.__claims.append(claim)
        self.__log(f"Claim C{claim.get_claim_id()} created "
                   f"(R{report_id} -> F{item_id})")
        return claim


    def review_claim(self, claim_id, decision):
        claim = self.find_claim(claim_id)
        if claim is None:
            raise ValueError("Claim not found.")
        if decision not in ("approve", "reject"):
            raise ValueError("Decision must be approve or reject.")

        if decision == "reject":
            claim.reject()
            self.__log(f"Claim C{claim.get_claim_id()} rejected")
            return None, []

        item = self.find_item(claim.get_item_id())

        if item is None:
            raise ValueError("Found item not found.")

        if not claim.is_pending():
            raise ValueError("Only a pending claim can be approved.")

        if not item.is_available():
            raise ValueError("This item has already been returned.")

        claim.approve()
        item.mark_returned()

        self.__log(f"Claim C{claim.get_claim_id()} approved")
        self.__log(f"Item F{item.get_item_id()} marked Returned")

        auto_rejected = []
        for c in self.__claims:
            if (c is not claim and c.get_item_id() == claim.get_item_id()
                    and c.is_pending()):
                c.reject()
                auto_rejected.append(c)
                self.__log(f"Claim C{c.get_claim_id()} automatically rejected")
        return item, auto_rejected


    def get_claim_summary(self):
        summary = {"Pending": 0, "Approved": 0, "Rejected": 0}
        for claim in self.__claims:
            summary[claim.get_status()] += 1
        returned = sum(1 for item in self.__found_items
                       if item.get_status() == "Returned")
        return summary, returned

    def display_lost_reports(self):
        for report in self.__lost_reports:
            print(report)
            print(f"Priority: {report.get_priority()}")
            print()


    def save_data(self, filename="airport_data.json"):

        data = {
            "found_items": [
                item.to_dict() for item in self.__found_items
            ],

            "lost_reports": [
                report.to_dict() for report in self.__lost_reports
            ],

            "claims": [
                claim.to_dict() for claim in self.__claims
            ],

            "history": self.__history
        }

        with open(filename, "w") as file:
            json.dump(data, file, indent=4)


    def load_data(self, filename="airport_data.json"):

        try:
            with open(filename, "r") as file:
                data = json.load(file)

        except FileNotFoundError:
            print("No saved data found. Starting with an empty system.")
            return


        except (OSError, ValueError) as error:
            raise ValueError(f"Error loading saved data: {error}")

        self.__found_items = []
        self.__lost_reports = []
        self.__claims = []
        self.__history = []

        for item_data in data["found_items"]:
            item = FoundItems(
                item_data["category"],
                item_data["color"],
                item_data["found_location"],
                item_data["found_date"],
                item_data["status"],
                item_data["item_id"]
            )
            self.__found_items.append(item)

        for report_data in data["lost_reports"]:

            if report_data["report_type"] == "Important Document":
                report = ImportantDocumentReport(
                    report_data["reporter_name"],
                    report_data["contact_reference"],
                    report_data["category"],
                    report_data["color"],
                    report_data["last_seen"],
                    report_data["lost_date"],
                    report_data["report_id"]
                )

            else:
                report = LostReport(
                    report_data["reporter_name"],
                    report_data["contact_reference"],
                    report_data["category"],
                    report_data["color"],
                    report_data["last_seen"],
                    report_data["lost_date"],
                    report_data["report_id"]
                )

            self.__lost_reports.append(report)

        for claim_data in data["claims"]:
            claim = Claim(
                claim_data["report_id"],
                claim_data["item_id"],
                claim_data["status"],
                claim_data["claim_id"]
            )
            self.__claims.append(claim)

        self.__history = data["history"]
        print("Data loaded successfully.")