from odoo import fields, models

import logging


logger = logging.getLogger(__name__)

class CustomReport(models.Model):

     _inherit = "sale.order"

     def sale_report(self):
          logger.info("button is clicked")
          return self.env.ref("student_module.action_my_custom_quotation_report").report_action(self)