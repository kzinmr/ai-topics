---
title: "Cars and Income in New York City"
url: "https://kieranhealy.org/blog/archives/2026/12/31/cars-and-income-in-new-york-city/"
fetched_at: 2027-01-01T10:00:36.966821+00:00
source: "daringfireball.net"
tags: [blog, raw]
---

# Cars and Income in New York City

Source: https://kieranhealy.org/blog/archives/2026/12/31/cars-and-income-in-new-york-city/

Yesterday Jamelle Bouie
described an argument on TikTok
about who owns cars in New York. The claim on TikTok, apparently, was that “real New Yorkers” own cars, and that the typical car owner is one of the working poor. Bouie was skeptical, and
looked up some numbers
. I can’t help with who counts as a “real” New Yorker.
But we can examine the car ownership stuff, because the Census Bureau asks households about both their income and their vehicles. As we’ll see, access to a car in New York rises with income.
What makes the question a little tricky is one of our oldest friends in social science, the problem of
ecological inference
. Neighborhood-level (or tract-level, or ZIP-code level, etc) data can be misleading. We can see which neighborhoods are rich or poor, and we can see separately which neighborhoods have more or fewer cars. But you can’t just draw a scatterplot of those neighborhoods and say “See, poor people have more cars”. A poorer than average Census tract might have more than average cars, but that doesn’t mean that it’s the poorer people
in that neighborhood
who own the cars. What we want is data where we can see people’s income and car ownership status directly. For this we can use Census microdata. These are anonymized individual responses to the American Community Survey for 2020 to 2024. There are about 123,000 New York City households in the data. In this data, a person “has a car” if there is at least one vehicle “available” at home. That includes leased cars, and company cars kept at home. We don’t know from the survey who drives the cars, or how often.
Access to a car by household income. Wider columns contain more people.
This is a reasonably complex graph that tries to show several things at the same time. Let’s just look at the top left panel, for the whole city. The idea is that we divide people into income groups on the x-axis and make the width of the column proportional to how many people (relative to the city’s population) are in that group. Then, each column is broken out vertically by the share of people in it with access to a car or cars. The number on the top of each blue bar is the percentage of people at that income level who have access to a car. In households with incomes under $25,000, 25% of people have a car at home. At the other end, amongst people in households making between $200,000 and $300,000, 70% do. In the very highest group, people in households making more than $300,000, it falls to 65%. (We’ll come back to this in a minute.) Having more than one car is even more concentrated. About 4% of people in the lowest income group have two or more vehicles at home. In the $200,000 to $300,000 group, 36% do.
You can immediately see that New York City as a whole is quite different from much of the rest of the country. Almost a third of very well-off people don’t have a car. Staten Island is much more comparable to the rest of the U.S. in this respect, which is of course why it should be part of New Jersey.
Borough matters a great deal in general. Let’s put everyone in the city in order of household income and split them into deciles so we can compare people with similar incomes in different places.
Car access by tenths of the city’s income distribution.
On Staten Island, 56% of people in the poorest tenth have a car. In Manhattan, only 47% of people in the richest tenth do. But
within
each borough, richer people are much more likely to have a car than poorer people. The dip at the top for the whole city is mostly due to Manhattan. About 40% of the people in the richest decile live there, and Manhattan has the lowest rates of car access at every level of income. This is the kind of thing that makes neighborhood-level correlations misleading. For example, here’s some household data organized in three different ways:
Three ways to relate income and car access.
If we rank Census
tracts
by their median income (the orange line), only 34% of households in the richest tenth of tracts have a car. If we rank the households themselves, though—the black line—then 57% of the richest decile have one. Finally we do both at once, comparing households only with others in the same part of the city. (The areas are the 55
PUMAs
, each of which has about 100,000 people or more.) Now the dip goes away. Within a given area, at the household level, the richest decile is the one
most
likely to have a car, at 67%.
None of this means that poor New Yorkers don’t have cars, of course. Many do. About 39% of the people with access to a car at home have below-median incomes. That is a lot of people. The thing is, if we flip the comparison around, the bottom half of the income distribution
also
includes 63% of the people who
don’t
have access to a car at home.
Finally, and to get away from the headache-inducing business of remembering if you’re using the correct denominator, here is a map of where the cars are in the city.
Households with and without a vehicle, with subway lines. Each dot is ten households.
The map includes the most important thing to know when thinking about the distribution of cars: where the Subway goes. Households without cars fill Manhattan, the South and West Bronx, and much of Brooklyn. Farther out, they often cluster along the subway lines. Beyond the reach of the subway,  out in eastern Queens for instance, most households have a car. So there are two patterns. Where you live in New York has a lot to do with whether you have a car. But if we compare households in the same part of the city, it’s the ones with more money that are generally more likely to be in a position to drive.
