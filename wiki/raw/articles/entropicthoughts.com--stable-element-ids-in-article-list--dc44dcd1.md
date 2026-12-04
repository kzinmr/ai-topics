---
title: "Stable element ids in blog article lists"
url: "https://entropicthoughts.com/stable-element-ids-in-article-list"
fetched_at: 2026-12-04T10:00:18.582731+00:00
source: "entropicthoughts.com"
tags: [blog, raw]
---

# Stable element ids in blog article lists

Source: https://entropicthoughts.com/stable-element-ids-in-article-list

I fixed something mildly annoying with the generation of this site again. Since
I
promised to reveal what I changed
any time I did, here it is.
The focus of this change was a hacky function that takes a dictionary linking
tags to articles and converts it to an Org mode syntax tree, with top-level
headlines for the tags and headlines for each article under that. The easiest
way to intuit the result is probably to go to the tag listing on this site.
Here’s the function, in all its terrible unglory.
In[1]:
(
defun
tw-article-entry-headlines
(entries)
"Create org-element API headlines for alist ENTRIES."
(append '(org-data nil)
          (mapcar
           (
lambda
(entry)
;;
An entry is an association list of tag × articles.
;;
For each such entry, make a headline for the tag ...
(
let
((tag-string (format
"%s"
(car entry))))
               (tw-org-element-headline
                1 tag-string
                `((
"CUSTOM_ID"
. ,(concat
"tag-"
(tw-slugify tag-string))))
;;
... and then a headline for each article under it.
(mapcar (
lambda
(article)
                          (
let
((slug (file-name-base (plist-get article
:file
))))
                            (tw-org-element-headline
                             2 (tw-post-list-format-entry article)
                             `((
"HTML_CONTAINER_CLASS"
.
"article-entry"
)
                               (
"CUSTOM_ID"
. ,(concat
"article-"
slug))))))
                        (cdr entry)))))
           entries)))
Of course, some of the magic of this function sits in
tw-org-element-headline
but we’ll look into that function some other day, perhaps.
The change I made today was adding the
CUSTOM_ID
properties to the headlines.
This makes the
html
element ids of all sections in the archive and tag list
more stable, which prevents massive diffs any time those pages are regenerated,
which is every time an article is published.
