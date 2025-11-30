# Netflix Data Analysis – PyQt5 Application

A simple and attractive PyQt5 desktop application that analyzes a Netflix user dataset using Pandas and Matplotlib.  
The app loads the CSV automatically and provides quick visual insights through a clean GUI.

---

## Features

- Automatically loads `netflix_users.csv`
- Modern styled PyQt5 interface
- Uses Pandas for data processing
- Uses Matplotlib for charts
- Includes three analysis buttons:
  - Age Distribution
  - Subscription Type Count
  - Favorite Genre Count

---

## Dataset

Place this file in the same folder as your script:

```
netflix_users.csv
```

Required columns:

```
User_ID
Name
Age
Country
Subscription_Type
Watch_Time_Hours
Favorite_Genre
Last_Login
```

---

## Installation

Install dependencies:

```
pip install pandas matplotlib pyqt5
```

---

## How to Run

1. Ensure `Netflix_Data_Analysis.py` and `netflix_users.csv` are in the same directory.
2. Open a terminal in that directory.
3. Run the script:

```
python Netflix_Data_Analysis.py
```

---

## What You Learn

- Building desktop apps using PyQt5  
- Styling UI using Qt Style Sheets  
- Analyzing CSV data using Pandas  
- Plotting visualizations using Matplotlib  
- Structuring a small Python project  

---

## Future Improvements

- Watch-time distribution chart  
- Country-wise users chart  
- Embedded charts in the UI  
- Theme switcher (light/dark)  
- Data table viewer  
- Search/filter system  

---

## Author

**Gaurav Singh** 