# Video 2 — Technical code walkthrough

Misri Shah | FIN 43900

[Watch recording](https://youtu.be/-01A_FiEpOU)

Transcript edited from automatic captions for punctuation, terminology and confirmed transcription errors; timestamps are from the original recording. This is a lightly cleaned transcript, not a new script.

**00:00:01**

Hi, this is Misri Shah and this is the technical walkthrough of my FIN 43900 capstone, the integrated corporate valuation and portfolio risk decision system for the Meridian Foundation. I used ChatGPT for planning and GitHub Copilot for development and testing and Purdue's generative AI API for corporate risk assessment.

**00:00:19**

I take responsibility for my analysis and decisions. The project is for educational purposes only and is not investment advice. In this video, I'll explain how my Python code performs the financial calculations, integrates my previous projects, and validates the resulting outputs. So, as you can see over here, this is my entire system architecture and all the these are all the bigger folders.

**00:00:42**

I've done the code check, I have my docs, I have my data, I have my tests that I performed and I also have all the outputs. It is divided into several Python modules. corporate.py contains my Microsoft valuation calculations. Uh as you can see over here from project one, it contains my portfolio construction and mandate analysis from project 2. Integration.

**00:01:07**

py connects these financial components while scenarios.py handles stress testing. The AI risk module processes and validates corporate risk assessments and the app.py brings these components together through Streamlit which I will be show showing you in later in this video and in video 3. This modular structure allows me to test individual calculations without running the entire application.

**00:01:29**

Now moving on to the specific code. I will first talk about the define value per share code. As you can see over here, this is the code I've written. This function calculates Microsoft's intrinsic value using the free cash flow to the firm methodology. The function accepts inputs for the weighted average cost of capital terminal growth and changes to the annual cash flow growth assumption.

**00:01:51**

As you can see over here, the function parameters and the input validation. These are the parameters and the validation. The validation checks prevent fin. and financially invalid assumptions such as terminal growth exceeding the discount rate. Moving on to the cash flow projection loop as you can see over here.

**00:02:15**

Here each year's projected cash flows calculated using the previous year's cash flow and the relevant growth assumption. The projected cash flows and terminal value are then discounted to present value. So from to the final equity calculation as you can also see over here after adjusting enterprise value for non-operating cash and debt the function divides equity value by diluted shares outstanding this produces my baseline FCFF valuation of approximately $197.71

**00:02:38**

 per share moving on to another function in the portfolio.py another function is the define portfolio metrics as you can see over Here over here as you can see the covariance and variance part of the function. This function calculates portfolio return volatility and reserve allocation.

**00:03:05**

The covariance matrix combines the individual ETF volatilities with their correlations. The matrix multiplication calculates portfolio variance accounting for both individual asset risk and the relationships between the assets. Over here you can see the return dictionary, the returns, volatilities and correlations as well as the expected return volatility and the reserve share.

**00:03:31**

The expected return is calculated as weighted average while volatility is a square root of portfolio variance. The reserve allocation is calculated by adding the weights of BIL and IEF. These calculations produce a modeled expected return of 6.58% volatility of approximately 9.99% and a reserve allocation of 20%.

**00:03:52**

Moving on to another function that I want to talk about. It is the historical portfolio metrics. Over here as you can see the see the initialization of portfolio. Holdings, the monthly iteration and the annual rebalancing. One important correction I made after reviewing my Project 2 feedback was improving the historical portfolio calculation.

**00:04:16**

Previously, the model applied constant target weights to each every month's return. This effectively assumed monthly rebalancing even though the foundation's mandate specifies annual rebalancing. In the revised implementation, I initialize the portfolio using its target allocation and allow the individual holdings to change in value as monthly returns occur.

**00:04:34**

The portfolio is rebalanced at the first available month-end observation of each calendar year. This allows asset weights to drift between rebalancing dates and more accurately reflects the modeled investment mandate. The corrected full sample and annualized arithmetic return for my candidate portfolio is approximately 6.69% compared with 6.64

**00:04:53**

% under the previous calculations. These historical results are calculated separately from my classroom expected return assumptions. Another function that I want to talk about in the portfolio folder worksheet is the max drawdown one. As you can see over here the wealth calculation, the starting wealth and the running maximum.

**00:05:17**

I also corrected the maximum drawdown calculation. The function begins with normalized starting wealth of $1 and compounds to the subsequent monthly returns. It then compares portfolio wealth with its previous running maximum. including starting wealth is important because otherwise a loss during the first month could be missed.

**00:05:35**

This correction ensures that the historical drawdown calculation captures losses from the beginning of the investment period. Another function that I also want to talk about is the evaluate CPI plus 4 objective. Over here you can see the input requirements and the PASS/FAIL conditions. Another improvement was making my mandate checks responsive to new evidence.

**00:05:59**

Previously, the CPI plus 4% objective could not be dynamically evaluated. This revised function accepts inflation observations portfolio returns and cost assumptions. It evaluates the objective using rolling 5-year periods when sufficient aligned information is available. If the necessary information is missing, the function returns unknown rather than incorrectly declaring compliance.

**00:06:21**

Another function that I want to talk about in the same Python file is evaluate calendar year loss. The function applies a similar approach to the calendar year loss requirement. It accepts a numerical loss threshold and a portfolio performance information. Depending on the evidence, it can return pass, fail or unknown.

**00:06:37**

The actual foundation threshold remains unresolved, but the implementation can now respond when sufficient information becomes available. This means my recommendation is conditional on evidence rather than permanently hardcoded. Now moving on to the integration.py file. I will be talking about the effective MSFT exposure function.

**00:07:01**

the as you can see the evidence valuation and the exposure man exposure multiplication this function creates the central financial connection between my two previous projects it receives the portfolio's allocation to VT and the evidence establishing Microsoft's weight within VT if the holdings evidence is unavailable or invalid the function returns none rather than assuming that Microsoft exposure is zero with verified holdings evidence multiplying the 60% VT allocation by Microsoft's 3.3

**00:07:27**

% weight produces an indirect Microsoft equity exposure of 1.98%. Another function I want to talk about is a value valuation convergence scenario. Over here you can see the intrinsic value to reference price calculation and the portfolio impact calculation as part of this function. The next it function compares Microsoft's intrinsic value with its historical reference price.

**00:07:52**

The resulting hypothetical convergence returns is multiplied by the indirect exposure to estimate an isolated portfolio impact. This is how a change in corporate valuation propagates into my portfolio analysis. This result is an illustrative sensitivity, not a price forecast or estimate of the total portfolio. risk.

**00:08:10**

Moving on to the scenarios.py file. I will talk about the function FCFF growth stress test. Over here you can see the baseline and the where the baseline and the changed valuations are calculated. The function performs my changed input experiment by calling the same corporate valuation function twice.

**00:08:33**

The first calculation uses the baseline assumptions while the second applies a -2 percentage point shift to annual FCFF growth. Both valuations are passed into the integration component while holding the remaining assumptions constant. Reusing the same valuation function isolates the changed input and avoids creating inconsistent formulas for the baseline stress scenarios.

**00:08:53**

The original prediction and experiment results remain preserved. Moving on to the AI risk file, I will talk about the validate AI output. Over you can see the JSON parsing and evidence validation conditions. Over here, the AI risk module contains a validation function that checks generated risk findings before they can be used in the analysis.

**00:09:18**

It checks the response structure, required field source identifiers, and supporting evidence. These controls prevent unsupported information from automatically entering my financial calculations. Human review is still necessary because a structurally valid response can contain an incorrect financial interpretation.

**00:09:35**

The AI component identifies relevant risk channels but does not independently determine my investment recommendation. Now moving on in the tests folder I will go to the test final financial repairs Python file and I will search for the function define test first month drawdown preserve starting wealth.

**00:10:00**

Over here you can see the this part of the function the monthly that starts with monthly. Rather than simply checking whether the program runs, I develop tests with independently understandable expect. results. So in this example, the portfolio loses 10% during the first month and remains unchanged in the second month.

**00:10:19**

The expected maximum drawdown is therefore negative 10%. The assertion verifies that the corrected function produces that result. Another function that I want to talk about in this file is the test annual rebalances uses calendar year dates. This test uses synthetic asset returns to verify that annual rebalancing occurs on the expected dates and produces different results from monthly rebalancing.

**00:10:46**

I also want to talk about this function. This test supplies illustrative financial evidence and verifies that the mandate status can change. The committee gate is also tested to ensure that passing mandate checks does not automatically clear every remaining system limitation. These synthetic values test the functionality.

**00:11:03**

They are not actual foundation evidence. The specific tests above are presented in the uploaded GitHub file on Brightspace. Now moving on to the VS Code terminal. I will show you how I'm going to stop my Streamlit application. I'm going to show you how I'm going to stop my Streamlit application.

**00:11:28**

I'm going to show you how like run this test. It basically says over here ran 47 tests. Okay. I use Python's unit test framework to run the complete validation suite. These tests cover corporate valuation, portfolio calculations, annual rebalancing, drawdown, mandate, evaluation, AI validation, and cross component failures.

**00:11:48**

Over here, as you can see the final result, the completed application now passes all 47 automated tests. I will now demonstrate the calculated financial outputs in the application on my Streamlit app. The Streamlit demonstration, I'm going to start with the portfolio sensitivity results and the I'll go in the portfolio analysis tab of the site.

**00:12:12**

I scroll to the new historical results and the sensitivity section. The revised portfolio analysis displays the corrected annual rebalancing results and the executed portfolio sensitivity tests. Reducing VT's expected return by 1 percentage point decreases the candidate's portfolio modeled expected return from 6.58% to 5.98%.

**00:12:41**

The estimation window sensitivity also shows that the most recent 36 months produce substantially higher historical returns than the full sample. This demonstrates why I should not rely on a single historical estimation window. Moving on to the financial stress testing section. The financial stress test section displays the results generated by the scenario functions.

**00:13:03**

Reducing annual FCFF growth by 2 percentage point decreases Microsoft's intrinsic value from $197.71 to $182.67. The hypothetical per portfolio impacts also become more negative demonstrating the connection between the corporate and the portfolio components. Now moving back to the committee dashboard. Overall, I developed a modular financial application and improved its implementation by correcting annual rebalancing, drawdown, and mandate evaluation.

**00:13:33**

The system now produces actual sensitivity results and has passed 47 automated tests. However, technical functionality does not establish financial suitability. My investment action remains not to authorize implementation or a pilot and my separate system approval recommendation remains defer until the outstanding financial requirements are addressed. Thank you.

