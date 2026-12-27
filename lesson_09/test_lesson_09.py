import uuid
import pytest
from lesson9_table import StudentsTable

DB_URL = "postgresql://postgres:Nomad216@localhost:5432/QA"


def unique_user_id():
    return int(uuid.uuid4().hex[:6], 16)


@pytest.fixture
def db():
    return StudentsTable(DB_URL)


def test_add_student(db):
    user_id = unique_user_id()
    try:
        db.create(user_id)
        rows = db.get_by_id(user_id)
        assert len(rows) == 1, f"Ученик с user_id={
            user_id} не найдена после создания"
        assert rows[0]["user_id"] == user_id, f"id не совпал {
            user_id}, получили {rows[0]['user_id']}"
    finally:
        db.delete(user_id)


def test_update_student(db):
    user_id = unique_user_id()
    new_level = 99

    try:
        db.create(user_id)
        db.update(user_id, new_level)
        rows = db.get_by_id(user_id)
        assert len(rows) == 1
        assert rows[0]["user_id"] == user_id
    finally:
        db.delete(user_id)


def test_delete_student(db):
    user_id = unique_user_id()
    try:
        db.create(user_id)
        rows_before = db.get_by_id(user_id)
        assert len(rows_before) == 1, "Ученик создан до удаления"
        db.delete(user_id)
        rows_after = db.get_by_id(user_id)
        assert len(rows_after) == 0, f"Ученик с user_id={
            user_id} всё ещё существует после удаления"
    finally:
        try:
            db.delete(user_id)
        except Exception:
            pass
