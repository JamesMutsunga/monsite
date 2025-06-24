from flask import Flask, render_template,request,redirect, url_for
import test


app =Flask(__name__)

@app.route("/")
def bonjour():
    return render_template("index.html")


@app.route('/message')
def message():
    return render_template("message.html")

@app.route("/inserer_reserve",methods=['POST','GET'])

def insere():
    if request.method=='POST':
        nom = request.form["nom"]
        email = request.form["email"]
        numero = request.form["numero"]
        dateres = request.form["dateres"]
        # return render_template("inserer_produit.html",produit=produits)
        test.inserer_reserve(nom,email,numero,dateres)
        return redirect('/message')
  
if __name__ =='__main__':
    app.run(debug=True)