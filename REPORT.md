# The project REPORT is where students will document key learnings, challenges, and reflections on their experience using CoPilot for software development. 

# First Impressions - Initial Take on the Project Assignment
## In this section, students will provide their initial thoughts on the project assignment, including their understanding of the requirements, any assumptions they made, points that need clarification, and their overall approach to tackling the project.
## Initial Thoughts
My plan was to make a basic outline and then let AI expand it under my supervision. After I would have completed the base task, I would plan with AI to expand the game with new features
## Assumptions Made
At first, I thought we were making a wordle-like game, not hangman. I wasn't sure if AI would handle complex requests, so I planned to keep a close eye on it.
## Points Needing Clarification
How do we implement game loop without loops? Recursive function?

# Key Learnings
## Here, students will summarize the most important things they learned while working on the project. This could include computer science related concepts, technical skills, insights about using CoPilot effectively, and any new concepts or tools they encountered
## Computer Science Concepts and Technical Skills
Overwriting functions (monkeypatch), unit testing (pytest), correctly importing files (if we don't want the code to execute automatically, it has to be in function. Like with main() ). Passing parameters instead of making variables global (at first update_game_state accessed stats variable via global keyword)
## Insights about Using CoPilot Effectively
We have to be precise and descriptive. The choice of AI model is crucial, but more on that in the next section. Also, we can use hashtags to point to different parts of our code like functions or variables
## New Concepts or Tools Encountered
"Fixture" in tests, typing functions, time.monotonic(), StringIO class, pytest fixture and mark.parametrize, using AI agents for coding

# Report on CoPilot Prompting Experience
## Student may pull examples from the JOURNAL.md to illustrate their experience, including specific interactions that were particularly helpful or challenging.
### Types of prompts that worked well
When using GPT-5.4 everything went smooth. The explanations in ask mode where very nice and it logged everything without any trouble. Even when using Auto model, agent mode worked well - it didn't do anything without my permission and it explained all its actions.
### Types of prompts that did not work well or failed
Sometimes AI would hallucinate "prompt" field in journal.md when I asked it to update the journal, so I manually replaced it with the correct prompt

# Limitations, Hallucinations and Failures
## In this section, students will document any instances where CoPilot provided incorrect or misleading information (hallucinations) or where it failed to provide a useful response. They will analyze why these issues occurred and how they impacted their work on the project.
## For example: Fabricated APIs, Deprecated functions, Subtle logical errors, Confident but wrong explanations, Over-engineered solutions, Under-engineered solutions, overcomplicated code, oversimplified code, etc.
## Examples of Hallucinations or Failures or Misleading Information or Confident but Wrong Explanations, or Over-engineered or Under-engineered Solutions
Once again, it would put something really weird into "prompt" field of journal. When logging Ask mode interactions, the "time" field would have the time of when I asked AI to make a log, not when an actual Ask prompt was made. I don't think it over-engineered, but it would sometimes suggest complex solutions. Or give me hints that were still too complex
## Analysis of Why These Issues Occurred
The prompting misbehavior was probably linked to me using "Auto" model, instead of state-of-the-art ones. Regarding the time, I'm not even sure if Copilot can access information about time of me entering prompt to put it into the journal. Finally, AI doesn't know my level, so it's understandable that some things it says are easy and others too ambiguous for me. Maybe for more difficult questions, it gave more difficult answers?
## Impact on the Project
Generally, everything went well. Except for "prompt" hallucinations in journal, which made me spend extra time fixing it.

# AI Trust
## When did I trust the AI?
When I used Ask mode to explain things to me. It kept things simple and referenced files in my actual project.
## When did I stop trusting it?
After first journal hallucination. Additionally, when agent mode wants to change a big part of code. With test_main.py it was justified, but I still get suspicious when it wasnt to rewrite so much. I made sure to check the diff.
## What signals or situations or patterns indicated low reliability?
I didn't really encounter issues with reliability (everything seemed to work), but we may need to check functions AI suggests. For example, .isalpha() allowed for some character I didn't want and I realized it pretty late.

# What I Learned
## What did you learn about software development?
Unit testing, accounting for all possible user input, making code scalable (like with tests).
## What did you learn about using AI tools?
To be precise, double-check AI's output and to be the team-lead for it. It's always a good idea to re-ask AI and ask it for clarifications.
## When should you trust AI? When should you double-check it?
Ask mode generally provides correct answers (still a good idea to web search if something isn't obvious), but we need to be careful with prompts for agent mode. It tends to rewrite files completely and we often don't want to do it.

# Reflection
## Did AI make you faster? Why or why not?
Honestly, it's a 50/50 for me. I had to keep track of so many things (journaling, meeting project requirements, using correct mode) that it felt more difficult than usual. On the other hand, I liked the solutions it provided and it was a nice tutor - I came out knowing more than I did before.
## Did you feel in control of the code?
Yes, because Copilot ask me each time before taking any impactful action. I also proof-read the code and added some comments (although AI ended modifying most of them)
## Would you use AI the same way next time? What would you change?
I would be vary of AI model I choose next time. Otherwise, I think me and AI cooperated quite well