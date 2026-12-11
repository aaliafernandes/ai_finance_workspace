# Decision Memo — Integrated Equity Valuation and Portfolio Risk Decision System

**AI use:** I used ChatGPT for planning, explanations, review, evaluating decision alternatives and assistance drafting the personal validation section; OpenAI Codex for development and documentation; and Purdue GenAI Studio and Claude for the evidence comparison described in my AI-use record.

**Ownership and purpose:** I own the analysis and decisions in this memo. This project is educational and is not investment advice.

**To:** Investment Committee  
**From:** Lead Analyst  
**Subject:** Apple position and system readiness  
**Decision context:** Hypothetical information cutoff of November 3, 2025, 11:59 p.m. Eastern; hypothetical execution no earlier than the next trading session.

## Recommendations

I recommend **freezing additional Apple purchases** and conditionally reducing the hypothetical existing position by **$125,173.92**. At the reference price and under the specified scenario, the remaining holding would be approximately **$74,826.08**, or **0.748%** of the $10 million portfolio. This would restore compliance with the modeled $50,000 scenario-loss budget. I would defer execution until the material evidence limitations are addressed and the committee approves the action; the calculation does not assume an actual trade.

I recommend **REVISE** before approving the system for decision use. It integrates corporate valuation with portfolio risk and passed the documented conditional calculation and technical checks. However, unresolved source timing, finance-lease accounting, terminal-value sensitivity and independent reproducibility limitations prevent unconditional approval.

## Evidence and decision logic

My hypothetical mandate starts with a **2% Apple position** ($200,000) and **98% cash**, a **5% maximum Apple allocation**, a **15% minimum margin of safety**, and a maximum loss of **0.5% of portfolio value** ($50,000) in the downside scenario. The investment horizon is five years; the downside test instead assumes an immediate hypothetical repricing and a 0% cash return.

The historical Apple closing reference price is **$269.05 per share**. My base-case DCF estimates **$116.41 per share**, producing a **−131.12% margin of safety** using `1 − reference price / base value`. The valuation eligibility gate therefore **FAILS**. The approved AI-reviewed downside value is **$89.27 per share**; applying the resulting loss fraction to the existing position gives a modeled loss of **$133,643.24**, above the $50,000 budget. Risk compliance therefore also **FAILS**. The risk budget permits approximately **0.748%** of the portfolio in Apple, below the 5% concentration cap, and permits no additional purchase. These are conditional model calculations, not observed future losses.

The approved downside case includes my **0.5 percentage-point product gross-margin stress**. Apple's filing supports the historical direction of the margin change, but it does not establish the size or persistence of future pressure. I selected the stress as a modeling assumption after reviewing the AI outputs, not as a forecast supplied by the filing.

## Personal validation and AI review

I completed seven personal verification checks, including reviewing Apple's original financial statements and independently recalculating key valuation and portfolio-risk figures using my calculator.

For my locked changed-input experiment, I wrote and committed my prediction before running the changed scenario with AI closed. The results fell within my predicted valuation range and confirmed the expected direction of the risk changes. I also reviewed the predicted and actual results with AI assistance.

I compared outputs from Purdue GenAI Studio and Claude, challenged the interpretation of historical margin pressure, and approved the stress assumption based on my own judgment. My calculations, original prediction, experiment results and AI-assisted reflections are documented in the supporting validation records.

See my [personal verification record](../validation/personal-verification-record.md), [locked prediction](../validation/locked-changed-input-prediction.md), and [post-experiment record](../validation/locked-changed-input-post-experiment.md).

## Limitations and reconsideration

The model uses approved assumptions, including **2.5% terminal growth**, **15% terminal incremental ROIC** and a **0% cash scenario return**. Its base valuation is sensitive to terminal assumptions: about **70% of enterprise value** comes from the discounted terminal value. Finance-lease accounting remains incomplete; the documented partial sensitivity is not a full correction. The exact Treasury publication time for the cutoff date and contemporaneous availability of the price evidence remain unverified. Evidence readiness is therefore **UNVERIFIED**, separately from the known valuation and risk failures. The same-machine clean-clone checks used Python 3.13.17 and did not verify every interaction, a different machine or the documented 3.13.15 version.

I would reconsider additional purchases only if **both** the valuation gate and portfolio-risk constraints pass using supportable, verified inputs. I would reassess the proposed reduction if updated calculations produce a different risk-permitted allocation. I would reconsider system approval after the material limitations are addressed and the committee reviews the remaining risks. The model cannot establish an executable price, the probability of the downside scenario, or future investment performance.

Supporting sources, calculations, AI review and validation are documented in the [source manifest](source-manifest.md), [AI comparison record](ai-comparison-record.md), [validation and AI-use record](validation-and-ai-use.md), and [clean-run record](../validation/clean-run-preparation.md).
