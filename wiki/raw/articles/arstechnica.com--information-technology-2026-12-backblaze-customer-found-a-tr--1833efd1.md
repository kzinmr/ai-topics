---
title: "Backblaze customer found a tracking pixel that sent user file names to LinkedIn"
url: "https://arstechnica.com/information-technology/2026/12/backblaze-customer-found-a-tracking-pixel-that-sent-user-file-names-to-linkedin/"
fetched_at: 2026-12-11T10:00:31.959479+00:00
source: "daringfireball.net"
tags: [blog, raw]
---

# Backblaze customer found a tracking pixel that sent user file names to LinkedIn

Source: https://arstechnica.com/information-technology/2026/12/backblaze-customer-found-a-tracking-pixel-that-sent-user-file-names-to-linkedin/

Backblaze says it has removed a tracking tool from its B2 cloud storage service that was sending the metadata of users’ files to LinkedIn.
Last month, a Bluesky user
reported
finding “multiple trackers loaded on the interface for browsing uploaded files, including one for LinkedIn” on the enterprise storage service. Security researcher Simon Fondrie-Teitler shared purported screenshots showing the behavior when accessing B2’s file browsing page. He explained:
It sends data to https://px.ads.linkedin.com/wa/?medium=fetch&fmt=g when you click on the name of a file. But what is it sending? At first it looks like random or garbage data. But if you run the data through a base64 decode and then a gzip decompression, it reveals a JSON blob with a decent bit of metadata. At the bottom, in the ‘attributes’ section, is ‘ata-file-details-name’ with the clicked filename (it includes path data if the file isn’t at the top level). It also includes ‘data-file-details-id’ with details about when the file was uploaded.
The post made its way
to Reddit
this month, and this week, Backblaze CEO Gleb Budman
said
that the third-party tool “has been removed from the signed-in portions of our website, thus resolving that issue.”
“We’re continuing to evaluate the causes of the issue originally in order to avoid them in the future,” he added.
In another post, Budman
said
that this problem “was neither intentional, nor a hack.”
Backblaze has shared file names with third parties before
Notably, this isn’t the first time Backblaze has been revealed to have sent users’ metadata to third parties, seemingly inadvertently.
In 2021, Backblaze said it accidentally added a Facebook advertising pixel to post-login pages on its website. In a
blog post
, Yev Pusin, Backblaze’s head of communications and community, said that this was the result of a new campaign within Google Tag Manager, which Backblaze used to deploy third-party code, accidentally configuring a Facebook pixel to run on signed-in Backblaze websites. This resulted in a single page where the pixel was able to access certain metadata “if users were browsing their B2 Cloud Storage files on b2_browse_files2.htm,” Pusin wrote. He said that staff members, including engineering, security, and compliance/privacy teams, were “working on steps to help ensure this doesn’t happen again.”
