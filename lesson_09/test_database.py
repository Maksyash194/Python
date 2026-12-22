from sqlalchemy import create_engine
import pytest

db_connection_string = "postgres://qa:skyqa@139.100.217.192:5432/x_clients"

db = create_engine(db_connection_string)

def test_db_connection():
    names = db.table_name()
    assert names[0] =='company'
