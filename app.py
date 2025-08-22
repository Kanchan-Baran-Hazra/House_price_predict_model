from flask import Flask,request,render_template,redirect,url_for,session
import pandas as pd
import numpy as np
import pickle

app=Flask(__name__)
app.secret_key='abcKanchan'

with open('model/Pricemodel.pkl','rb') as files:
    model=pickle.load(files)

@app.route('/',methods=['GET','POST'])
def home():
    if request.method=='POST':
        bhk=int(request.form.get('bhk'))
        city=request.form.get('city')
        bathroom=int(request.form.get('bathroom'))
        balcony=int(request.form.get('balcony'))
        status=request.form.get('status')

        citys=['Delhi','Hisar','Pune','Mumbai']
        staut=['Furnished','Semi-Furnished','Unfurnished']

        sample_data=np.array([[bhk,(citys.index(city))+1,bathroom,balcony,(staut.index(status))+1]])
        price=model.predict(sample_data)
        dic={'bhk':bhk,'city':city,'bathroom':bathroom,'balcony':balcony,'status':status,'price':round(int(price[0]), 2)}
        session['dic']=dic
        return redirect(url_for('dastboard'))
        
    return render_template('index.html')

@app.route('/dastboard')
def dastboard():
    return render_template('info.html',dic=session.get('dic'))

if __name__=='__main__':
    app.run(debug=True)