from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# Load dataset
data = pd.read_csv("plant_growth_dataset.csv")


@app.route("/", methods=["GET", "POST"])
def home():
    crops = sorted(data['crop'].unique())
    stages = sorted(data['stage'].unique())

    if request.method == "POST":
        crop = request.form.get("crop")
        stage = request.form.get("stage")

        result = data[
            (data['crop'] == crop) &
            (data['stage'] == stage)
        ]

        if not result.empty:
            row = result.iloc[0]

            return render_template(
                "result.html",
                crop=crop,
                stage=stage,
                temperature=row['temperature'],
                water=row['water'],
                fertilizer=row['fertilizer'],
                pesticide=row['pesticide'],
                soil=row['soil'],
                duration=row['duration']
            )

    return render_template(
        "index.html",
        crops=crops,
        stages=stages
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)