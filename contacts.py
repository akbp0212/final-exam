# Arshia Akbaripour
# الف) ساخت فایل و ذخیره اطلاعات سه نفر
try:
    with open("contacts.txt", "a", encoding="utf-8") as f:
        f.write("علیرضا کاظمی - 09121234567\n")
        f.write("نگار ایزدی - 09359876543\n")
        f.write("رضا عباسی - 09015554433\n")
    print("اطلاعات با موفقیت ذخیره شد.")
except OSError as e:
    print("خطا در نوشتن فایل:", e)

# ب) خواندن فایل و شمارش مخاطبان
try:
    with open("contacts.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()

    print("تعداد مخاطبان:", len(lines))
    print("لیست مخاطبان:")
    for line in lines:
        print(line.strip())  # strip برای حذف \n آخر خط

# ج) مدیریت خطاها
except FileNotFoundError:
    print("خطا: فایل contacts.txt پیدا نشد.")
except PermissionError:
    print("خطا: اجازه دسترسی به فایل را ندارید.")
except OSError as e:
    print("خطا در خواندن فایل:", e)
