# Recording outlines and scripts

These are scripts, not transcripts or claims of completed recordings. Speak naturally and describe only what actually happens. Show my face on camera and state the AI-use and ownership/educational disclosures at the opening of each video. Record actual titles, durations, timestamp indices, YouTube links, access checks and transcripts after the final uploads. Videos must be Unlisted or Public, never Private. Maximums: 6:00, 10:00 and 8:00. The timing estimates below are plans, not measured durations.

## Video 1 — Research and AI review

**Audience and purpose:** Explain the research process and a substantive challenge to AI. Planned length: about 3–4 minutes; maximum 6:00.

**Outline:** Opening disclosures; original filing and shared AI prompt; compare actual responses; challenge and user judgment; safeguards and lesson.

**Script:**

I used ChatGPT for planning, explanations and review, Codex for development and documentation, and Purdue GenAI Studio and Claude for the evidence comparison I will discuss. I own my analysis and decisions. This project is educational and is not investment advice.

My research question was how Apple business evidence could inform a portfolio risk decision. I used Apple's fiscal 2025 annual filing and focused on its discussion of product gross margin. The filing reported a historical decline and discussed product mix and tariff costs, partly offset by favorable costs.

*[Show the saved common prompt, source passage and the two original responses.]*

I gave the same prompt and excerpt to Purdue GenAI Studio and Claude independently. Both identified the correct historical direction and financial driver. Gemma's response followed the requested JSON format; Claude's response included more context, but its raw response had extra text and failed strict JSON parsing. The separately extracted JSON is labeled in my records.

I challenged Gemma's low uncertainty description. I can have relatively high confidence that a reported historical margin declined without knowing how much future margins will change or how long pressure will last. Neither response supplied enough evidence to choose a future numerical decline. I chose an additional half-percentage-point stress myself and treated it as a scenario assumption.

I checked both quotations against the filing and reviewed their interpretations. Loading an AI response does not approve it; I had to verify the source and approve the numbers. This comparison taught me to check both financial meaning and technical usability, and to keep my judgment separate from an AI response. My personal browser inspection also found display errors that automated checks had missed, showing me why I need to review how results are communicated.

## Video 2 — Technical overview and validation

**Audience and purpose:** Show how an informed user can reproduce and test the system. Planned length: about 4–5 minutes; maximum 10:00.

**Outline:** Opening disclosures; repository and README; corporate-to-risk data flow; AI safeguards; live shared-input failure and reset; reproducibility limitations.

**Script:**

I used ChatGPT for planning, explanations and review, Codex for development and documentation, and Purdue GenAI Studio and Claude for the evidence comparison. I own my analysis and decisions. This project is educational and is not investment advice.

*[Open the submitted repository and show the README, `src/integrated.py` and `src/valuation.py`.]*

The README explains how to install dependencies, run the checks and launch the Streamlit application. I adapted the Apple forecast and valuation from Project 1 and the mandate and stress-testing patterns from Project 2. The corporate component produces a base value and downside value. The investment component uses the base value for a purchase-eligibility test and the downside value for the portfolio scenario-loss and position-size calculations.

The valuation includes an enterprise-to-equity bridge and a terminal reinvestment assumption. I selected a 15% terminal incremental return on invested capital and tested 10% and 20% sensitivities. These are assumptions, not observed future returns. Finance-lease accounting remains incomplete and is disclosed; the partial sensitivity is not a full correction.

*[Show `src/ai_evidence.py` and `src/manual_ai_workflow.py`.]*

The AI review checks the response structure, quotation and allowed driver; it requires source review and human approval before replacing a numerical path. The digit screen cannot catch every unsupported forecast. The approved path flows through the DCF and the portfolio calculation.

*[Open the running app. Change the sidebar portfolio reference price from USD 269.05 to USD 268.00. Show the STOP message and suppressed results, then select Reset to approved case. Do not change the locked-experiment input.]*

Here I deliberately entered an inconsistent reference price. The application stops instead of mixing valuation and portfolio prices. Reset restores the reference input. The project also contains conditional independent calculations and boundary checks; a known risk failure remains visible even when evidence is unverified.

For reproducibility, a same-machine local clone passed dependency installation, pip check and a two-tab launch using Python 3.13.17. The working project later passed 18 tests and six validation scripts using that environment. This does not establish a separate-machine cold run, all clean-clone interactions or the documented 3.13.15 version. Direct dependencies are pinned; pip resolves transitive dependencies. The README and validation record explain the remaining limits.

## Video 3 — Committee presentation and live application

**Audience and purpose:** Present the two-part committee decision and its conditions. Planned length: about 3–4 minutes; maximum 8:00. **Begin with the application already running and visible.**

**Outline:** Live application and opening disclosures; mandate and key results; investment action; system disposition; limitations and reversal triggers.

**Script:**

*[Show the running Committee overview immediately.]*

This is my Integrated Equity Valuation and Portfolio Risk Decision System. I used ChatGPT for planning, explanations and review, Codex for development and documentation, and Purdue GenAI Studio and Claude for evidence comparison. I own my analysis and decisions. This project is educational and is not investment advice.

The hypothetical portfolio is $10 million, with a 2% Apple position and 98% cash. My mandate sets a 5% Apple limit, a 15% minimum margin of safety and a $50,000 scenario-loss budget. The five-year horizon differs from the immediate hypothetical downside repricing.

*[Point to the displayed reference price, base value, reviewed downside value, loss and allocation metrics.]*

At a historical reference price of $269.05, my base valuation is $116.41 and the valuation gate fails. The reviewed downside value is $89.27. The existing position's scenario loss is $133,643.24, above the $50,000 budget. The scenario risk limit permits about 0.748% in Apple, so risk compliance fails. Evidence readiness is separately unverified.

I recommend freezing additional purchases and conditionally reducing the existing hypothetical position by $125,173.92, leaving about $74,826.08. I would defer execution until material evidence limitations are addressed and the committee approves the action. I also recommend that the committee **revise** the system before approving it for decision use.

The result depends heavily on terminal assumptions. Finance-lease accounting is incomplete, and historical Treasury publication timing and contemporaneous price availability remain unverified. The model does not establish an executable price or the probability of the scenario.

I would reconsider purchases only when both the valuation gate and risk constraints pass using supportable, verified inputs. I would reassess the reduction if updated calculations change the risk-permitted allocation. I ask the committee to review the conditional reduction and require revisions before approving the system for decision use.
