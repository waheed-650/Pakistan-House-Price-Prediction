# Pakistan House Price Prediction & Real Estate Analytics

A Machine Learning-powered desktop application for house price prediction and real estate market analytics in Pakistan.

The application combines a trained Random Forest Regression model with an interactive PySide6 dashboard to estimate property prices and explore real estate market data.

## Features

- **House Price Prediction:** Estimate property sale prices using property characteristics and location.
- **Location Autocomplete:** Search localities across five supported cities.
- **Automatic Coordinates:** Latitude and longitude are populated when a locality is selected.
- **Property Analytics:** Explore market insights through interactive charts.
- **Dashboard:** View project statistics and supported property categories.
- **Pakistan-themed Interface:** Custom banner featuring iconic Pakistani landmarks.
- **Windows Desktop Application:** Run the application using the packaged executable.

## Supported Cities

- Karachi
- Lahore
- Islamabad
- Rawalpindi
- Faisalabad

## Supported Property Types

- House
- Flat
- Upper Portion
- Lower Portion
- Farm House
- Room
- Penthouse

## Machine Learning Model

The project uses a Random Forest Regression model with a log-transformed target variable.

**Model evaluation:**

| Metric | Result |
|---|---:|
| R² Score | 82.76% |
| MAE | PKR 4,198,694.66 |
| RMSE | PKR 17,207,645.87 |

The model uses nine input features, including property type, city, province, locality, geographical coordinates, bedrooms, bathrooms, and area in Marla.

Model predictions are estimates based on the training dataset and should not be considered guaranteed market valuations.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- PyTorch-independent Random Forest implementation
- Joblib
- Matplotlib
- PySide6
- PyInstaller

## Project Structure

```text
Pakistan-House-Price-Prediction/
│
├── app/
│   ├── assets/
│   │   └── pakistan_banner.png
│   ├── main.py
│   ├── analytics_page.py
│   └── about_page.py
│
├── data/
│   ├── Property.csv
│   └── location_coordinates.csv
│
├── models/
│   └── house_price_model.pkl
│
├── dist/
│   └── HousePricePrediction/
│       ├── HousePricePrediction.exe
│       └── _internal/
│
├── house_price_prediction.ipynb
├── requirements.txt
└── README.md
```

## Run the Application from Source

1. Clone the repository:

```bash
git clone https://github.com/waheed-650/Pakistan-House-Price-Prediction.git
```

2. Open the project directory:

```bash
cd Pakistan-House-Price-Prediction
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Launch the application:

```bash
python app/main.py
```

## Windows Executable

A standalone Windows distribution is provided separately as:

`HousePricePrediction.exe`

Extract the complete Windows distribution ZIP before running the executable. Keep the `_internal` folder alongside the executable.

## Project Objective

This project demonstrates the practical application of Machine Learning in real estate price estimation, interactive data visualization, and desktop application development.

## Author

**Waheed Alam**

MS in Computer Science | Machine Learning

GitHub: https://github.com/waheed-650

---

*Developed as a practical Machine Learning and Python desktop application project.*