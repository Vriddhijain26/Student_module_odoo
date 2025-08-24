from odoo import models, fields,api
from odoo.exceptions import UserError, ValidationError




class PatientsDetails(models.Model):
 
   _name = 'patients.details'
   _description = 'Patients Detail'
   

   patient_name=fields.Char(string='Name',required=True)
   patient_email = fields.Char(string='Email',required=True)
   patient_phone = fields.Char(string='Phone',required=True)
   patient_gender=fields.Selection([('option1', 'Male'), ('option2', 'Female')],string="Gender",required=True)
   patient_age=fields.Integer(string="Age",required=True)
   patient_dob=fields.Date(string="DOB")
   company=fields.Many2one('res.company',string="Company",required=True)