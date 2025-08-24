from odoo import models, fields, api

class StudentManagementWizard(models.Model):
    _name = 'student.management.wizard'
    _description = 'Student Management Wizard'

    student_id = fields.Many2one('student.details', string='Student')

    new_branch = fields.Char(string='Update Branch')
    new_year = fields.Char(string='Update Year')
    hobby = fields.Char(string="Hobby")

    def action_update_student(self):
        self.student_id.write({ 'branch':  self.new_branch, 'year':  self.new_year,'hobby': self.hobby,})
        return {'type': 'ir.actions.act_window_close'}
