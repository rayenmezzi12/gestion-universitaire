import unittest

from src.student import create_student, search_student


class TestCreateStudent(unittest.TestCase):
    def test_create_student_with_valid_data(self):
        student = create_student("Ali Ben Salah", "ali@example.com")
        self.assertEqual(student["name"], "Ali Ben Salah")
        self.assertEqual(student["email"], "ali@example.com")

    def test_name_is_required(self):
        with self.assertRaises(ValueError):
            create_student("", "ali@example.com")

    def test_email_is_required(self):
        with self.assertRaises(ValueError):
            create_student("Ali Ben Salah", "")

    def test_email_is_normalized(self):
        student = create_student("Ali Ben Salah", " ALI@EXAMPLE.COM ")
        self.assertEqual(student["email"], "ali@example.com")

    def test_invalid_email_is_rejected(self):
        with self.assertRaises(ValueError):
            create_student("Ali Ben Salah", "invalid-email")

    def test_phone_is_optional_and_defaults_to_none(self):
        student = create_student("Ali Ben Salah", "ali@example.com")
        self.assertIsNone(student["phone"])

    def test_phone_is_trimmed_when_provided(self):
        student = create_student(
            "Ali Ben Salah", "ali@example.com", "  555-0100  "
        )
        self.assertEqual(student["phone"], "555-0100")

    def test_search_student_returns_matching_students(self):
        students = [
            {"name": "Ali Ben Salah"},
            {"name": "Sara Mansour"},
        ]
        self.assertEqual(
            search_student(students, "Ali"),
            [{"name": "Ali Ben Salah"}],
        )

    def test_search_student_returns_empty_list_when_no_match(self):
        students = [{"name": "Ali Ben Salah"}]
        self.assertEqual(search_student(students, "Sara"), [])

    def test_search_student_ignores_letter_case(self):
        students = [{"name": "Ali Ben Salah"}]
        self.assertEqual(
            search_student(students, "ali"),
            [{"name": "Ali Ben Salah"}],
        )


if __name__ == "__main__":
    unittest.main()
