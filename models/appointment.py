class Appointment:
    def __init__(self, id, date, price, status, queue_number, patientID, pricing_policy_ID):
        self.id = id
        self.date = date
        self.price = price
        self.status = status
        self.queue_number = queue_number
        self.patientID = patientID
        self.pricing_policy_ID = pricing_policy_ID