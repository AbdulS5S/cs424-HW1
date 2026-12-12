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

## Task 3:
### Assignment 1
So originally my main idea was to find out which study spaces at UIC were better to study in and at what times. I collected 24 observations from four different locations and looked at things like occupancy, noise, study activity and outlet availability. I also made a few sketches of how I could show this data.

![Original Sketch](../image1.jpeg)

### Assignment 2
For Assignment 2 I started making actual graphs using Python and Matplotlib. After exploring the data I decided to focus more on occupancy and how it changes throughout the day. One problem I noticed was that some of the lines were overlapping which made comparing locations a bit harder. So I also tried separating them into four smaller graphs.

![Updated Design](../task6_it2.png)

### Assignment 3
For Assignment 3 I went back to the original line graph but added checkboxes so users could hide locations.

![Interactive Version](../interactive.png)

I tested both the static and interactive versions with 10 participants. Both versions had 100% accuracy but the average time went from 15.45 seconds to 9.95 seconds with the interactive version. This made me realize that sometimes showing less information can actually make a graph more useful depending on what the user is looking for.

### Assignment 4
For this assignment I decided to keep the interactive graph but also add the scatter plot and make both graphs work together. I also added the option to select different times.

![Final Version](final.png)

So compared to where I started in Assignment 1, I went from just looking at which places were crowded to also being able to explore how occupancy and noise relate at different locations and times. Overall I think the biggest thing I learned was that just showing the data is not always enough. How the data is shown and how the user can interact with it also makes a difference.

## Task 4:
### Challenge 1:
So one thing I had to figure out was how to make the checkboxes work with both graphs. Before in Assignment 3 I only had to hide or show lines on one graph but now I had two different graphs. So what I did was make an update function that clears both graphs and draws them again depending on what the user selects. I also made both the checkboxes and time buttons use the same function. From this I learned how to make multiple graphs work together using the same controls.

### Challenge 2:
Another problem I ran into was that whenever I selected a specific time the lines on the first graph would disappear and only the points would be left. This was happening because I was filtering the data before making both graphs. So there was only one point left for each location and there was no line connecting them anymore. So to fix this I changed where the time filtering happened and added a dashed line showing the selected time instead.
![Updated Time Selection](filter_time.png)

So now I can still see how occupancy changes throughout the day while looking at a specific time. This made me realize that sometimes removing information from a graph can actually make it less useful. Both of these changes were made in app.py. The changes to the time filtering can also be seen in my commit history.

### Individual Contribution
I worked individually on this project throughout all four assignments from collecting the data to making the graphs, doing the evaluation and making the final visualization.

## Running the Code
Make sure Python, pandas and matplotlib are installed.

Go into the assignment-4 folder and run: python3 app.py

Once the window opens you can use the checkboxes to select locations and the buttons to select different times of the day.

If pandas and matplotlib are not installed run: python3 -m pip install pandas matplotlib
