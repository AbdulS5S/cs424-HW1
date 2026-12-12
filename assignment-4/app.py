import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.widgets import CheckButtons, RadioButtons

data = pd.read_csv("preped_data.csv")

locations = ["SCE - Pier Room", "SCE - Inner Circle", "Library - 1st Floor", "Library - 2nd Floor"]
times = ["9:00 AM", "2:00 PM", "4:00 PM"]
colors = ["blue", "orange", "green", "red"]

fig = plt.figure(figsize=(12, 7))

graph1 = plt.subplot(1, 2, 1)
graph2 = plt.subplot(1, 2, 2)

plt.subplots_adjust(bottom=0.35, wspace=0.4)

box = plt.axes([0.15, 0.03, 0.3, 0.2])
checks = CheckButtons(box, locations, [True, True, True, True])

box2 = plt.axes([0.65, 0.03, 0.2, 0.2])
buttons = RadioButtons(box2, ["All Times", "9:00 AM", "2:00 PM", "4:00 PM"])


def update(label):
    graph1.clear()
    graph2.clear()

    checked = checks.get_status()
    time = buttons.value_selected

    for i in range(len(locations)):
        if checked[i] == True:
            place = data[data["location"] == locations[i]]

            values = []

            for t in times:
                avg = place[place["time"] == t]["occupancy_percentage"].mean()
                values.append(avg)

            graph1.plot(times, values, marker="o", color=colors[i], label=locations[i])

            if time != "All Times":
                place = place[place["time"] == time]

            graph2.scatter(place["occupancy_percentage"], place["noise_score"], color=colors[i])

    if time != "All Times" and True in checked:
        graph1.axvline(time, color="gray", linestyle="--")

    graph1.set_title("Occupancy by Location and Time")
    graph1.set_xlabel("Time")
    graph1.set_ylabel("Average Occupancy (%)")
    graph1.set_ylim(0, 105)

    if True in checked:
        graph1.legend()

    graph2.set_title("Occupancy and Noise Level")
    graph2.set_xlabel("Occupancy (%)")
    graph2.set_ylabel("Noise Level")
    graph2.set_yticks([1, 2, 3], ["Quiet", "Medium", "Loud"])
    graph2.set_ylim(0.8, 3.2)
    graph2.set_xlim(0, 105)

    fig.canvas.draw_idle()


checks.on_clicked(update)
buttons.on_clicked(update)

update("")

plt.show()
