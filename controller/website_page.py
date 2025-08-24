from odoo import http
from odoo.http import request


class WebsitePageController(http.Controller):
    @http.route('/custom_page', type='http', auth='user',website=True ,csrf=False)
    def registerstudent(self,**kw):
        return request.render("student_module.custom_page_template")
    

    @http.route('/student/submit', type='http', auth='user',website=True ,csrf=False)
    def createstudent(self,**kw):
        request.env['student.details'].create({"name":kw.get("name"),
                                               "email":kw.get("email"),
                                               "year":kw.get("year"),
                                               "branch":kw.get("branch")})
        return request.render("student_module.thank_you_template")

    







