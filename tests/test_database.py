
import unittest

from src.database.db import DATABASE_URL, Base
from src.models.task import Task


class TestDatabaseConfiguration(unittest.TestCase):

    def test_database_url(self):
        self.assertIn("sqlite", DATABASE_URL)

    def test_base_metadata_exists(self):
        self.assertIsNotNone(Base.metadata)

    def test_task_table_exists(self):
        self.assertIn("tasks", Base.metadata.tables)

    def test_task_columns_exist(self):

        columns = Task.__table__.columns.keys()

        self.assertIn("id", columns)
        self.assertIn("name", columns)
        self.assertIn("description", columns)
        self.assertIn("status", columns)
        self.assertIn("created_at", columns)


if __name__ == "__main__":
    unittest.main()
