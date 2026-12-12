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

## Task 2:
### Finding 1:
So the first thing I wanted to see was when the study spaces were the most crowded. For this I kept all four locations selected and selected 2 PM.

![Occupancy at 2 PM](filter_time.png)

One thing I noticed was that all four locations were the most crowded at 2 PM. Pier Room was at 100%, Inner Circle was at 95% and both library floors were at 90% on average. Also looking at the second graph all the observations were marked as Loud. So from my data I would say 2 PM is probably not a good time to find a quiet study space. But again I only collected data on a few days so this might not always be the case.

### Finding 2:
Another thing I wanted to see was if more crowded places were always louder. For this I selected all locations and All Times.

![Occupancy and Noise](final.png)

So for the most part the places with higher occupancy were also louder. But something interesting I noticed was that the Library 2nd Floor was marked as Loud even at 25% occupancy. So I guess just because a place has fewer people does not mean it will always be quiet. It could also depend on what people are doing there. Also my noise levels were mostly based on what I heard so they are not exact measurements.

### Finding 3:
Lastly I wanted to compare Pier Room and Library 2nd Floor at 4 PM. So I unchecked the other two locations and selected 4 PM.

![Location Comparison](filter_both.png)

Pier Room had an average occupancy of 50% while Library 2nd Floor had 77.5%. Also looking at the second graph both observations for Pier Room were Medium while both for Library 2nd Floor were Loud. So based on this I would probably prefer Pier Room at 4 PM if I wanted a less crowded and quieter place. But this is again only based on two observations for each location at that time.

### Unanswered Question
One thing I still wonder is if these patterns would be different depending on the day of the week or during exam weeks. I dont really have enough data to answer that right now and would need to collect more data on different days.
