import pandas as pd
import matplotlib.pyplot as plt
from peakweather.dataset import PeakWeatherDataset

# 1. Load PeakWeather dataset (this will download data if not present)
ds = PeakWeatherDataset(root="peakweather_data")

# 2. Get observations for station VEV, parameter "temperature"
#    The parameter name in PeakWeather is "temperature"
obs = ds.get_observations(
    stations="VEV", 
    parameters=["temperature"]
)

# obs is a pandas DataFrame (DatetimeIndex, MultiIndex columns: (station, parameter))
# If needed, you can flatten the MultiIndex
# For single station, obs["VEV", "temperature"] gives the time series
ts = obs[("VEV", "temperature")]

# 3. Convert timezone (if needed) — PeakWeather times are timezone-aware (UTC)
ts = ts.tz_convert(None)  # remove timezone for simplicity, or convert to local

# 4. Resample to monthly average
monthly_avg = ts.resample("M").mean()

# 5. Plot
plt.figure(figsize=(12, 5))
plt.plot(monthly_avg.index, monthly_avg.values, marker="o", linestyle="-")
plt.title("Average Monthly Temperature — Station VEV")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.grid(True, linestyle=":", linewidth=0.5)
plt.tight_layout()
plt.savefig("vev_avg_monthly_temp.png", dpi=150)
plt.show()
