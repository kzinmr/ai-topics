---
title: "Flask in 2026 - miguelgrinberg.com"
url: "https://blog.miguelgrinberg.com/post/flask-in-2026"
fetched_at: 2027-01-02T10:00:59.250185+00:00
source: "miguelgrinberg.com"
tags: [blog, raw]
---

# Flask in 2026 - miguelgrinberg.com

Source: https://blog.miguelgrinberg.com/post/flask-in-2026

Another year has passed, and that means it is time to do another check on
Flask
. This one is going to be a short one, because 2026 has been an extremely quiet year.
Project activity
The 3.1.3 patch release in February was the only one in all of 2026. There was just one change in this release, a security fix rated "low" in the CVSS scale, about some requests that mistakenly did not include the
Vary
header for the session cookie in their response.
The following table shows all the Flask releases since 2018, the year version 1.0 came out:
Year
Major.Minor
Patch releases
Total release count
2018
1.0
0.12.3 / .4
1.0.1 / .2
5
2019
1.1
1.0.3 / .4
1.1.1
4
2020
0.12.5
1.1.2
2
2021
2.0
1.1.3 / .4
2.0.1 / .2
5
2022
2.1
2.2
2.0.3
2.1.1 / .2 / .3
2.2.1 / .2
8
2023
2.3
3.0
2.2.3 / .4 / .5
2.3.1 / .2 / .3
8
2024
3.1
3.0.1 / .2 / .3
4
2025
3.1.1 / .2
2
2026
3.1.3
1
I also looked at
Werkzeug
, which has the low level pieces that Flask relies on. And Werkzeug also had a quiet year, but not as quiet. There were 5 Werkzeug releases in 2026, all patch releases, and all in the 3.1 line.
Is this lack of releases a bad sign? I personally don't think it is. Flask is a mature project, so it's getting harder to find bugs or areas that need to change or grow, and this is actually good in my opinion. In my
2025 review
I mentioned that the team was working towards a 3.2 release. This work continued steadily throughout 2026, and you can see a list of 3.2 features that are already implemented listed in the
change log
.
To see the progress that was made on the 3.2 releases of Flask and Werkzeug we can look at merged PR counts:
This shows that a lot of work has been especially going to Werkzeug's 3.2 release, which obviously directly benefits Flask as well.
Last year I also published a table that shows all the PRs that were closed without merging, which highlighted the significant effect low quality LLM generated PRs was having on the project. Here is the updated table including 2026:
Unmerged PRs
Flask
Werkzeug
Total
%
2018
64
52
116
36%
2019
68
19
87
26%
2020
76
35
111
28%
2021
109
50
159
31%
2022
90
36
126
36%
2023
81
34
115
32%
2024
53
24
77
37%
2025
99
14
113
72%
2026
154
63
217
61%
A bit of good news is that in 2026 only 61% of all the PRs submitted to Flask and Werkzeug were closed unmerged, which is a reduction from the previous year. Of course 62% is still a pretty high number that is far from the historical numbers around 30%, but unfortunately it is standard now that anyone regardless of skill can have an LLM and coding agent submit low-effort pull requests at scale.
I think the main reason the percentage of unmerged PRs is declining is that since September all the Pallets projects have disabled the option in GitHub that allows anyone to submit a PR. Now interested contributors-to-be need to reach out to a maintainer and "sell" their change and themselves to them before they are given access, so the process has gained some needed friction. We'll see what happens next year, but my prediction is that we'll see a significantly smaller percentage of unmerged PRs, now that only vetted contributors can submit them.
Flask is for people
At a time when a lot open source projects are caving to industry pressure and allowing the use of LLMs and generative AI coding tools (or fully embracing them in some cases), I want to highlight that in 2026 the Flask maintainers have implemented what I consider to be one of the most reasonable
LLM contribution policies
. I am happy to see that the maintainers continue to care.
My wish for 2027 is that more open source projects follow this lead and implement similar policies, which at the end of the day are just about putting people above everything else.
Happy Flask'ing in 2027!
Thank you for visiting my blog! If you enjoyed this article, please consider supporting my work and keeping me caffeinated with a small one-time donation through
Buy me a coffee
. Thanks!
