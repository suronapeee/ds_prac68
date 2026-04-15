from fastapi import FastAPI, Form       # ✅ added Form and Request for HTML form support
from fastapi.responses import HTMLResponse         # ✅ added for returning HTML page
from pydantic import BaseModel
import pickle

## FastAPI object
app = FastAPI()

## Pydantic model for JSON input
class model_input(BaseModel):
    pregnancies : int
    Glucose : int
    BloodPressure : int
    SkinThickness : int
    Insulin : int
    BMI : float
    DiabetesPedigreeFunction : float
    Age : int

## Load model
#diabetes_model = pickle.load(open('diabetes_model.sav', 'rb'))
with open("diabetes_model.sav", "rb") as f:
    diabetes_model = pickle.load(f)

# ✅✅✅ ADDED: serve HTML form page at GET /
@app.get("/", response_class=HTMLResponse)
def form_page():
    # ✅ This loads and returns the HTML file so the user can submit data
    with open("form.html", "r", encoding="utf-8") as f:               # ✅ added: read HTML form file
        return f.read()


## Existing JSON POST endpoint — unchanged
@app.post('/diabetes_prediction')
def diabetes_predd(input_parameters : model_input):

    input_dictionary = input_parameters.model_dump()

    preg = input_dictionary['pregnancies']
    glu = input_dictionary['Glucose']
    bp = input_dictionary['BloodPressure']
    skin = input_dictionary['SkinThickness']
    insulin = input_dictionary['Insulin']
    bmi = input_dictionary['BMI']
    dpf = input_dictionary['DiabetesPedigreeFunction']
    age = input_dictionary['Age']

    input_list = [preg, glu, bp, skin, insulin, bmi, dpf, age]

    prediction = diabetes_model.predict([input_list])

    if prediction[0] == 0:
        return 'The person is not diabetic'
    else:
        return 'The person is diabetic'


# ✅✅✅ ADDED: POST endpoint for HTML Form submissions
@app.post("/diabetes_prediction_form")        # ✅ new endpoint dedicated to HTML forms
def diabetes_prediction_form(
    Pregnancies: int = Form(...),             # ✅ extract form fields using Form()
    Glucose: int = Form(...),
    BloodPressure: int = Form(...),
    SkinThickness: int = Form(...),
    Insulin: int = Form(...),
    BMI: float = Form(...),
    DiabetesPedigreeFunction: float = Form(...),
    Age: int = Form(...)
):

    # ✅ Build input list for model
    input_list = [
        Pregnancies, Glucose, BloodPressure, SkinThickness,
        Insulin, BMI, DiabetesPedigreeFunction, Age
    ]

    # ✅ Predict
    prediction = diabetes_model.predict([input_list])

    # ✅ Return prediction inside HTML page
    result = "The person is not diabetic" if prediction[0] == 0 else "The person is diabetic"

    return HTMLResponse(
        content=f"""
<html>
<body>
    <h2>Prediction Result</h2>
    <p>{result}</p>
    <a href="/">Back to Form</a>
</body>
</html>
""",
        status_code=200
    )



