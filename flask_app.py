from flask import Flask, request, render_template
import pickle

from jinja2.lexer import integer_re

app = Flask(__name__)
model = pickle.load( open("ad_budget_trained_model.pkl", "rb"))
#print(model)



@app.route("/", methods=["GET","POST"])
def home_view():
    if request.method == "POST":
        tv_ad_budget = int(request.form["tv_ad_budget"])
        radio_ad_budget = int(request.form["radio_ad_budget"])
        newspaper_ad_budget = int(request.form["newspaper_ad_budget"])
        pred_sales = model.predict([[tv_ad_budget,radio_ad_budget,newspaper_ad_budget]])
        return render_template("ad_budget.html", pred_sales= round(pred_sales[0], 2)  )
    return render_template("ad_budget.html")

if __name__ == "__main__":
    app.run(debug=True)