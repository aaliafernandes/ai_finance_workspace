# VIDEO 2 TRANSCRIPT

## Technical Architecture and Validation

Presenter: Aalia Fernandes

Duration: 10:27

**0:00**

Hi, my name is Aalia Fernandes, and in this video, I'll be going over the technical architecture and validation of my Integrated Equity Valuation and Portfolio Risk Decision System.

**0:11**

For this project, I used ChatGPT for planning and review, OpenAI Codex for development and documentation, and Purdue GenAI Studio and Claude for my AI evidence comparison.

**0:25**

I own the analysis and decisions made throughout this project. This project is for educational purposes and is not investment advice.

**0:34**

I'll explain how the system takes historical financial data, converts it into a valuation, and then uses that valuation to make a portfolio risk decision.

**0:42**

I've also included installation and launch instructions in my README so that another user can reproduce and run the application.

**0:52**

Starting with the data, I selected an information cutoff of November 3rd, 2025, at 11:59 p.m. Eastern Time.

**1:01**

My source manifest documents where the financial data and market inputs came from, along with their financial units and limitations.

**1:08**

I used Apple's historical closing price of $269.05 as my reference price rather than assuming that a trade could actually be executed at that price.

**1:23**

I also used a 10-year Treasury rate of 4.13%.

**1:28**

However, its exact publication time on that cutoff date remains unverified.

**1:35**

The equity risk premium is a January 2025 estimate rather than a November market observation.

**1:45**

This file contains the historical financial data used by the valuation model. An important distinction I made was separating Apple's reported historical figures from my own assumptions about future growth, margins and other financial drivers.

**2:17**

Moving on to the corporate finance component, the model begins by forecasting Apple's operating performance.

**2:26**

To calculate free cash flow to the firm, I take after-tax operating income, add depreciation, subtract capital expenditures, and account for changes in operating working capital.

**2:40**

Here you can see the weighted-average cost of capital calculation.

**2:49**

The model calculates the weighted-average cost of capital, which is used to discount the projected future cash flows.

**2:56**

One improvement I made from my previous valuation project was incorporating normalized terminal reinvestment. I selected a terminal growth rate of 2.5%.

**3:05**

And an incremental return on invested capital of 15%. Dividing growth by incremental return gives a terminal reinvestment rate of approximately 16.67%.

**3:18**

This allows the model to account for the reinvestment required to support long-term growth rather than assuming that growth comes without additional investment.

**3:26**

Finally, the model converts enterprise value into equity value by adding financial assets, subtracting the operating liquidity reserve and debt, and dividing by the adjusted share count.

**4:00**

The next step was integrating the corporate finance component with the investment management component. Rather than treating them as two separate analyses, the system passes the base and downside valuations directly into the portfolio risk calculations.

**4:15**

The base valuation is compared with the reference price to determine whether the investment meets the required margin of safety.

**4:23**

The downside valuation is then used to estimate the potential loss on the existing Apple position. Based on that downside loss and the portfolio's maximum permitted loss, the system calculates a maximum risk-permitted allocation.

**4:36**

This allows the system to translate a valuation assumption into an actual portfolio decision.

**4:48**

Another important component of the system is the AI evidence workflow.

**4:54**

Rather than allowing AI to directly generate financial forecasts, I use it to identify relevant evidence from a historical filing and connect that evidence to a financial driver.

**5:02**

The validation code checks the structure of the response, the source ID, whether the quotation matches the original source, and whether the selected financial drivers and direction are permitted.

**5:18**

It also screens certain numerical assertions, although it cannot identify every possible unsupported forecast.

**5:31**

The system also supports a manual AI workflow where the original AI response can be loaded and validated. However, loading an AI response doesn't automatically approve it.

**5:39**

The source evidence and replacement numerical assumptions require human review before those assumptions can flow into the downside valuation.

**5:46**

This was important to me because I wanted AI to contribute to the financial analysis without giving it complete control over the investment decision.

**6:00**

Now I'll demonstrate one of the safeguards that connects the corporate finance and investment management components.

**6:09**

Both components need to use the same reference price for their calculations to be consistent. Currently, the approved reference price is $269.05.

**6:19**

As you can see right there, I'll intentionally introduce a contradiction by changing only the portfolio reference price.

**6:38**

There you can see I get the alert.

**6:44**

The application identifies the inconsistency and stops displaying the financial results.

**6:50**

This prevents the user from making a portfolio decision based on two components that are using conflicting assumptions.

**6:59**

Instead of silently continuing with inconsistent inputs, the system requires the issue to be corrected first.

**7:12**

I have now reset the application to restore the approved reference price.

**7:16**

Another improvement I made was separating the different decision statuses. For example, if the portfolio fails its risk requirement, the failure remains visible even when the evidence status is unverified.

**7:32**

The system doesn't allow uncertainty about the evidence to hide any already identified financial risk.

**7:40**

Additionally, purchases remain blocked when the required valuation or risk rules fail or when the evidence remains unverified.

**8:05**

In addition to the application's built-in safeguards, I also performed several personal verification checks.

**8:13**

I checked selected financial statement figures directly against Apple's filing and independently recalculated several important financial inputs and results.

**8:22**

Separate validation code was also used to reconstruct the forecast and discounted cash flow calculations.

**8:31**

However, these checks use the same underlying financial inputs and assumptions, so they verify the calculations rather than proving that the forecast will actually occur.

**8:45**

To evaluate reproducibility, I also launched the project from a clean local clone using a separate Python environment.

**8:52**

The installation, dependency checks, automated tests and two-tab application launch were successful using Python version 3.13.17.

**9:04**

The updated working project later passed 18 automated tests and six validation scripts.

**9:12**

However, I want to acknowledge that a complete cold run on a separate machine, all clean-clone application interactions, and the documented Python 3.13.15 version remain unverified.

**9:28**

I documented the validation results and the limitations so that a reviewer can understand what was tested and what remained unverified.

**9:41**

I also included a separate executed-results file that allows a reviewer to examine the approved financial outputs without having to run the application themselves.

**9:49**

Overall, the system integrates historical financial data, corporate valuation, AI-reviewed evidence, and portfolio risk management into a single decision-making application.

**9:58**

The main purpose of these safeguards is to ensure that the financial calculations are consistent, that assumptions are transparent, and that invalid inputs do not silently produce investment recommendations.

**10:13**

In my next video, I'll present the actual financial findings and my recommendations from the perspective of an investment committee.

Thank you.
