import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("preped_data.csv")

locations = ["SCE - Pier Room", "SCE - Inner Circle", "Library - 1st Floor", "Library - 2nd Floor"]

times = ["9:00 AM", "2:00 PM", "4:00 PM"]

plt.figure(figsize=(12, 6))

plt.subplot(1, 2, 1)

for location in locations:
    place = data[data["location"] == location]
    values = []

    for time in times:
        time_data = place[place["time"] == time]
        avg = time_data["occupancy_percentage"].mean()
        values.append(avg)

    plt.plot(times, values, marker="o", label=location)

plt.xlabel("Time")
plt.ylabel("Average Occupancy (%)")
plt.title("Occupancy by Location and Time")
plt.ylim(0, 100)
plt.legend()

plt.subplot(1, 2, 2)

plt.scatter(data["occupancy_percentage"], data["noise_score"])

plt.xlabel("Occupancy (%)")
plt.ylabel("Noise Level")
plt.title("Occupancy and Noise Level")
plt.yticks([1, 2, 3], ["Quiet", "Medium", "Loud"])

plt.tight_layout()
plt.show()
