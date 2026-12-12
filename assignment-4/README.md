# Assignment 4: Final Visualization System
## Task 1:
So for this assignment I decided to use the occupancy graph from Assignment 3 and also the scatter plot that I made in Assignment 2. Instead of having them separately I put both of them in the same window.

![Final Visualization](final.png)

I kept the checkboxes from Assignment 3 but changed it so they now work with both graphs. I also added buttons for selecting different times of the day.

![Time Selection](filter_time.png)

So when a time is selected there is a dashed line on the first graph showing the selected time and the second graph only shows the data from that time. I decided to keep the lines on the first graph so we can still see how occupancy changes throughout the day.

![Location and Time Selection](filter_both.png)

We can also use both of these options together as shown in the picture above.

### Changes from Assignment 3
From my evaluation in Assignment 3 all 10 participants were faster with the interactive version. Also a few participants mentioned how having all four lines sometimes made it harder to focus on the locations they actually needed.

So because of this I decided to keep the option of hiding locations but also made it work for both graphs. Other than that I made it so each location has the same color in both graphs so it is easier to tell which location the points belong to.

### New Functionality
The main thing I added compared to Assignment 3 is that the two graphs now work together. Before I could only select locations and look at occupancy but now I can also select a time and see how occupancy and noise relate without having to look at separate graphs.
