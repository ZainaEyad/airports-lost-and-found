#Group members:
# Name : Juri Ahmed | ID: 4510502
# Name : Zaina Eyad | ID: 252610330
# Name : Shahad Mohamed | ID: 4510002

class Claim:
    __id_counter = 301
    VALID_STATUSES = ["Pending", "Approved", "Rejected"]

    def __init__(self, report_id, item_id, status="Pending", claim_id= None):
        self.__report_id = report_id
        self.__item_id = item_id
        self.__status = status

        self.set_report_id(report_id)
        self.set_item_id(item_id)
        self.set_status(status)

        if claim_id is None:
            self.__claim_id = Claim.__id_counter
            Claim.__id_counter += 1
        else:
            self.__claim_id = claim_id
            Claim.__id_counter = max(
                Claim.__id_counter, claim_id + 1
            )


    def get_claim_id(self):
        return self.__claim_id

    def get_report_id(self):
        return self.__report_id

    def get_item_id(self):
        return self.__item_id

    def get_status(self):
        return self.__status


    def set_report_id(self, report_id):
        if not isinstance(report_id, int) or report_id <= 0:
            raise ValueError("Report ID must be a valid number")
        self.__report_id = report_id

    def set_item_id(self, item_id):
        if not isinstance(item_id, int) or item_id <= 0:
            raise ValueError("Item ID must be a valid number")
        self.__item_id = item_id

    def set_status(self, status):
        if status not in Claim.VALID_STATUSES:
            raise ValueError("Invalid claim status")
        self.__status = status

    def is_pending(self):
        return self.__status == "Pending"

    def approve(self):
        if not self.is_pending():
            raise ValueError("Only a pending claim can be approved")
        self.__status = "Approved"

    def reject(self):
        if not self.is_pending():
            raise ValueError("Only a pending claim can be rejected")
        self.__status = "Rejected"

    def to_dict(self):
        return {
            "claim_id": self.__claim_id,
            "report_id": self.__report_id,
            "item_id": self.__item_id,
            "status": self.__status
        }

    def __str__(self):
        return (f"Claim ID: C{self.__claim_id} | Report: R{self.__report_id} | Item: F{self.__item_id}\n"
                f"Status: {self.__status}")
