from odoo import http
from odoo.http import request


class PatientPageController(http.Controller):
    @http.route('/patient_page', type='http', auth='user',website=True ,csrf=False)
    def registerstudent(self,**kw):
        return request.render("student_module.patient_page_template")
    
    
    @http.route('/patient/submit', type='http', auth='user',website=True ,csrf=False)
    def createstudent(self,**kw):
            user = request.env.user
            company_id = user.company_id.id

            request.env['patients.details'].sudo().create({
            'patient_name': kw.get('patient_name'),
            'patient_email': kw.get('patient_email'),
            'patient_phone':kw.get('patient_phone'),
            'patient_gender': kw.get('patient_gender'),
            'patient_dob': kw.get('patient_dob'),
            'company': company_id,
        })
            return http.Response('{"status":"ok"}', content_type='application/json')



    

