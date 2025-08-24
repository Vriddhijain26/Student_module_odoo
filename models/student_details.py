from odoo import models, fields,api
from odoo.exceptions import UserError, ValidationError
from datetime import date
from dateutil.relativedelta import relativedelta


import logging


logger = logging.getLogger(__name__)


class StudentName(models.Model):
 
   _name = 'student.details'
   _rec_name = 'student_id'
   _inherit='mail.thread'
   _description = 'Student Detail'
   

   student_id=fields.Integer(string="student id")
   name=fields.Char(string='Name')
   email = fields.Char(string='Email')
   branch = fields.Char(string='Branch')
   age=fields.Integer(string="Age" , compute="_compute_age")
   year=fields.Char(string="year")
   phone_no=fields.Char(string="Phone No")
   gender=fields.Selection([('option1', 'Male'), ('option2', 'Female')],string="Gender")
   photos = fields.Binary(string="Photo")

   # _sql_constraints = [
   #      ('student_id_unique', 'UNIQUE (student_id)', 'student id must be unique.'),
   #  ]
   # _sql_constraints = [
   #      ('email_unique', 'UNIQUE (email)', 'email should be unique.'),
   #  ]
   # _sql_constraints = [
   #   ('student_id', 'CHECK(student_id > 0)', 'student id must be positive.'),
   #   ]

   # _sql_constraints = [
   #          ('name_not_null', "CHECK(length(name)>2)", "name length not be less than 2"),
   #      ]
   

   

   multiple_courses=fields.Many2many('student.courses',string="Multiple Courses")
   courses_id=fields.One2many('student.courses','relation_id',string="Course_id")
   students_coourses=fields.Many2one('student.courses',string="Students")
   
  
   amount=fields.Float(string="Amount",store=True)
   discount=fields.Float(string="Discount%")
   total_fees=fields.Float(string="Total Fees",compute="_compute_total", store=True)
   scholarship_status=fields.Selection([('applicable', 'Applicable'), ('notapplicable', 'NotApplicable')],string="status",compute="_compute_scholarship_status")
   scholarship_amount = fields.Float('Scholarship Amount')
   hobby = fields.Char(string="Hobby")
   birthdate=fields.Date(string="Birthdate")


   @api.model
   def student_email(self):
      today = date.today()
      template = self.env.ref('student_module.mail_template_student_details')
      students = self.env['student.details'].search([('birthdate', '=',today)]) 
      for student in students:
         template.send_mail(student.id, force_send=True)

         # self.message_post(subject='Indent Approved', body="hello", message_type="notification",
         #                      subtype_xmlid="mail.mt_note")



   # @api.constrains('email')
   # def check_email(self):
   #    # import pdb;pdb.set_trace()
   #    for rec in self:
   #       record=self.env['student.details'].search([('email', '=', rec.email),('id','!=',rec.id)])

   #       if record:
   #           raise ValidationError("email should be unique")


  # create method in many2one
   @api.model 
   def create(self, values): 
        default_course = self.env['student.courses'].create({'name': 'Default Course','dept':'Default dept','course_fees':'10'}) 
        values['students_coourses'] = default_course.id 
        logger.info(f"Creating : {values}") 
        return super(StudentName, self).create(values)


   def write(self,value):
     print("values of create method",value)
    #  value={'student_id':'4','name':'ghjk','branch':'cse'}
     rtn=super(StudentName,self).write(value)
     return rtn
   
   def copy(self, default=None):
      # import pdb;pdb.set_trace();
      return super(StudentName,self).copy(default=default)

   def unlink(self):
     rtn=super(StudentName,self).unlink()
     return rtn

   @api.model
   def name_create(self,name):
     print("values of create method",name)
     rtn=super(StudentName,self).create(name)
     return rtn
   
   @api.model
   def default_get(self,field_list={}):
      rtn=super(StudentName,self).default_get(field_list)
      # rtn={'email':'fghjkl@gmail.com'}
      return rtn
   

   
   def action_confirm(self):
      record_to_copy=self.env['student.details'].browse(4)
      logger.info(f"broswse record is..........{record_to_copy}")
      record_to_copy.copy()


   # SearchCount
   def action_confirm(self):
      for i in self:
        student_gender_count = self.env['student.details'].search_count([('gender', '=', 'option1')])
      print("count is......",student_gender_count)


   def action_confirm(self):
      for i in self:
        student_gender = self.env['student.details'].search([('id', '=', 4)])
      print(student_gender)
   
   #Read
   def action_confirm(self):
      for record in self:
        student_data =self.env['student.details'].read(['name'])
      print(student_data)
   

   @api.depends("amount")
   def _compute_total(self):
      for record in self:
         record.total_fees=(record.amount)-((record.amount*record.discount)/100)
    
   @api.depends("total_fees")
   def _compute_scholarship_status(self):
        for record in self:
            if record.total_fees> 90:
                record.scholarship_status = 'applicable'
            else:
                record.scholarship_status = 'notapplicable'
    
   # @api.constrains('name')
   # def _check_age(self):
   #      for record in self:
   #          if not record.name or len(record.name) < 2:
   #              raise ValidationError("lghjkl")
   

   @api.depends("birthdate")
   def _compute_age(self):
      today = date.today()
      for record in self:
         if record.birthdate:
               record.age = relativedelta(today, record.birthdate).years
         else:
               record.age = 0





   @api.onchange('student_id')
   def onchange_id(self):
    # import pdb;pdb.set_trace()
    logger.info("-----info---")
    logger.error("----error--")
    logger.warning("----warning------")
    logger.critical("----critical-----")

