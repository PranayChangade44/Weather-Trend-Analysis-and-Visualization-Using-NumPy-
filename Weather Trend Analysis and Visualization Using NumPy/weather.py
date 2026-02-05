import numpy as np
import matplotlib.pyplot as plt

# Total number of days (1 year)
days = 365

# Generate day numbers
day_numbers = np.arange(days)

# Generate synthetic temperature data (°C)
# Seasonal variation + random noise
temperature = 20 + 10 * np.sin(2 * np.pi * day_numbers / days) + np.random.normal(0, 2, days)

# Calculate 7-day moving average
window_size = 7
moving_average = np.convolve(
    temperature,
    np.ones(window_size) / window_size,
    mode='valid'
)

# Plot temperature data
plt.figure(figsize=(10, 5))
plt.plot(day_numbers, temperature, label="Daily Temperature")
plt.plot(day_numbers[window_size - 1:], moving_average, label="7-Day Moving Average")

plt.xlabel("Day")
plt.ylabel("Temperature (°C)")
plt.title("Weather Trend Analysis Over One Year")
plt.legend()
plt.show()
