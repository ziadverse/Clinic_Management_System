class ClinicalNote:
    def __init__(self, id, appointmentID, date, chiefcomplaint, affected_body_part, diagnosis, treatment_plan, recovery_stage):
        self.id = id
        self.appointmentID = appointmentID
        self.date = date
        self.chiefcomplaint = chiefcomplaint
        self.affected_body_part = affected_body_part
        self.diagnosis = diagnosis
        self.treatment_plan = treatment_plan
        self.recovery_stage = recovery_stage