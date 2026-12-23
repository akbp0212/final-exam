# Arshia Akbaripour

class Student:
    # الف) سازنده کلاس
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []  # اولش لیست نمرات خالیه

    # ب) اضافه کردن نمره
    def add_grade(self, grade):
        if 0 <= grade <= 20:
            self.grades.append(grade)
        else:
            print("خطا: نمره", grade, "معتبر نیست. نمره باید بین 0 تا 20 باشد.")

    # ج) محاسبه میانگین
    def calculate_average(self):
        if len(self.grades) == 0:
            return None
        return sum(self.grades) / len(self.grades)

    # د) نمایش اطلاعات دانشجو
    def __str__(self):
        avg = self.calculate_average()
        if avg is None:
            avg_text = "هنوز نمره‌ای ثبت نشده"
        else:
            avg_text = f"{avg:.2f}"
        return f"نام: {self.name} | شماره دانشجویی: {self.student_id} | میانگین: {avg_text}"

    # ه) مقایسه دو دانشجو بر اساس میانگین
    def __eq__(self, other):
        avg1 = self.calculate_average()
        avg2 = other.calculate_average()

        if avg1 is None or avg2 is None:
            return False
        return avg1 == avg2


# و) تست برنامه
s1 = Student(" حامد سلطانی", "401123456")
s2 = Student("فرزاد محمدی", "401654321")

s1.add_grade(18)
s1.add_grade(15.5)
s1.add_grade(17)
s1.add_grade(25)  # برای تست نمره اشتباه

s2.add_grade(16)
s2.add_grade(19)
s2.add_grade(15.5)

print(s1)
print(s2)

if s1 == s2:
    print("میانگین دو دانشجو برابر است.")
else:
    print("میانگین دو دانشجو برابر نیست.")
