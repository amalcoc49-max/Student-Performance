from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# Load encoder & model
with open("artifacts/encoder.pkl", "rb") as f:
    encoder = pickle.load(f)

with open("artifacts/model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    # Get form data
    data = {
        "gender": request.form["gender"],
        "race/ethnicity": request.form["race"],
        "parental level of education": request.form["education"],
        "lunch": request.form["lunch"],
        "test preparation course": request.form["prep"]
    }

    # Convert to DataFrame
    df = pd.DataFrame([data])

    # Encode using saved encoder
    encoded = encoder.transform(df)
    encoded_df = pd.DataFrame(
        encoded,
        columns=encoder.get_feature_names_out(df.columns)
    )

    # Predict
    prediction = model.predict(encoded_df)[0]

    return render_template("index.html", prediction_text=f"Predicted Average Score: {round(prediction,2)}")

if __name__ == "__main__":
    app.run(debug=True)