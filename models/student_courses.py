from odoo import models, fields,api
from odoo.exceptions import ValidationError

class StudentCourse(models.Model):
   _name = 'student.courses'
   _description = 'Student Courses'
   

   name=fields.Char(string="Course Name",required=True)
   dept=fields.Char(string="Department",required=True)
   course_fees=fields.Integer(string="Course Fees")
   date_course=fields.Date(string="Date")
   
   relation_id=fields.Many2one('student.details')

   @api.constrains('course_fees')
   def _check_price_quantity(self):
        for record in self:
            if record.course_fees < 0:
                raise ValidationError("course fees must be positive.")





