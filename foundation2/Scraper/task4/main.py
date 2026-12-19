import requests
import csv

url = "https://archive-api.open-meteo.com/v1/archive"

hourly = [
    "temperature_2m",
    "relative_humidity_2m",
    "apparent_temperature",
    "precipitation",
    "weather_code",
    "cloud_cover",
    "wind_speed_10m",
    "wind_direction_10m",
    "shortwave_radiation_instant",
    "is_day"
]

daily = [
    "temperature_2m_mean",
    "temperature_2m_max",
    "temperature_2m_min",
    "precipitation_sum",
    "sunshine_duration"
]

def get_weather():
    params = {
        "latitude": 26.05942,
        "longitude": 119.198,
        "start_date": "2024-01-01",
        "end_date": "2024-12-31",
        "hourly": ",".join(hourly),
        "daily": ",".join(daily)
    }

    response = requests.get(url, params=params)
    data = response.json()

    return data

if __name__ == "__main__":
    data = get_weather()
    # print(data.keys())
    # weather = data["daily"]
    # print(type(weather))
    # print(weather.keys())
    # print(type(weather["time"]))
    # print(type(weather["temperature_2m_mean"]))
    # dict_keys(['time', 'temperature_2m_mean', 'temperature_2m_max',
    # 'temperature_2m_min', 'precipitation_sum', 'sunshine_duration'])
    # weather = data["daily"]
    # print(weather["time"][0])
    # print(weather["temperature_2m_mean"][0])
    # print(weather["temperature_2m_max"][0])
    # print(weather["temperature_2m_min"][0])
    for kind in ["hourly", "daily"]:
        weather = data[kind]
        fields = list(weather.keys())
        n = len(weather["time"])

        with open(kind+".csv", "w", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()

            for i in range(n):
                row = {}

                for field in fields:
                    row[field] = weather[field][i]

                writer.writerow(row)