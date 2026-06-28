from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

cities = pd.read_csv("Data\City.txt")

@app.route("/")
def home():
    return render_template("home.html", data=cities.to_html())

@app.route("/api/v1/<city>/<date>")
def about(city, date):
    filename = "Data\\"+city+".txt"
    df = pd.read_csv(filename,skiprows=1)
    temperature_max = df.loc[df['Date']== date]['TempMax'].squeeze()
    temperature_min = df.loc[df['Date']== date]['TempMin'].squeeze()
    return {"City No": city,
             "Date": date,
             "Temperature Max": temperature_max,                                    
             "Temperature min": temperature_min
             }

@app.route("/api/v1/<city>")
def all_data(city):
     filename = "Data\\"+city+".txt"
     df = pd.read_csv(filename,skiprows=1)
     result = df.to_dict(orient="records")
     return result

@app.route("/api/v1/yearly/<city>/<year>")
def yearly(city,year):
    filename = "Data\\"+city+".txt"
    df = pd.read_csv(filename,skiprows=1)
    df["Date"] = df["Date"].astype(str)
    result = df[df["Date"].str.endswith(str(year))].to_dict(orient="records")
    return result


if __name__ == "__main__":
    app.run(debug=True, port= 5001)