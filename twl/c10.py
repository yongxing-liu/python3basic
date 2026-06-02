# -*- coding: utf-8 -*-

from markupsafe import escape

@api.route('/get',methods=['GET'])
def test_javascript_http():
    p = request.args.get('name')
    if p is None:
        return 'missing name parameter', 400
    return escape(p), 200

# flask

@api.route('/psw',methods=['GET'])
@auth.login_required
def get_psw():
    p = request.args.get('psw')
    if p is None:
        return 'missing psw parameter', 400
    r = generate_password_hash(p)
    return 'aaaaaa',200