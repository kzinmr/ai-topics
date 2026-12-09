---
title: Local LLM Development is here? (Klabbet)
source: https://blog.klabbet.com/2026-12-07/local-llm-development-is-here/
date: 2026-12-09
type: raw
sha256: f1a515bc759a76dc16ebf156adc995438633e66cfb4242c163f576c2c6662484
---

A wet dream for every developer right now is to cast away the Claudes and the Copilots and run the AI (Large Language Model) on your own local machine. 

 Why is this so important? 

 Privacy : The stuff we are coding is mostly propriety and do you trust Sam Altman with your intellectual property? 

 Cost : Tokens are heavily subsidized and the prize is destined to blow up in everyone&#8217;s faces 

 Billionaires are evil : There I said it, go read a book and educate yourself 

 On Friday december 4th 2026 the newest version of Qwen came out, a popular model among us tinkerers. I really hate to be one of the compare-model-guys, but here we are. I tried it out, and now I&#8217;m writing about it. 

 Setup 

 I work in vscode and I primarily work with Copilot as my LLM router/harness. I have my reasons that would take another blog post to explain, but I&#8217;ve nailed down a way of working that let&#8217;s me keep the quality of the code to my standards while benefiting from the improved productivity of GenAI. 

 The new model that I wanted to try was Qwen4 35B A3B. Qwen is a very popular local model, 35B means that it&#8217;s a 35 billion parameter model, and A3B means that 3 billion parameters are activated for every prompt. 

 I don&#8217;t use Claude. It&#8217;s not out of principle, OpenAI is just as horrible company as Anthropic. I just think they&#8217;re too expensive. If I would use Claude as my sole AI provider, I would spend $500 out of my own pocket every month. Instead I use &#8220;auto&#8221; in Copilot, and this means that Copilot will choose a model for me and give me a 10% discount on every prompt, which lands me at $200 per month instead. Yes please! 

 I have perfected my way of working so I don&#8217;t need the latest and greatest model. I can go with a cheap model, like GPT Luna, and manage just fine. The more expensive models do not improve speed or quality to my end result. 

 This beckon a question. If a higher end model doesn&#8217;t make my code better or faster to produce. Would it also work the other way around? Could a cheaper local model provide the same quality and speed as my current paid model does? 

 Method 

 I had this task at work that would be perfect as a benchmark. The task required both frontend and backend development. I estimated it at 1-2 hours for my current development work flow. Without GenAI it would take me 6-8 hours. 

 I always start with planning. So I sent the same prompt to both Copilot &#8220;auto&#8221; and to Qwen4. (Copilot resolved GPT Terra 6.1 for me) 

 Model Time planning Qwen4 35B A3B 4 minutes 30 seconds GPT Terra 6.1 5 minutes 0 seconds 

 Why are we even comparing the time of execution? Because if a model is fast, it doesn&#8217;t matter much if it&#8217;s wrong. If a model is slow, it must also be right. If a model is slow and wrong, that&#8217;s the worst combination. 

 In creating the plan, Qwen4 was faster, but was it comparable in quality to GPT? &#8211; Yes! The plan that Qwen4 created was almost as good as GPT, with the exception that it missed some security parts (more on that later). 

 After we had a plan I asked the AI to implement it. Here we can see a clear difference. 

 Model Time for implementation Number of Corrections Qwen4 35B A3B 89 minutes 10 GPT Terra 6.1 58 minutes 4 

 This data needs a bit of context: Qwen4 was not slower in generating the responses. It was comparable with GPT, but it required a lot more correction. With correction I mean, I have reviewed the result and I need to prompt the AI again to correct things. 

 It seemed that GPT was better in &#8220;filling in the blanks&#8221; of my requirements. In my initial prompt I was assuming things when I listed the requirements. This meant that the AI itself had to fill in the blanks, and GPT was better at filling in the blanks than Qwen4. That is why Qwen4 took longer time, because I had to correct it more times. 

 Qwen4 was not worse in generating code. It was worse in guessing what I really wanted. 

 Had I written a better prompt, with fewer holes in my requirements, I assume we would have gotten a much more even result. 

 After the feature was implemented on both models, I ran Copilot Review on both results. The GPT code came back with 0 issues 1 and the Qwen4 code had 2 issues, both of these issues were security related. The reason for these security issues was because Qwen4 had not included it in the original plan, where GPT had, so Qwen4 had not implemented those security checks. 

 This is a problem of Qwen4 not being as good as GPT in filling in the blanks of my missing requirements. 

 Conclusion 

 The cost of the solution in GPT was 202 credits, and this translates to about $2. The Qwen4, running on my local machine, was of course &#8220;free&#8221; as in &#8220;please ignore my $6000 laptop&#8221;. 

 If you&#8217;d ask me, I would gladly spend $2 to save 30 minutes every day, but that is not what the original question was. The question was: Could you replace frontier models like GPT with a local model like Qwen4? And the answer is &#8220;yes, but!&#8221;. 

 In my workflow I could absolutely replace the frontier model with Qwen4, but it would require me to spend more time with the requirements and make sure that Qwen4 has all the information it needs before implementation. Then you say to me &#8220;But Mikael, the 30 minutes that you save on implementation, you will spend writing better requirements instead&#8221; and then I say: 

 Use GPT for planning and Qwen4 for implementation. 

 And this is where you say &#8220;Holy Shit-Balls, it means we could reduce token spend with 80%!&#8221; While this might not be crucial now, it will be when token prizes explode in everyone&#8217;s faces. 

 1 Copilot Review might have come up with 0 issues, because of bias. Copilot Review is using GPT under the hood. 
 Share this: 
 Share on X (Opens in new window) 
 X 
 
 Share on Facebook (Opens in new window) 
 Facebook 
 Like Loading... 
 
 Related 

 Tagged AI LLM 

 Published 
 7th Dec 2026 8th Dec 2026 

 Reblog 

 Subscribe 

 Subscribed 

 Klabbet 

 Sign me up 

 Have a WordPress.com account? Log in now. 

 Klabbet Copy shortlink View post in Reader Manage subscriptions Sign up Log in Report this content Collapse this bar 

 %d
