from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError


class TestStudentDetails(TransactionCase):



    def test_student(self):
        student = self.env['student.details'].create({
            'student_id': 101,
            'name': 'vriddhi',
            'email': 'vriddhi@example.com',
        })

        self.assertEqual(student.name, 'vddhi','wrong name')
        self.assertEqual(student.email, 'vriddhi@example.com','wrong email')


   