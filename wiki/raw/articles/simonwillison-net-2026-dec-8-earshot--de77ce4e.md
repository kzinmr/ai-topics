---
title: "Earshot: speech to text that stays on your device"
url: "https://simonwillison.net/2026/Dec/8/earshot/"
fetched_at: 2026-12-09T10:03:52.652944+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# Earshot: speech to text that stays on your device

Source: https://simonwillison.net/2026/Dec/8/earshot/

8th December 2026 - Link Blog

Earshot: speech to text that stays on your device (via) I wrote about Cohere Transcript 2 Nano yesterday, and how I was able to get it working for real time transcription on my Mac. That model is still 933MB though, so too big to comfortably run in WebAssembly in a browser...
... or so I thought. Robert Wittams used Opus 5.5 to help port the model to ONNX and quantiz it to 4 bits, reducing it in size to ~290 MB. They he got it working in a browser - here's the Hugging Face Spaces demo, which loaded and successfully ran real time transcription through the model in Mobile Safari on my iPhone!

Posted 8th December 2026 at 10:38 pm

Recent articles

  
    dbshare.town publishes SQLite databases via AT Protocol and Bluesky - 9th December 2026
  
    A web app for running live transcription through Cohere Transcribe 2 - 7th December 2026
  
    Lenny's Podcast: Coding is solved—now what do we do? - 29th November 2026
  
    Code-driven AI illustrations are more useful than images from dedicated image models - 28th November 2026
  

 

This is a link post by Simon Willison, posted on 8th December 2026.

    
        
            ai
            2,354
        
    
        
            webassembly
            140
        
    
        
            generative-ai
            2,089
        
    
        
            llms
            2,053
        
    
        
            claude
            334
        
    
        
            cohere
            8
        
    
        
            coding-agents
            274
        
    
        
            speech-to-text
            24
