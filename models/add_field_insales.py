from odoo import fields, models

class SaleOrderInherit(models.Model):
    _inherit = "sale.order"

    student_field = fields.Char(string="Student Field")