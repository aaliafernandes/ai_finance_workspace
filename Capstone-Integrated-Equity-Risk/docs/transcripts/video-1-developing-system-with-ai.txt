# VIDEO 1 TRANSCRIPT

## Developing the System with AI

Presenter: Aalia Fernandes

Duration: 5:25

**0:04**

Hi, my name is Aalia Fernandes, and...

**0:15**

Hi, my name is Aalia Fernandes, and for my capstone project, I developed an Integrated Equity Valuation and Portfolio Risk Decision System.

**0:21**

For this project, I used ChatGPT for planning and review, OpenAI Codex for development and documentation, and Purdue GenAI Studio and Claude for my AI evidence comparison.

**0:37**

I own the analysis and decisions made throughout this project. This project is for educational purposes and is not investment advice.

**0:45**

My main goal was to integrate the Apple valuation from Project 1 with the portfolio risk concepts from Project 2.

**0:54**

Rather than just calculating what a stock is worth, I wanted to understand how the valuation could influence a portfolio decision.

**1:12**

Throughout the development process, AI helped me build and review the system.

**1:16**

However, I also had to determine whether its suggestions were financially reasonable and supported by the available evidence.

**1:26**

One example of this was Apple's fiscal year 2025 filing, which discussed the historical decline in product gross margins.

**1:34**

I provided Purdue GenAI Studio and Claude with the exact same prompt and filing excerpt independently to compare their responses.

**1:51**

Both AI systems correctly identified the decline in product gross margins.

**1:59**

Gemma provided a concise response that followed the required JSON format.

**2:12**

Claude provided more context about product mix, tariff costs and other offsetting factors.

**2:20**

However, its original response included additional introductory text, which meant it did not pass strict JSON parsing.

**2:29**

I preserved both original responses and separately documented the extracted JSON from Claude.

**2:37**

One thing I challenged was Gemma's description of uncertainty as low. While I agreed that the historical decline was clearly supported by the filing, that did not necessarily mean we could confidently predict the extent of future margin pressure.

**2:46**

Based on my own judgment, I selected an additional 0.5 percentage point product margin stress.

**2:57**

This was my own scenario assumption rather than a numerical forecast provided by either AI or Apple.

**3:05**

Applying this assumption reduced the downside valuation from approximately $90.33 to $89.27 and increased the modeled portfolio loss.

**3:17**

Another important part of my validation was the locked changed-input experiment.

**3:22**

Before running the experiment, I closed AI, made my prediction and committed it to GitHub.

**3:30**

I changed the fiscal year 2027 product gross margin from 34.3% to 36%.

**3:37**

I predicted that the downside valuation would fall between $89.50 and $91.50.

**3:45**

The actual result was approximately $89.51 compared with my approved downside baseline of $89.27.

**3:55**

The modeled portfolio loss decreased as I expected, although the portfolio still failed its risk requirement.

**4:03**

With AI assistance afterward, I reviewed why the valuation increase was relatively small.

**4:10**

The margin change only affected one forecast year and did not change the terminal assumptions.

**4:14**

Changes in operating working capital also partially offset the increase in operating profit.

**4:22**

This helped explain why the valuation increased by only about 24 cents.

Although my prediction was committed before the experiment, the application snapshot was committed afterward.

**4:30**

I documented this limitation and preserved the original downloaded results.

**4:38**

I also learned the importance of personally testing the application. Even though the automated tests had passed, I identified display and currency formatting issues when I opened the application myself.

**4:46**

This made me realize that passing automated tests does not necessarily mean that an application communicates its results effectively to the intended user.

**4:59**

Overall, this project taught me that AI can be extremely useful in developing and reviewing financial systems, but its outputs still require verification and human judgment.

**5:08**

My responsibility was to evaluate the evidence, make informed financial decisions, and be transparent about the limitations of my analysis.

Thank you.
