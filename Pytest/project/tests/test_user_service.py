# tests/test_user_service.py
import pytest
from user_service import create_user, get_user, delete_user
from db import InMemoryDB

# Fixture สำหรับจำลองฐานข้อมูลใหม่ทุกครั้งก่อนทดสอบ
@pytest.fixture
def fake_db(monkeypatch):
    db = InMemoryDB()
    monkeypatch.setattr("user_service.db", db)
    return db

# ฟังก์ชันทดสอบการสร้างผู้ใช้
def test_create_user_success(fake_db):
    user = create_user(1, "Alice", "alice@example.com")
    assert user["name"] == "Alice"
    assert user["email"] == "alice@example.com"
    assert len(fake_db.all_users()) == 1

# ทดสอบข้อมูลไม่ถูกต้อง
@pytest.mark.parametrize(
    "name,email",
    [
        ("", "no_name@example.com"),
        ("Bob", "invalidemail"),
    ],
)
def test_create_user_invalid_data(fake_db, name, email):
    with pytest.raises(ValueError, match="Invalid user data"):
        create_user(1, name, email)

# ทดสอบกรณีผู้ใช้ซ้ำกัน
def test_create_duplicate_user(fake_db):
    create_user(1, "Alice", "alice@example.com")
    with pytest.raises(ValueError, match="User already exists"):
        create_user(1, "Alice", "alice@example.com")

# ทดสอบการดึงข้อมูลผู้ใช้
def test_get_user_success(fake_db):
    create_user(1, "Alice", "alice@example.com")
    user = get_user(1)
    assert user["name"] == "Alice"

# ทดสอบการลบผู้ใช้
def test_delete_user(fake_db):
    create_user(1, "Alice", "alice@example.com")
    assert delete_user(1) is True
    assert len(fake_db.all_users()) == 0

# ทดสอบกรณีผู้ใช้ไม่พบ
def test_get_user_not_found(fake_db):
    with pytest.raises(ValueError, match="User not found"):
        get_user(999)
