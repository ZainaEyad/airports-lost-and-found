#Group members:
# Name : Juri Ahmed | ID: 4510502
# Name : Zaina Eyad | ID: 252610330
# Name : Shahad Mohamed | ID: 4510002

from foundItemsAndLostReports import LostReport

class ImportantDocumentReport(LostReport):

    def get_priority(self):
        return "High"

    def to_dict(self):
        data = super().to_dict()
        data["report_type"] = "Important Document"
        return data