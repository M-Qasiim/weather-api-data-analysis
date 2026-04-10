import requests
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
import os

# Calculate dates
today = datetime.now()
week_ago = today - timedelta(days=7)

# Format dates for API (YYYY-MM-DD)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

# Get islamabad weather for past week
url = f"https://api.open-meteo.com/v1/forecast?latitude=32.9329&longitude=72.8539&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"

get_data = requests.get(url)
output = get_data.json()
print(output)

#'----------------------------------------------------------------------------------------------------'

# Extract the daily data
daily_data = output["daily"]

# Create a DataFrame 
#df is shortform for dataframe can use anything instead and pd is pandas
df = pd.DataFrame({
    'date': daily_data['time'],
    'max_temp': daily_data['temperature_2m_max'],
    'min_temp': daily_data['temperature_2m_min']
})

# Convert date strings to datetime
df['date'] = pd.to_datetime(df['date'])

print(df)

#using matplotlib to create a chart


plt.figure(figsize=(10, 6))
plt.plot(df['date'], df['max_temp'], marker='o', label='Max Temp')
plt.plot(df['date'], df['min_temp'], marker='o', label='Min Temp')


plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Islamabad Weather - Past 7 Days')
plt.legend()


plt.xticks(rotation=45)
plt.tight_layout()


plt.savefig('weather_chart.png')
plt.show()

#saving the data

if not os.path.exists('data'):
    os.makedirs('data')

# Save to CSV
df.to_csv('data/islamabad_weather.csv', index=False)
print("Data saved to data/islamabad_weather.csv")