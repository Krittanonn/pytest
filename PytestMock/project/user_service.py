# user_service.py
from notifier import send_email

def register_user(email):
    if "@" not in email:
        raise ValueError("Invalid email")

    # จำลองขั้นตอนบันทึกข้อมูลผู้ใช้
    user = {"email": email, "status": "registered"}

    # เรียกฟังก์ชันส่งอีเมล
    send_email(email, "Welcome", "Thank you for registering!")
    return user
