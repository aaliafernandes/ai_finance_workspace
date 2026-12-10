# Planned architecture and financial contract

Status: design only; no application or calculation has been implemented or tested.

1. A source gate admits identified material published no later than the after-close cutoff. Preserve source, publication and retrieval dates, units, and locators. Exclude later filings and document hindsight risk.
2. Purdue GenAI Studio proposes structured claims linking eligible source passages to named operating drivers. Validate the schema, source IDs, locators, dates and numeric claims. The student reviews the passage, accepts, corrects or rejects the interpretation, and independently selects any numerical assumption. Invalid, unavailable or unreviewed required evidence blocks decision-ready output. Record prompt, model/version when exposed, date, output, disposition and a substantive challenge. If API access fails, the course permits the exact prompt, pasted output and validation manual protocol; its result remains subject to the same checks.
3. Corporate module computes FCFF, WACC, enterprise value, equity bridge, base and downside per-share values, and sensitivities. The reviewed evidence affects a documented driver or downside scenario; no AI-created numeric assumption passes automatically.
4. Investment module receives the same dated reference price, base value and downside value, plus mandate inputs. It evaluates valuation eligibility, scenario loss, direct-position cap, existing holding and any required reduction. Missing, inconsistent, stale or invalid material inputs yield STOP/UNVERIFIED, not a recommendation.
5. Interface and visible output present inputs, sources, assumptions, as-of date, results, failures, limitations and both student-owned decisions: investment action and system approval/revision/deferral/rejection. No final decision is prescribed here.

## Calculation contract

Let P be the reference price, Vb base value, Vd downside value, w current Apple weight, and rc the cash scenario return, confirmed as zero. The downside is an immediate hypothetical repricing to Vd, separate from the five-year investment horizon. Require positive finite P and Vb, consistent currency/date/share basis and nonnegative finite Vd. Margin of safety = (Vb - P) / Vb; eligibility requires at least 15%. A failed gate freezes additional purchases and flags review of the existing position; it does not automatically sell.

Apple scenario return rA = Vd / P - 1. Portfolio scenario return = w*rA + (1-w)*rc. Scenario loss is max(0, -portfolio scenario return). Compare with 0.005. If breached, calculate the greatest feasible lower weight satisfying the loss limit and the 5% cap, and show reduction = current weight minus that weight. Verify feasibility and distinguish no solution, zero-loss and non-monotonic cases; do not divide by zero. For rc=0 and negative rA only, the risk cap simplifies to 0.005 / (-rA), subject to 5% concentration. Proposed post-sale weights assume proceeds move to cash with no costs or taxes; those simplifications must be disclosed and confirmed or revised. If the gate passes, the permitted incremental purchase is limited by the risk cap, concentration and available cash. Scenario values are hypothetical repricing values, not probabilities, VaR, a guaranteed loss ceiling, or five-year price targets.

Shared-price and as-of consistency is a hard contract. A deliberate mismatched price or date must stop downstream output and be recorded as the cross-component failure test. Preserve separate evidence of independent arithmetic checks, boundary tests, AI challenge and clean-run verification.

## Planned layout

`docs/` planning and eventual decision/validation records; `data/raw/` immutable source extracts with provenance; `data/processed/` documented derived inputs; `src/` finance, evidence and risk modules; `app/` web entry point; `tests/` independent and boundary checks; `outputs/` visible executed results; `validation/` evidence including the future locked record. These are planned destinations, not claims they already exist. No execution date or prediction has been selected.
