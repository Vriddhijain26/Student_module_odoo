from odoo import fields, models,api

import logging


logger = logging.getLogger(__name__)

class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"




    @api.onchange('product_template_id',"product_uom_qty")
    def _onchange_order_line(self):
            # import pdb;pdb.set_trace()
            product_category = self.product_template_id.categ_id
            if self.product_uom_qty > 10.00 and product_category.name == "Electronics":
                self.discount = 15.00

            elif self.product_uom_qty > 10.00:
                self.discount = 10.00

            elif product_category.name == "Electronics":
                self.discount = 5.00
 
            else:
                self.discount=0.00



class SaleOrderLie(models.Model):
    _inherit = "res.partner"

    vip = fields.Boolean(string="VIP")



class SaleOrder(models.Model):
    _inherit = "sale.order"

    @api.onchange("partner_id")
    def _compute_amounts(self):
        # import pdb;pdb.set_trace()
        super()._compute_amounts()
        logger.info(f"amount is...........{self.partner_id.vip}")
        if self.partner_id.vip==True:
            self.amount_total -= (5/100)*self.amount_total
            logger.info(f"amount is...........{self.amount_total}")

    
    

    def _compute_tax_totals(self):
        super()._compute_tax_totals()
        # import pdb;pdb.set_trace()
        self.tax_totals['total_amount_currency'] = self.amount_total
 





    






