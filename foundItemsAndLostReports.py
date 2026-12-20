#Group members:
# Name : Juri Ahmed | ID: 4510502
# Name : Zaina Eyad | ID: 252610330
# Name : Shahad Mohamed | ID: 4510002

from datetime import datetime

class FoundItems:
    __id_counter = 101
    def __init__(self,category, color, found_location, found_date, status= "Available", item_id=None):
        self.__category = category
        self.__color = color
        self.__found_location = found_location
        self.__found_date = found_date
        self.__status = status

        self.set_category(category)
        self.set_color(color)
        self.set_found_location(found_location)
        self.set_found_date(found_date)
        self.set_status(status)

        if item_id is None:
            self.__item_id = FoundItems.__id_counter
            FoundItems.__id_counter += 1
        else:
            self.__item_id = item_id
            FoundItems.__id_counter = max(
                FoundItems.__id_counter, item_id + 1
            )



    def get_item_id(self):
        return self.__item_id

    def get_category(self):
        return self.__category

    def get_color(self):
        return self.__color

    def get_found_location(self):
        return self.__found_location

    def get_found_date(self):
        return self.__found_date

    def get_status(self):
        return self.__status



    def set_category(self, category):
        if not isinstance(category, str) or not category.strip():
            raise ValueError("Category cannot be empty")
        self.__category = category

    def set_color(self, color):
        if not isinstance(color, str) or not color.strip():
            raise ValueError("Color cannot be empty")
        self.__color = color

    def set_found_location(self, found_location):
        if not isinstance(found_location, str) or not found_location.strip():
            raise ValueError("Found location cannot be empty")
        self.__found_location = found_location

    def set_found_date(self, found_date):
        try:
            datetime.strptime(found_date, "%d-%m-%Y")
        except (ValueError, TypeError):
            raise ValueError("Invalid date. Use DD-MM-YYYY")
        self.__found_date = found_date

    def set_status(self, status):
        if status not in ["Available", "Returned"]:
            raise ValueError("Invalid item status")
        self.__status = status

    def is_available(self):
            return self.__status == "Available"

    def mark_returned(self):
            if not self.is_available():
                raise ValueError("This item has already been returned.")
            self.__status = "Returned"


    def matched_fields(self, report):
        matched = []
        if self.__category.strip().lower() == report.get_category().strip().lower():
            matched.append("Category")
        if self.__color.strip().lower() == report.get_color().strip().lower():
            matched.append("Color")
        if self.__found_location.strip().lower() == report.get_last_seen().strip().lower():
            matched.append("Location")
        return matched

    def match_summary(self, report):
        matched = self.matched_fields(report)
        return (f"Item ID: F{self.__item_id} | {self.__category} | {self.__color} | {self.__found_location}\n"
                f"Matched fields: {', '.join(matched)}\n"
                f"Status: {self.__status}")

    def to_dict(self):
        return {
            "item_id": self.__item_id,
            "category": self.__category,
            "color": self.__color,
            "found_location": self.__found_location,
            "found_date": self.__found_date,
            "status": self.__status
        }

    def __str__(self):
        return (f"Item ID: F{self.__item_id} | {self.__category} | "
                f"{self.__color} | {self.__found_location}\n"
                f"Status: {self.__status}")




class LostReport:
    __id_counter = 201

    def __init__(self, reporter_name, contact_reference, category, color, last_seen, lost_date, report_id=None):
        self.__reporter_name = reporter_name
        self.__contact_reference = contact_reference
        self.__category = category
        self.__color = color
        self.__last_seen = last_seen
        self.__lost_date = lost_date

        self.set_reporter_name(reporter_name)
        self.set_contact_reference(contact_reference)
        self.set_category(category)
        self.set_color(color)
        self.set_last_seen(last_seen)
        self.set_lost_date(lost_date)

        if report_id is None:
            self.__report_id = LostReport.__id_counter
            LostReport.__id_counter += 1
        else:
            self.__report_id = report_id
            LostReport.__id_counter = max(
                LostReport.__id_counter, report_id + 1
            )

    def get_report_id(self):
        return self.__report_id

    def get_reporter_name(self):
        return self.__reporter_name

    def get_contact_reference(self):
        return self.__contact_reference

    def get_category(self):
        return self.__category

    def get_color(self):
        return self.__color

    def get_last_seen(self):
        return self.__last_seen

    def get_lost_date(self):
        return self.__lost_date

    def get_priority(self):
        return "Normal"

    def set_reporter_name(self, reporter_name):
        if not isinstance(reporter_name, str) or not reporter_name.strip():
            raise ValueError("Reporter name cannot be empty")
        self.__reporter_name = reporter_name

    def set_contact_reference(self, contact_reference):
        if not isinstance(contact_reference, str) or not contact_reference.strip():
            raise ValueError("Contact reference cannot be empty")
        self.__contact_reference = contact_reference

    def set_category(self, category):
        if not isinstance(category, str) or not category.strip():
            raise ValueError("Category cannot be empty")
        self.__category = category

    def set_color(self, color):
        if not isinstance(color, str) or not color.strip():
            raise ValueError("Color cannot be empty")
        self.__color = color

    def set_last_seen(self, last_seen):
        if not isinstance(last_seen, str) or not last_seen.strip():
            raise ValueError("Last seen location cannot be empty")
        self.__last_seen = last_seen

    def set_lost_date(self, lost_date):
        try:
            datetime.strptime(lost_date, "%d-%m-%Y")
        except (ValueError, TypeError):
            raise ValueError("Invalid date. Use DD-MM-YYYY")
        self.__lost_date = lost_date

    def to_dict(self):
        return {
            "report_id": self.__report_id,
            "reporter_name": self.__reporter_name,
            "contact_reference": self.__contact_reference,
            "category": self.__category,
            "color": self.__color,
            "last_seen": self.__last_seen,
            "lost_date": self.__lost_date,
            "report_type": "Ordinary"
        }


    def __str__(self):
        return (f"Report ID: R{self.__report_id} | {self.__reporter_name} | {self.__contact_reference}\n"
                f"Item: {self.__category} | {self.__color} | {self.__last_seen}\n"
                f"Lost date: {self.__lost_date}")
        