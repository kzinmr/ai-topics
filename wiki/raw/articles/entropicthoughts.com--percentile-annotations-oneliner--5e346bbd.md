---
title: "One-liner for percentile annotations"
url: "https://entropicthoughts.com/percentile-annotations-oneliner"
fetched_at: 2026-12-30T10:00:31.759183+00:00
source: "entropicthoughts.com"
tags: [blog, raw]
---

# One-liner for percentile annotations

Source: https://entropicthoughts.com/percentile-annotations-oneliner

With the holidays in full swing, neither I nor my readers can take much time for
technical articles. This week I present a short snippet that’s useful for
dealing with numeric data in the terminal.
Sometimes we have a command that produces a list of numbers, one per line. For
example, maybe we have extracted durations from a Postgre
sql
slow query log
with something like
1
By the way, lookbehind anchors are great for this kind
of thing. Previously I would have extracted the numbers in two passes, with
something like
grep -oP 'duration: \d+' | grep -oP '\d+'
. I have known about
lookbehind anchors for a long time. I don’t know why I haven’t used them more in
these situations.
In[1]:
sudo journalctl -u postgresql --since -90d
\
| grep -oP
'(?<=duration: )\d+'
Out[1]:
433
421
500
442
...
This produces a long list of numbers. Not all that long, in my case – about 50
numbers – but still too long to intuit its shape. What we can do then is sort
the list, and then pipe it to a tiny Perl script that annotates each number with
its percentile.
In[2]:
sudo journalctl -u postgresql --since -90d
\
| grep -oP
'(?<=duration: )[\d]+'
\
| sort -n
\
| perl -lnE
'
push @n, $_;
END {
for $i (0..$#n) {
printf "%3.0f %%\t%s\n",
(100*($i+1)/(@n+1)),
$n[$i];
}
}'
Out[2]:
1 %      415
3 %      421
4 %      423
6 %      426
...
Then we can scroll down through the data and look at whatever percentiles we’re
interested in. If there’s still too much to make sense of, we can grep out the
specific percentiles we need.
Although for the sake of readability I split the script up onto multiple lines
in this article, it’s really not very hard to write this algorithm as a
one-liner on the go. The key to remember is that the quantile of index \(i\) is
\(\frac{i+1}{n+1}\). This corresponds to the probability that a new draw from the
same population is lower than the value at index \(i\).
