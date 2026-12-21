
import os
import tempfile
import unittest

from src.db import create_database, get_connection
from src.service import (
    submit_claim,
    NotFound,
    NotAllowed,
    MissingInformation
)


class TestSubmitClaim(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = os.path.join(
            self.temp_dir.name,
            "test_database.db"
        )
        create_database(self.db_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_successful_claim_submission(self):
        claim = submit_claim(
            self.db_path,
            1,
            1,
            "I can describe a unique keychain."
        )

        self.assertEqual(claim["status"], "Submitted")
        self.assertEqual(claim["student_id"], 1)
        self.assertEqual(claim["found_item_id"], 1)

    def test_missing_supporting_information(self):
        with self.assertRaises(MissingInformation):
            submit_claim(self.db_path, 1, 1, "")

    def test_nonexistent_student(self):
        with self.assertRaises(NotFound):
            submit_claim(
                self.db_path,
                999,
                1,
                "I can describe the item."
            )

    def test_item_already_has_approved_claim(self):
        db = get_connection(self.db_path)
        db.execute(
            """
            INSERT INTO claims (
                student_id,
                found_item_id,
                supporting_information,
                status
            )
            VALUES (1, 1, 'Existing approved claim', 'Approved')
            """
        )
        db.commit()
        db.close()

        with self.assertRaises(NotAllowed):
            submit_claim(
                self.db_path,
                1,
                1,
                "I can describe the item."
            )


if __name__ == "__main__":
    unittest.main()
