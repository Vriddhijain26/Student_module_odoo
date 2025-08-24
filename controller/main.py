from odoo import http
from odoo.http import request
from werkzeug.security import generate_password_hash, check_password_hash
import json

class MyController(http.Controller):
    @http.route('/my_custom_route', type='http', auth='public')
    def my_method(self):
        return "Hello from my controller!"



    @http.route('/my_json_route', type='json', auth='public',methods=['POST'])
    def Student_Controller(self):
        data = request.httprequest.json
        return {
            'status': 'OK',
            'message': 'Data received',
            'data': data
        }

    
    @http.route('/my_json_route/controller', type='json', auth='public',methods=['POST'])
    def json_Controller(self):
        user_name=request.env.user.name
        # data = request.httprequest.json
        
        return {
            'status': 'Success',
            'message': 'Data received',
            'username':user_name,
            # 'data': data
        }
    
    @http.route('/my_module/create_record', type='json', auth='public', methods=['POST'])
    def create_record(self):
            data = json.loads(request.httprequest.data)
            model_name = data.get('model')
            values = data.get('values')
        
            record = request.env[model_name].create(values)
            return {'success': True, 'id': record.id}


    @http.route('/my/data', type='http', auth='public', methods=['GET'])
    def get_all_data(self):
        records = request.env['student.details'].search([])
        data = []
        for record in records:
            data.append({
                'id': record.id,
                'name': record.name,
            })
        return json.dumps(data)
    



    @http.route('/api/login', type='json', auth='public', methods=['POST'], csrf=False)
    def login(self ,**kw):
        import pdb;pdb.set_trace()
        # data = json.loads(request.httprequest.data)
        username = data.get("username")
        password = data.get("password")
        if not username:
            return {"message":"username should not be empty"}
        elif not password:
            return {"message":"password should not be empty"}

        try:
            user_name = request.env['res.users'].search([('login', '=', username)], limit=1)
            if not user_name:
                return {"message":"Invalid username"}
            else:
                credential = {'login': username, 'password': password, 'type': 'password'}
                user=request.session.authenticate(request.db, credential)
                if user:
                    return {'message': "Login Sucessful",'status': 200}
                else:
                    return {'success': False, 'error': 'Invalid credentials'}
        except Exception as e:
            return {'success': False, 'error': str(e)}
        


    @http.route('/my_route', type='http', auth='public', methods=['GET'])
    def my_method(self, **kw):
        param1 = request.params.get('param1')
        param2 = request.params.get('param2')

        result = f"Param1: {param1}, Param2: {param2}"
        return result




    @http.route('/my/endpoint', type='json', auth='public', methods=['POST'], csrf=False)
    def my_endpoint(self):
        data = request.jsonrequest
        name = data.get('name')
        age = data.get('age')
        # Process the data
        return {'status': 'success', 'message': f'Received data for {name}, age {age}'}
    


    # @http.route('/apilogin', type='http', auth='public', methods=['POST'], csrf=False)
    # def login(self ,**kw):
    #     # import pdb;pdb.set_trace()
    #     data = request.httprequest.data
    #     username = data.get("username")
    #     password = data.get("password")
    #     # user = request.env['res.users'].sudo().search([('login', '=', username)], limit=1)
    #     try:
    #         credential = {'login': username, 'password': password, 'type': 'password'}
    #         user=request.session.authenticate(request.db, credential)
    #         if user:
    #             return f"Param1: {user}"
    #     except Exception as e:
    #         return f"'success': False, 'error': str(e)"
        











