
from flask import Flask, render_template

app = Flask(__name__)

instruments = {
    "stopwatch": "Stopwatch",
    "scale": "Measuring Scale",
    "protractor": "Protractor",
    "spring": "Spring Balance",
    "thermometer": "Thermometer"
}

@app.route("/")
def home():
    return render_template("index.html")
@app.route("/about")
def about():
    return render_template("index.html")

@app.route("/instruments")
def instrument_page():
    return render_template("index.hmtl")

@app.route("/instrument/<name>")
def instrument(name):
    if name not in instruments:
        return "Instrument not found", 404

    return render_template(
        "instrument.html",
        instrument=instruments[name],
        instrument_id=name
    )

if __name__ == "__main__":
    app.run(debug=True)
