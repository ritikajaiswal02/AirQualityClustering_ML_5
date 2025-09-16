from flask import Flask,request,render_template
from pickle import load
import warnings
warnings.filterwarnings("ignore")

app = Flask(__name__)

f = open("KMmodel.pkl","rb")
model = load(f)
f.close()

@app.route("/",methods=["GET","POST"])
def home():
	msg = "Enter value"
	if request.method=="POST":
		pm25 = int(request.form.get("pm25"))
		val = model.predict([[pm25]])

		match val[0]:
			case 0: msg = "Unhealthy"
			case 1: msg = "Good"
			case 2: msg = "Hazardous"
			case 3: msg = "Moderate"
			case 4: msg = "Hazardous"
			case 5: msg = "Unhealthy for Sensitive Groups"
		
	return render_template("home.html",msg=msg)

if __name__ == "__main__":
	app.run(debug=True,use_reloader=True)