# weather-dashboard-toy

Interactive dashboard visualizing local weather across California, built with
[Streamlit](https://streamlit.io) and free open weather data from
[Open-Meteo](https://open-meteo.com) (no API key required).

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

Then open http://localhost:8501 in your browser.

## Project structure

```
app.py                  # Streamlit UI: layout, charts, metrics
src/locations.py         # California city coordinates (add cities here)
src/weather_client.py    # Open-Meteo API client + weather code lookup
requirements.txt
```

## Extending

- Add more cities: append a `Location` entry in `src/locations.py`.
- Add another data source (e.g. air quality, NWS alerts): create a new
  client module in `src/` following the shape of `weather_client.py`, then
  wire it into `app.py`.
