# Video 1 — Development process and AI use

Misri Shah | FIN 43900

[Watch recording](https://youtu.be/HYGdOWCkjJg)

Transcript edited from automatic captions for punctuation, terminology and confirmed transcription errors; timestamps are from the original recording. This is a lightly cleaned transcript, not a new script.

**Post-recording update:** This recording describes the 36-test version. Following financial repairs, the development test suite expanded to 47 passing tests. The investment action and system recommendation remain unchanged.

**00:00:02**

Hi, my name is Misri Shah and for my FIN 43900 capstone, I built an integrated corporate valuation and portfolio risk decision system for the Meridian Foundation. Throughout this project, I used ChatGPT and Copilot as AI assistance for planning, financial reasoning and documentation, and then GitHub Copilot for code development, testing and Purdue's generative AI API for corporate risk analysis.

**00:00:28**

I reviewed the results and take responsibility for my final analysis and decisions. This project is for educational purposes only and is not investment advice. So, moving to my VS Code, I started this project by looking at the work I had already completed throughout the semester. Project one focused on Microsoft's corporate valuation, while project two focused on portfolio construction and investment mandate compliance.

**00:00:57**

Rather than starting from scratch, I wanted to create a system that connected these two projects in a financially meaningful way. I used ChatGPT to help break the project into smaller development phases and then used GitHub Copilot to implement those phases in VS Code. This allowed me to test individual components before moving on to the next stage.

**00:01:16**

Now I'll be talking about working with AI during development and I'll just show my files as I talk about working with AI development. My did corporate portfolio and integration. As you can see, this is my corporate pie, which is all in my GitHub repo. This is integration and then this is portfolio. For the sake of this discussion, I will be staying on the integration section.

**00:01:49**

One thing I learned while working with AI was the importance of giving it specific instructions instead of simply asking it to build an entire financial application. When integrating my corporate valuation with the portfolio, I instructed Copilot to preserve my existing financial assumptions and avoid substituting missing data so I can go ahead and research that on my own.

**00:02:09**

The system calculates Microsoft exposure through the Vanguard Total World Stock ETF with a 60% portfolio allocation to VT and a reported my Microsoft holding of 3.3% within VT, the indirect equity exposure is 1.98%. This allowed me to connect changes in Microsoft's valuation to an illustrative risk scenario. I'll just show the AI risk file now.

**00:02:40**

This is kind of what it looks like as I talk about the generative AI component. So beyond using AI to help write code, I wanted generative AI to perform meaningful analytical work within the application itself. So I incorporated Purdue's generative AI API using the GPT-OSS 120-billion parameter model.

**00:03:00**

I'll just show the AI prompt that I used. And this is also in my GitHub. The model received selected evidence from the Microsoft fiscal year 2026 financial disclosures. Its role was to identify corporate risks and connect them to relevant financial drivers. However, I did not want the AI to invent assumptions or directly determine the investment recommendation.

**00:03:25**

I therefore implemented an output validator that checks evidence identifiers supporting quotation response structure and financial drivers. I'll show the AI raw output that I basically had for this entire process. The actual AI assessment produced eight findings which were then reviewed for financial accuracy by me.

**00:03:53**

This is my validation and AI use MD, which kind of talks about all the validation that I did and my the AI usage in my project and the AI use roles for example and all of that. Going to just search for R1. Um as you can see over here, the corrected finding was R1 and concern distinguishing. One of the most important parts of this product was challenging an AI generated finding rather than automatically accepting everything it produced.

**00:04:30**

One finding connected AI infrastructure and investment directly to operating expenses. While the underlying concern about profitability was reasonable, the explanation needed clarification. Capital expenditures are generally capitalized and their effects on operating income occur through depreciation and related operating costs.

**00:04:51**

I corrected this distinction because treating capital expenditures and operating expenses as interchangeable could lead to incorrect financial modeling. I will now be showing my Streamlit application and all the AI risk assessment tab on there. Ultimately seven findings were accepted and one was corrected as you can see in this tab over here.

**00:05:18**

This experience showed me that an AI response can sound convincing while still requiring financial judgment and human review. All right, so moving back to VS Code, I'll talk about the locked changed-input Markdown file. I also used AI assistance to develop validation tests and kind of guide me through them.

**00:05:36**

For my changed input experiment, I recorded an AI assisted prediction and committed it to GitHub before executing the scenario. Then I also put in my own prediction. The AI as the AI assistant suggested and helped me form my own prediction and then I kind of worked around that prediction. I reduced the five year FCFF growth assumptions by two percentage points each.

**00:06:01**

The prediction was that Microsoft's intrinsic value would decline and portfolio downside would increase. And now moving back to the Streamlit application. Actual valuation decreased from approximately $197.71 to $182.67 per share supporting the prediction direction. I also tested capital expenditure, operating margins, and missing holding evidence.

**00:06:27**

The completed system passed 36 automated tests. I also successfully downloaded a fresh copy from GitHub, installed the dependencies, and launched the application without an API key. So moving on to my main committee dashboard on my app. Although AI did help me build a more comprehensive system, my biggest takeaway from this project is that AI is most useful when it supports financial judgment rather than replace it because I still needed to question its inputs, verify calculations, and recognize the limitations of the available data. My final recommendation was to defer system approval and not authorize portfolio implementation because several material investment mandate requirements remain unresolved. Overall, this project helped me better understand how finance, programming, and responsible AI can work together to support more transparent investment decisions. Thank you.

