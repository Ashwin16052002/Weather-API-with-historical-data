# 🌦️ Weather API with Historical Data

A simple **REST API built with Flask** that provides historical weather data for different cities.

The application reads weather information stored in text files, processes the data using **Pandas**, and exposes multiple API endpoints to retrieve temperature information for a specific date, all available historical data, or data from a particular year.

## ✨ Features

* 🌍 Provides weather data for multiple cities
* 📅 Retrieve weather information for a specific date
* 📊 Retrieve complete historical weather data for a city
* 📆 Retrieve weather data for a specific year
* 🌡️ Provides maximum and minimum temperatures
* 🔌 REST API endpoints built with Flask
* 📄 Reads historical weather data from text files
* 🐼 Uses Pandas for data processing
* 🖥️ Includes a simple web homepage displaying available cities

The current implementation provides endpoints for individual dates, complete city data, and yearly historical data.

## 🛠️ Technologies Used

* **Python**
* **Flask** – Web framework used to create the API
* **Pandas** – Used to read and process historical weather data
* **HTML** – Used for the homepage template
* **CSV/TXT data files** – Used as the weather data source

## 📂 Project Structure

```text
Weather-API-with-historical-data/
│
├── Data/
│   ├── City.txt
│   └── <city>.txt
│
├── templates/
│   └── home.html
│
├── main.py
└── .gitignore
```

The repository currently contains a `Data` directory, a `templates` directory, and `main.py`.

## ⚙️ How It Works

```text
             Client
                │
                ▼
        Flask Web Server
                │
        ┌───────┼────────┐
        │       │        │
        ▼       ▼        ▼
     Specific   All    Yearly
       Date     Data     Data
        │       │        │
        └───────┼────────┘
                ▼
          Pandas Processing
                │
                ▼
        Historical Data Files
                │
                ▼
             JSON Response
```

### 1. Load City Data

When the application starts, it reads the list of cities from:

```text
Data/City.txt
```

using Pandas.

```python
cities = pd.read_csv("Data\City.txt")
```

The city information is then displayed on the homepage.

### 2. Read Historical Weather Data

For a requested city, the application loads the corresponding data file:

```text
Data/<city>.txt
```

The first row is skipped because the file contains an initial row before the actual weather data.

```python
df = pd.read_csv(filename, skiprows=1)
```

### 3. Process Weather Data

Pandas is used to filter the historical records based on the requested city, date, or year.

The data includes fields such as:

* Date
* Maximum Temperature
* Minimum Temperature

## 🔌 API Endpoints

The application provides four main routes.

### 🏠 Homepage

```http
GET /
```

Displays the available city data in an HTML table.

Example:

```text
http://127.0.0.1:5001/
```

---

### 🌡️ Get Weather for a Specific Date

```http
GET /api/v1/<city>/<date>
```

Returns the maximum and minimum temperature for a specific city and date.

Example:

```text
http://127.0.0.1:5001/api/v1/Paris/2020-01-01
```

Example response:

```json
{
    "City No": "Paris",
    "Date": "2020-01-01",
    "Temperature Max": 12,
    "Temperature min": 5
}
```

The endpoint extracts `TempMax` and `TempMin` for the requested date.

---

### 📊 Get All Historical Data for a City

```http
GET /api/v1/<city>
```

Returns all available weather records for the specified city.

Example:

```text
http://127.0.0.1:5001/api/v1/Paris
```

The response is returned as a JSON array containing the historical records.

---

### 📆 Get Weather Data for a Specific Year

```http
GET /api/v1/yearly/<city>/<year>
```

Returns all weather records for a specified city and year.

Example:

```text
http://127.0.0.1:5001/api/v1/yearly/Paris/2020
```

The application filters the `Date` column based on the requested year.

## 🚀 Installation

### Prerequisites

Make sure Python 3.x is installed.

Check your Python version:

```bash
python --version
```

### Clone the Repository

```bash
git clone https://github.com/Ashwin16052002/Weather-API-with-historical-data.git
```

Navigate into the project:

```bash
cd Weather-API-with-historical-data
```

### Install Dependencies

Install Flask and Pandas:

```bash
pip install flask pandas
```

If a dependency file is added later, you can use:

```bash
pip install -r requirements.txt
```

## ▶️ Running the Application

Start the Flask server:

```bash
python main.py
```

The application runs on:

```text
http://127.0.0.1:5001/
```

The port `5001` is configured directly in `main.py`.

## 🧪 Testing the API

You can test the API using:

* Web browser
* Postman
* cURL
* Python requests
* Any REST API client

### Example using cURL

```bash
curl http://127.0.0.1:5001/api/v1/Paris
```

For a specific date:

```bash
curl http://127.0.0.1:5001/api/v1/Paris/2020-01-01
```

For yearly data:

```bash
curl http://127.0.0.1:5001/api/v1/yearly/Paris/2020
```

## 📄 Data Format

The city-specific files contain historical weather information.

The application expects columns such as:

| Column    | Description                |
| --------- | -------------------------- |
| `Date`    | Date of the weather record |
| `TempMax` | Maximum temperature        |
| `TempMin` | Minimum temperature        |

The application uses these fields when processing API requests.

## 🧩 Main Components

### `main.py`

Contains the Flask application and API routes.

Responsibilities include:

* Starting the Flask server
* Loading city data
* Reading weather files
* Processing data using Pandas
* Returning JSON responses
* Rendering the homepage

### `Data/`

Contains the historical weather information used by the API.

The application dynamically loads the file corresponding to the requested city.

### `templates/`

Contains the HTML template used by the homepage.

## 💡 Example Workflow

Suppose the user wants historical weather data for a city.

```text
User
 │
 │ GET /api/v1/City/2020-01-01
 ▼
Flask API
 │
 ▼
Read Data/City.txt
 │
 ▼
Pandas DataFrame
 │
 ▼
Filter requested date
 │
 ▼
Extract TempMax & TempMin
 │
 ▼
JSON Response
```

## 🚀 Future Improvements

Possible improvements for future versions:

* [ ] Add proper error handling for invalid cities
* [ ] Return `404` responses when a city or date does not exist
* [ ] Validate API parameters
* [ ] Add Swagger/OpenAPI documentation
* [ ] Add more weather parameters
* [ ] Add average temperature calculations
* [ ] Add monthly weather statistics
* [ ] Add temperature visualization
* [ ] Add database support instead of text files
* [ ] Add automated API tests
* [ ] Add Docker support
* [ ] Add environment-based configuration
* [ ] Add CORS support
* [ ] Deploy the API to a cloud platform

## 📚 Learning Outcomes

This project demonstrates practical experience with:

* Python programming
* Flask REST API development
* REST endpoint design
* Pandas
* Data filtering and transformation
* JSON responses
* Historical data processing
* File-based data storage
* Basic web application development

## 👨‍💻 Author

**Ashwin V**

GitHub:
https://github.com/Ashwin16052002

LinkedIn:
https://www.linkedin.com/in/ashwin-v-5124992a9/

## 📜 License

This project is intended for educational and personal use.

---
