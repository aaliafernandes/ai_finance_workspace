# From Apple Valuation to a Portfolio Risk Decision

**AI use:** I used ChatGPT for planning, explanations, review and evaluating decision alternatives; OpenAI Codex for development and documentation; and Purdue GenAI Studio and Claude for the evidence comparison described in my AI-use record. AI also assisted with drafting this post.

**Ownership and purpose:** I own the analysis and decisions described here. This project is educational and is not investment advice.

For my FIN 439 capstone, I built an **Integrated Equity Valuation and Portfolio Risk Decision System** around a question: how should an investment committee respond when a company's estimated value and a portfolio's risk limits point to an uncomfortable position?

A valuation alone does not tell a committee how much it can hold. I wanted corporate assumptions to affect a portfolio decision, with limitations visible to the user.

## Connecting my previous projects

I adapted my Project 1 Apple forecasts, discounted cash flow and downside scenario. I repaired the enterprise-to-equity bridge, clarified cash, debt and share treatment, and added terminal reinvestment. Finance-lease accounting remains incomplete.

From Project 2, I adapted mandate-status and stress-testing concepts to a direct Apple position. The base value determines whether a purchase meets my margin-of-safety requirement; the downside value determines the estimated loss and risk-permitted allocation.

My hypothetical **$10 million** portfolio holds **2% in Apple** and **98% in cash**. I selected a **5% maximum Apple allocation**, a **15% minimum margin of safety**, and a **$50,000 scenario-loss budget**. The five-year horizon differs from the immediate downside repricing, which assumes a 0% cash return. The cutoff is November 3, 2025, at 11:59 p.m. Eastern; the closing price is not an assumed execution price.

To make the analysis easier to use, I developed an interactive Streamlit application where users can review the committee decision metrics, explore valuation sensitivities, examine AI-generated evidence and review the underlying sources and limitations. Rather than presenting just a final valuation, I wanted users to understand how the system supports the committee's decision. My recommendation is in the decision memo; the application does not imply a final recommendation.

## What the system showed

Against a historical reference price of **$269.05 per share**, the approved base DCF estimates **$116.41 per share**. The model's margin of safety is **−131.12%**, so the purchase-eligibility rule fails. My AI-reviewed downside value is **$89.27 per share**. Under that scenario, the existing $200,000 position has a modeled loss of **$133,643.24**, exceeding the $50,000 budget. The calculated risk-permitted allocation is about **0.748%** of the portfolio, below both the existing 2% position and the 5% concentration limit.

I recommend freezing additional purchases and conditionally reducing the hypothetical position by **$125,173.92**, leaving about **$74,826.08**. I would defer execution until material evidence limitations are addressed and the committee approves the action. Separately, I recommend **REVISE** before approving the system for decision use. These are model-based educational recommendations, not actual trades.

## Reviewing AI evidence

I gave Purdue GenAI Studio and Claude the same prompt and filing excerpt independently. Both identified the historical product-margin decline. Claude explained causes and offsets but did not strictly follow the requested JSON format. Gemma followed the format, but its uncertainty description needed clarification.

I challenged the idea that low uncertainty about a reported historical decline should carry into a future forecast. The filing does not establish how far or how long future margins might fall. I therefore approved an additional **0.5 percentage-point product-margin stress** as my own modeling judgment. The system checks the output structure, source quotation and permitted driver, rejects digits in the claim and uncertainty fields except the historical years 2024 and 2025, and requires source review and human approval before applying the assumption. This rule does not detect every unsupported forecast, so review remains necessary. The approved adjustment affects downside valuation and portfolio risk; loading an AI response alone does not approve it.

## Checking my work

I completed seven personal verification checks, including reviewing Apple's original financial statements and recalculating selected valuation and portfolio-risk figures. I also wrote and committed a prediction before independently running a locked changed-input scenario with AI closed. I changed FY2027 product gross margin from **34.3% to 36.0%** and predicted a downside value of **$89.50 to $91.50 per share**. The result was **$89.51 per share**, compared with the approved **$89.27** baseline, and the modeled loss declined to **$133,465.04**. The value fell within my predicted range, but risk compliance still failed. I later reviewed the results with AI assistance. The prediction was committed before the run; the application snapshot was committed afterward, so the exact pre-run code state is not established by that snapshot.

The documented calculations and tests support the arithmetic under the stated inputs, not a claim that the model predicts returns. Exact historical Treasury publication timing and contemporaneous price availability remain unverified. Terminal assumptions are material, and finance-lease accounting is incomplete. A same-machine clean clone passed installation, automated checks and a two-tab launch using Python 3.13.17; broader independent reproduction remains open. The system keeps the known risk **FAIL** visible alongside evidence readiness **UNVERIFIED**.

This project helped me see why a useful financial system must connect assumptions to an actual decision and make its limits visible. Comparing the AI responses also showed me that a financially accurate historical statement can still be too uncertain to support a numerical forecast. I would reconsider purchases only if the valuation and risk rules both pass on supportable, verified inputs, and I would reassess the reduction if the risk-permitted allocation changes.

Further details are in my [decision memo](decision-memo.md), [AI comparison](ai-comparison-record.md), [validation and AI-use record](validation-and-ai-use.md), and [post-experiment record](../validation/locked-changed-input-post-experiment.md).
