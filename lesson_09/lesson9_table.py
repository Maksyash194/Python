from sqlalchemy import create_engine
from sqlalchemy.sql import text

TABLE_NAME = "student"


class StudentsTable:
    __scripts = {
        "insert_new": text(
            f"INSERT INTO {TABLE_NAME}(\"user_id\") VALUES (:new_user_id)"),
        "select_by_id": text(
            f"SELECT user_id FROM {TABLE_NAME} WHERE user_id = :select_id"),
        "update_by_id": text(
            f"UPDATE {TABLE_NAME} SET level = :new_level WHERE user_id = :select_id"),
        "delete_by_id": text(
            f"DELETE FROM {TABLE_NAME} WHERE user_id = :id_to_delete"),
        "get_max_id": text(
            f"SELECT MAX(user_id) FROM {TABLE_NAME}")
    }

    def __init__(self, connection_string):
        self.__db = create_engine(connection_string)

    def create(self, user_id):
        self.__db.execute(self.__scripts["insert_new"], new_user_id=user_id)
        return user_id

    def get_by_id(self, user_id):
        return self.__db.execute(self.__scripts[
            "select_by_id"], select_id=user_id).fetchall()

    def update(self, user_id, new_level):
        self.__db.execute(
            self.__scripts["update_by_id"],
            select_id=user_id,
            new_level=new_level
        )

    def delete(self, user_id):
        self.__db.execute(
            self.__scripts["delete_by_id"],
            id_to_delete=user_id
        )

    def get_max_id(self):
        res = self.__db.execute(self.__scripts["get_max_id"]).fetchall()
        return res[0][0] if res and res[0][0] is not None else 0
