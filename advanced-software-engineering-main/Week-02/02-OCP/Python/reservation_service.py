from pricing_service import PricingService
from reservation import Reservation


class ReservationService:
    def __init__(self, course):
        self.course = course
        self.pricing = PricingService()
        self.charges = []
        self.rows = []
        self.messages = []

    def reserve(self, student):
        if self.course.seats <= 0:
            return "FULL"
        fee = self.course.fee
        total = self.pricing.price(student.plan, fee)
        self.charges.append(total)
        self.course.seats -= 1
        self.rows.append(Reservation(student.name, self.course.title, total))
        price = f"{total // 100},{total % 100:02d} €"
        self.messages.append(f"{student.name}, {self.course.title} u konfirmua për {price}")
        return "CONFIRMED"
