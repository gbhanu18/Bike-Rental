# Bike Rental Demand Prediction

Analysis and prediction of daily and hourly bike rental demand using the bike sharing dataset.

## Objective
Understand what drives bike rental demand (weather, season, time of day, working day) and build models to predict total rentals.

## Dataset
- `bike_day_clean.csv`: daily rentals
- `bike_hour_clean.csv`: hourly rentals
- Features include temperature, humidity, windspeed, season, weather, holiday and working day.

## Approach
1. Data cleaning and preprocessing
2. Exploratory data analysis (trends by season, hour, weather)
3. Feature engineering
4. Model building and evaluation: [list your models]

## Key Findings
- [e.g. Rentals peak at 8 AM and 5-6 PM on working days]
- [e.g. Temperature is positively correlated with demand]
- [Best model and its R² / RMSE]

## Tech Stack
Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, Jupyter Notebook
## Power BI Dashboard
![Dashboard Overview](dashboard-page1.png)
![Detailed Analysis](dashboard-page2.png)

### Key Insights
- Demand peaks at 8 AM and 5-6 PM on working days (commuter pattern)
- About 81% of rentals come from registered riders and 19% from casual riders
- Summer and Fall have the highest demand, and light rain or snow the lowest
- Forecast model MAE is 474 rentals per day
## How to Run
1. Clone the repo
2. Install dependencies: `pip install pandas numpy matplotlib seaborn scikit-learn`
3. Open `PRCP-1018-BikeRental.ipynb` in Jupyter and run all cells
## Dashboard
Live dashboard: https://gbhanu18.github.io/bike-rental-dashboard/
## Project website
Live Website: https://bike-rental-demand-predictor18.streamlit.app/
