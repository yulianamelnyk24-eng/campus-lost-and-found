import sqlite3


class NotFound(Exception):
    pass


class NotAllowed(Exception):
    pass


class MissingInformation(Exception):
    pass


def submit_claim(db_path, student_id, found_item_id, supporting_information):
    """UC3 Submit Claim: validate and store a claim."""

    if not supporting_information or not supporting_information.strip():
        raise MissingInformation("Supporting information is required")

    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")

    try:
        with db:
            student = db.execute(
                "SELECT * FROM students WHERE id = ?",
                (student_id,)
            ).fetchone()

            if student is None:
                raise NotFound("Student not found")

            found_item = db.execute(
                "SELECT * FROM found_items WHERE id = ?",
                (found_item_id,)
            ).fetchone()

            if found_item is None:
                raise NotFound("Found item not found")

            approved_claim = db.execute(
                """
                SELECT * FROM claims
                WHERE found_item_id = ? AND status = 'Approved'
                """,
                (found_item_id,)
            ).fetchone()

            if approved_claim is not None:
                raise NotAllowed(
                    "This found item already has an approved claim"
                )

            cursor = db.execute(
                """
                INSERT INTO claims
                    (student_id, found_item_id,
                     supporting_information, status)
                VALUES (?, ?, ?, 'Submitted')
                """,
                (student_id, found_item_id, supporting_information.strip())
            )

            claim = db.execute(
                "SELECT * FROM claims WHERE id = ?",
                (cursor.lastrowid,)
            ).fetchone()

            # Simulate the email notification.
            print(
                "Notification requested for administrator:",
                f"New claim #{claim['id']}"
            )

            return dict(claim)

    except sqlite3.IntegrityError as error:
        raise NotAllowed(
            "The claim could not be saved because of a database constraint"
        ) from error

    finally:
        db.close()