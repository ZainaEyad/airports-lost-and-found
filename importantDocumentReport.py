from foundItemsAndLostReports import LostReport

class ImportantDocumentReport(LostReport):

    def get_priority(self):
        return "High"

    def to_dict(self):
        data = super().to_dict()
        data["report_type"] = "Important Document"
        return data
