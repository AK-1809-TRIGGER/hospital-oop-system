from abc import ABC,abstractmethod
class Doctor(ABC):
    total_count = 0
    def __init__(self,name,experience,rating,license_no):
        self.name=name
        self._experience=experience
        self.__license= license_no
        self.rating=rating
        Doctor.total_count +=1
    @abstractmethod
    def calculate_fee(self):
        pass
    @abstractmethod
    def specialist_type(self):
        pass
    def show_info(self):
        return f"Dr. {self.name} | Experience: {self._experience} yrs | Rating: {self.rating}"

    @staticmethod
    def compare(doc1,doc2):
        if doc1.rating > doc2.rating:
            return f"{doc1.name} is better"
        if doc2.rating > doc1.rating:
            return f"{doc2.name} is better"
        return "Both doctors have the same rating"
    @classmethod
    def total_doctor(cls):
        return f"Total Doctors: {cls.total_count}"
    def __str__(self):
        return f"Dr. {self.name}| {self._experience} yrs exp"

'''General Doctor Class'''

class General_Doctor(Doctor):
    def __init__(self, name, experience, rating, license_no,Daily_Patient):
        super().__init__(name, experience, rating, license_no)
        self.Daily_Patient= Daily_Patient
        self.booked_today=0
    def calculate_fee(self):
        return 500
    def specialist_type(self):
        return "General Physician"
    def is_available(self):
        return self.booked_today< self.Daily_Patient
'''Specialist Doctor class For Particular Speciality Type'''
class Specialist(Doctor):
    def __init__(self, name, experience, rating,license_no,specialization):
        self.specialization=specialization
        super().__init__(name, experience, rating,license_no)
    def calculate_fee(self):
        return 1500 + (self._experience*100)#for extra charges of specialist acc. to their experience
    def specialist_type(self):
        return self.specialization
    #type of speciality
    def is_available(self):
        return True

'''Patient Class for checking doctor available, pay bills,  '''
class Patient():
    def __init__(self,name,age,medical_id):
        self.name=name
        self.__medical_id = medical_id
        self.age = age
        self.appointments=[]
    def book(self,doctor,date):
        appt = Appointment(doctor, self, date)
        appt.confirm()
        self.appointments.append(appt)
        return f"Appointment booked with Dr. {doctor.name}"


    def cancel(self,appointment):
        if appointment not in self.appointments or appointment.patient is not self:
            raise ValueError("Appointment does not belong to this patient")
        appointment.cancel()
        return "Appointment Cancelled"
    def pay_bill(self,doctor):
        fee=doctor.calculate_fee()
        return f"Paid ₹{fee} to Dr. {doctor.name}"

    @property
    def age(self):
        return self._age
    @age.setter
    def age(self,age):
        if not isinstance(age, int) or isinstance(age, bool) or not 0 <= age <= 120:
            raise ValueError("Enter a valid age (0–120)")
        self._age = age
    def __str__(self):
        return f"{self.name}"

''' Appointment Class to Book Appointment'''
class Appointment():
    def __init__(self,doctor,patient,date):
        self.doctor  = doctor
        self.patient = patient
        self.date    = date
        self.status  = "Pending"
    def confirm(self):
        if self.status != "Pending":
            raise ValueError("Only pending appointments can be confirmed")
        if not self.doctor.is_available():
            raise ValueError(f"Dr. {self.doctor.name} is not available!")
        if isinstance(self.doctor, General_Doctor):
            self.doctor.booked_today += 1
        self.status = "Confirmed"
        return f"Appointment confirmed!"
    def cancel(self):
        if self.status != "Confirmed":
            raise ValueError("Only confirmed appointments can be cancelled!")
        self.status = "Cancelled"
        if isinstance(self.doctor, General_Doctor):
            self.doctor.booked_today -= 1
    def show_info(self):
        return f"{self.patient.name}→Dr. {self.doctor.name} | {self.date}"
    def __str__(self):
        return f"Appointment: {self.status} | Date: {self.date}"


def main():
    # Create Doctors
    doc1 = General_Doctor("Sharma", 5, 4.5, "LIC123", 2)
    doc2 = Specialist("Mehta", 10, 4.8, "LIC456", "Cardiologist")

    # Create Patient
    p1 = Patient("Rahul", 25, "MID001")

    # Show Doctor Info
    print(doc1.show_info())
    print(doc2.show_info())

    # Compare Doctors
    print(Doctor.compare(doc1, doc2))

    # Book Appointment
    print(p1.book(doc1, "2026-05-05"))

    # Check Appointment
    appt = p1.appointments[0]
    print(appt.show_info())

    # Pay Bill
    print(p1.pay_bill(doc1))

    # Cancel Appointment
    print(p1.cancel(appt))
    print(appt)

    # Total Doctors
    print(Doctor.total_doctor())


if __name__ == "__main__":
    main()
