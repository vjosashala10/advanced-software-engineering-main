from course import Course
from student import Student
from reservation_service import ReservationService


def main():
    course = Course("Java Advanced", 10000, 1)
    service = ReservationService(course)
    print("Ana", service.reserve(Student("Ana", "STUDENT")))
    print("Ben", service.reserve(Student("Ben", "STANDARD")))
    print(service.messages[0])
    print("Pagesat në centë", service.charges)
    print("Vende të lira", course.seats)


if __name__ == "__main__":
    main()
