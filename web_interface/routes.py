from flask import render_template,request,jsonify,redirect,url_for
from web_interface.model import Club1

def register_routes(app,db):
    @app.route('/')
    def home():
        return render_template('index.html')
    
    @app.route('/data',methods = ['GET','POST'])
    def data():
        if request.method == 'GET':
            club = club.query.all()
            result = {"data":[item.to_dict() for item in club]}
            return jsonify(result)
        
    @app.route('/submit',methods = ['GET','POST'])
    def form():
        if request.method == 'POST':
            name = request.form.get('name')
            email = request.form.get('email')
            password = request.form.get('password')

            details = Club1(name = name, email= email,password = password)
            db.session.add(details)
            db.session.commit()
            print("DATA Submited")
            return redirect(url_for("data"))