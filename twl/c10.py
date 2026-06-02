# -*- coding: utf-8 -*-

@api.route('/get',methods=['GET'])
def test_javascript_http():
    p = request.args.get('name')
    if p is None:
        return 'Missing required parameter: name', 400
    return p,200

# flask

@api.route('/psw',methods=['GET'])
@auth.login_required
def get_psw():
    p = request.args.get('psw')
    if p is None:
        return 'Missing required parameter: psw', 400
    r = generate_password_hash(p)
    return 'aaaaaa',200