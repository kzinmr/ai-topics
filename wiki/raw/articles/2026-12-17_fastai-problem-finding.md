# fast.ai AI undermines research on effective problem solving

Source: https://www.fast.ai/posts/2026-12-09-problem-finding/

---

AI Undermines Decades of Research on Effective Problem Solving – fast.ai 

 AI Undermines Decades of Research on Effective Problem Solving

 Problem-solving research from biology, art, & industrial design contradicts our current AI trajectory

 ai-in-society

 Author

 Rachel Thomas 

 Published

 December 9, 2026

 In this 2-part series, I will cover how the current AI trajectory undermines decades of research on effective problem solving (part 1) and decades of research on human happiness (part 2). These essays are based on the invited keynote I gave at Neural Information Processing Systems Conference (NeurIPS) Education Track 2026 . 

 The hardest part of problem solving

 For over 50 years, researchers have studied what makes for good problem solving, and what they found directly contradicts how current AI models are trained and used. The hardest part of solving most problems is not solving the problem; it’s what comes before: finding the right problem to solve. However, current AI models are built to take a well-defined problem with clear constraints and output a solution. Decades of research spanning art, molecular biology, industrial design, and other fields suggests that this is not the hard part. I want to credit my colleague Nathan Cooper for letting me know about this body of research.

 Where AI starts working on your problem 

 In the 1960s, the psychologists Getzels and Csikszentmihalyi (who is famous for his work on flow) did a study with students at the School of the Art Institute of Chicago. The students were given 1 hour to draw a sketch, choosing from a collection of 27 objects, and they could use that hour how they wanted. Half of the students chose to just quickly pick some objects, arrange them, and begin their sketches. The other half chose to spend much, much longer exploring different types of arrangements: switching which objects they had chosen, changing how they had arranged them, switching their materials, erasing, starting over. Some of them used up to 50 minutes to experiment. Remember, they were only given 60 minutes total, and they had to rush to complete their sketch in the remaining time.

 This is the difference between treating a task as solving a problem versus the work of finding and formulating the problem to solve.

 Rearranging items for a still life 

 A board of art critics rated the art of the problem finders (the people who spent much longer figuring out which objects they wanted to use, changing what they were doing, and starting over) as more original and aesthetically compelling. Five years after graduation, the problem finders had more successful art careers. And the students who spent the least amount of time problem finding, who rushed straight into starting their sketches, were the most likely to have completely abandoned the field.

 Searching for evidence vs. searching for a hypothesis

 These findings were then replicated and expanded in other fields. There’s a classic study in molecular biology where participants were primed to think about how activator genes work, and that knocking out activator genes stops enzyme production. They were then given a problem in which enzyme production never stops, and had to run experiments and try to explain what was going on. They were not told how to set up this problem. Some of them chose to think about it as “which gene is the activator?” This group ran a series of failed experiments and eventually got stuck. However, others chose to think about a broader question: what explains the anomaly? They initially started by looking for activators, but then were able to move on and have the insight that what was actually going on in this problem was inhibition, not activation.

 Searching for evidence vs. searching for a hypothesis 

 The researcher who conducted this framed it as the difference between finding evidence (if you already know your hypothesis and you’re looking for evidence for it) versus finding what the hypothesis should be in the first place. And this maps quite closely to these ideas of solving problems versus finding problems.

 Co-Evolution of Problem & Solution Spaces

 In industrial design, this has been studied in terms of how problem spaces and solution spaces actively co-evolve . For the hardest problems, we’re typically not facing a well-defined, clearly formulated solution space, nor a well-defined, clearly formulated problem space. Reframing the problem in tandem, and this co-evolution, is really valuable in the problem finding/problem solving process.

 “Modelling Design Exploration as Co-Evolution”, Maher and Poon, 1994 

 This work was extended and replicated in a study with professional industrial designers who were tasked with coming up with a new design for litter bins on a Dutch train. Again, the researchers found a lot of back and forth, with the problem space and the solution space evolving in tandem.

 Our current approaches to AI “ may be optimizing confidently in a subspace that does not contain what we most need to find, while filtering out exploratory work from which unexpected solutions have historically emerged .”

 In a play on Rich Sutton’s “The Bitter Lesson”, Diogo Almeida, co-founder of TypeSafe AI, has suggested that the bitterest lesson of all is that doing the right task matters more than data, compute, and algorithms. “ What good is progress if you’re not doing the right task in the first place! ” No matter how effectively your algorithm can optimize, what if you’re optimizing towards the wrong goal?

 Diogo Almeida asks, What good is progress if you’re not doing the right task in the first place? 

 You might be wondering, why can’t we just use today’s models for the co-evolution of problems and solutions in tandem? That is something that really interests us at Answer.AI and fast.ai, and what we’ve tried to build into SolveIt . For instance, Solveit is built to work on problems in small iterative steps , developing the solution incrementally along the way, similar to the idea of a co-evolving solution space. However, this goes against everything about how the foundation models are trained.

 Automation vs. Collaboration

 While there are many ways to provide models with more and better context, there are also limits to these approaches. Princeton Professor Arvind Narayanan has highlighted that there are two contrasting patterns for how we could work with AI: delegation agents (the same as automation) or collaboration. A delegation or automation agent is really useful for a well-defined task where you can specify your intentions up front. This is the problem solving aspect. In contrast, a collaboration agent would be useful for a session with an evolving goal, such as the task of problem finding that we discussed earlier.

 Chart from Professor Narayanan, @random_walker 

 Collaboration agents differ from automation agents in many ways, including when you would want to use them, the design criteria, their failure modes, their economic models, their effect on human skill, and more.

 This is something we have been thinking about at fast.ai for a very long time. In 2018, I wrote a popular series of essays challenging the notion of AutoML (Automated Machine Learning). “ Automation ignores the important role of human input. I’d like to propose an alternate question: how can humans and computers work together to make machine learning more effective? ” These essays led to me being invited to give a keynote speech at the AutoML Workshop at ICML 2019 , where I asked: why not take advantage of what humans are good at and what computers are good at, as opposed to trying to automate humans away?

 A 2018 series essays and 2019 keynote in which I proposed trying to augment , not automate human capabilities 

 In an invited talk at ICML 2026 , Professor Narayanan said, “ Properties like reliability that are very important for automation agents could actually be a hindrance for a collaboration agent… Automation agents and collaboration agents should be trained, scaffolded, and evaluated differently .”

 There are well-defined tasks where it makes sense to use automation agents. There are tasks I want to automate. The problem is that the entire AI industry is almost solely focused on automation, with very, very few people even thinking about collaboration and what it means to collaborate effectively with humans. For the hardest problems, those that require problem finding and co-evolving problems or hypotheses in tandem with potential solutions, we need collaboration. And this is true whether you’re thinking about art, molecular biology, industrial design, or other fields.

 The entire AI industry is almost soley focused on automation 

 Different Directions

 It often seems like there’s a single fixed path for AI that we are on. However, it doesn’t have to be that way. Industry executives have made concrete decisions to prioritize automation over alternate goals of building AI to be more collaborative, to take advantage of human strengths, or to support humans in finding what the most meaningful problems are.

 AI industry execs have chosen a path of solely automation, but there are many other paths available. (Photograph by Nik Lemesh) 

 MIT economist and Nobel laureate Daron Acemoglu wrote , “ While it is obvious that the current models are doing things that are misaligned with human objectives, one still must ask, which humans? Whose objectives? After all, the interests of AI leaders, whose political influence and wealth have multiplied astronomically in recent years, are rather different from those of American workers, not to mention people in the developing world. ”

 People bring not only different expertise, but different values and different visions of progress. I would love to see people with a wider variety of values explore different paths and help shape where we go with AI, and this is a significant part of what I have worked on for the past 10 years with my work with fast.ai.

 You can watch the video version of these essays here:

 This is part 1 in a series. Read part 2 here , on how decades of psychology research can help explain why AI is making us miserable. 

 Thank you to Jeremy Howard for his feedback on earlier drafts, to Nathan Cooper for first telling me about problem finding, and to the organizers of the NeurIPS education track for inviting me to speak.
