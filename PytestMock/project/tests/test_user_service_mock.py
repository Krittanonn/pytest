# tests/test_user_service_mock.py
import pytest
from user_service import register_user

def test_register_user_success(mocker):
    # จำลอง send_email() ไม่ให้ทำงานจริง
    mock_send = mocker.patch("user_service.send_email", return_value=True)

    user = register_user("alice@example.com")

    # ตรวจสอบว่าข้อมูลผู้ใช้ถูกต้อง
    assert user["email"] == "alice@example.com"
    assert user["status"] == "registered"

    # ตรวจสอบว่ามีการเรียก send_email() จริง 1 ครั้ง
    mock_send.assert_called_once_with(
        "alice@example.com", "Welcome", "Thank you for registering!"
    )

def test_register_invalid_email(mocker):
    # mock send_email อีกครั้ง เพื่อให้แน่ใจว่าไม่ถูกเรียก
    mock_send = mocker.patch("user_service.send_email")

    with pytest.raises(ValueError, match="Invalid email"):
        register_user("invalid_email")

    # ยืนยันว่า send_email() ไม่ถูกเรียกเลย
    mock_send.assert_not_called()