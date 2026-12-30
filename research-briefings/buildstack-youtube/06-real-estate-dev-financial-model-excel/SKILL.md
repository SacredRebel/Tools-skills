---
name: real-estate-development-excel-underwriting
description: Build and audit a small real-estate development or short-term-rental underwriting workbook in Excel, from input assumptions through total project cost, lender-recognized direct costs, monthly construction draws, operations, refinance/disposition and date-aware returns. Use when a transparent monthly proforma is needed before investor, acquisition or lender review.
---

# Real-Estate Development Excel Underwriting Skill

Derived from Renzo Sanio video `V9tVkdcyrRk`, “How to Build a Real Estate Development Financial Model in Excel (Step by Step),” but corrected and hardened. The source lesson builds a simplified short-term-rental development model. This skill does **not** provide investment, tax, legal, appraisal, accounting or lending advice, and it does not validate market assumptions.

## When to use

Use this when you need to:

- Build a transparent monthly development proforma from a blank workbook.
- Connect revenue/expense assumptions to NOI, total project cost, debt sizing, equity required, cash flow and returns.
- Expose the difference between total project budget and costs a lender will recognize.
- Model a simple construction draw, interest reserve, cash-out refinance, sale payoff, XIRR, equity multiple, profit, cash-on-cash and DSCR.
- Audit a real-estate spreadsheet for broken timing, sign, reference or total-control logic.

Do **not** use it when:

- You need institutional-grade sensitivity/scenario underwriting without adding those controls.
- You need a true lender draw schedule, interest-reserve account mechanics, partnership waterfall, tax model or construction interest precision.
- You need seasonal/month-by-month STR revenue, lease-up/ramp, cap-rate validation, replacement reserves or capital-expenditure modeling without extending the workbook.
- You are using Excel for Mac/web and expect the Excel 4 CRE add-in shortcuts to work; A.CRE states the add-in is PC-only.

## Prerequisites

1. Microsoft Excel for Windows if using the Excel 4 CRE shortcuts. The core formulas work in any modern spreadsheet, but ribbon/shortcut paths differ.
2. Optional: A.CRE “Excel 4 CRE” add-in. Official boundary: free beta, PC Excel only, open VBA, not Mac/web, may conflict with custom Quick Access Toolbar settings. Install only with permission.
3. Evidence-backed assumptions: comp revenue/occupancy/average stay, utility/tax/insurance quotes, cost estimates, lender term sheet, appraised-value view, exit-cap evidence.
4. Basic Excel audit habits: `F2` inspect precedents, `F4` cycle references, `Ctrl+Shift+Arrow` select ranges, formulas-only paste.
5. A written input register: every input, source, date, units, owner and confidence. The video does not require this, but real underwriting should.

## Demonstrated tutorial values — test data, not universal assumptions

| Item | Demonstrated placeholder |
|---|---:|
| Comp annual revenues | $100,000 / $120,000 / $110,000 |
| Comp occupancy | 90% each |
| Cleaning fee / average stay | $100 / 2.1 nights |
| Sales / occupancy tax | 5.3% / 5.0% of revenue |
| Assessed value / mill rate | $400,000 / $0.569 per $100 |
| Insurance | $3,500/year |
| Contingency / developer fee | 10% / 5% of hard+soft costs |
| Construction LTC / rate / term | 90% / 8.5% / 12 months |
| Permanent appraisal / LTV / rate / term | $550,000 then $650,000 test / 80% / 6.75% / 360 months |
| Exit cap / closing costs / hold | 12% / 5% / 2-5 years |
| Revenue and expense growth | 3% each |

## Modeling conventions

1. **Blue font** = hard-coded input. The instructor states blue as RGB `(0,0,255)`.
2. **Black font** = calculation in place.
3. **Green font** = reference to another part of the workbook.
4. **Yellow fill** = unfinished/come-back-later output or a high-impact assumption, depending on context. Define your own exact meaning in a legend.
5. **Beige/light fill** = input assumption cells in the demonstration.
6. Never type units or labels into numeric cells. Use `Ctrl+1` custom number formats such as `0.00% "expense ratio"` or a months suffix while preserving numeric behavior.
7. Use `F4` deliberately: lock row, column or both before copying. Inspect copied formulas with `F2`.

## Workbook architecture

The source video does not expose most exact row numbers. The following is a clean-room reference layout that makes the method executable. It intentionally preserves the one spoken address, hold period `G132`.

- Columns B:G: inputs, detailed budget, financing.
- Revenue inputs rows 16-19; row 19 is total/average comp revenue and `G19` is annual revenue.
- Expense inputs rows 22-41; row 41 is total expenses and `G41` is annual expenses.
- NOI input summary rows 44-46; `G46` is annual NOI.
- Column H: row labels.
- Column I: checks and growth inputs.
- Column J: annual/reference totals.
- Columns K:CE: months 0-72.
- Row 12 year, row 13 month, row 14 date; `J14` acquisition date.
- Detailed budget:
  - land inputs `G51:G54`
  - hard inputs `G57:G59`
  - soft inputs `G63:G87`
  - contingency amount `G90`, interest reserve `G91`, developer fee `G92`, detailed total `G93`
  - direct-cost yes/no switches `F51:F92`
- Budget summary:
  - land `G96`, hard `G97`, soft `G98`, contingency `G99`, interest reserve `G100`, developer fee `G101`, total `G102`, equality check `G103`
- Financing:
  - direct costs `G114`, LTC `G115`, construction loan `G116`, equity required `G117`, development budget `G118`, delta `G119`, construction rate `G120`, construction term `G121`
  - appraised value `G124`, LTV `G125`, permanent loan `G126`, permanent rate `G127`, permanent term `G128`, monthly payment `G129`
  - hold period `G132`, exit cap `G133`, exit closing cost `G134`
- Unlevered cash flow: investment rows 17-23, operations rows 26-28, disposition rows 31-33, net row 35.
- Levered cash flow: equity rows 39-40, refinance rows 42-44, operations rows 47-49, disposition rows 52-54, net row 56.

## Procedure

### 1. Set the visual and audit contract before modeling

1. Create a narrow left margin: select column A with `Ctrl+Space`, open width with `Alt,H,O,W`, set width `1`.
2. Build bordered summary sections. Useful sequences demonstrated:
   - outside border: `Alt,H,B,S`
   - autofit: `Alt,H,O,I`
   - insert row: `Shift+Space`, then `Ctrl+Shift++`
   - delete row: `Shift+Space`, then `Ctrl+Shift+-` or `Ctrl+-`
   - alignment: `Alt,H,A,L` / `Alt,H,A,C` / `Alt,H,A,R`
3. Add a legend for blue/black/green font and fill meanings.
4. Repair borders and fills after every row insertion/deletion.

### 2. Build the deal and return summaries

1. Deal Summary fields: address, acres, square footage, development budget, equity required, hold period.
2. Use fake/test inputs first, clearly marked. The instructor uses `1234 Las Vegas Ave, Nevada, 12345`, `2.5` acres and `1,000` square feet.
3. Return Summary:
   - unlevered: yield on cost, IRR, equity multiple, profit
   - levered: cash-on-cash, DSCR, IRR, equity multiple, profit
4. Yellow-fill return outputs until cash-flow rows exist.

### 3. Forecast revenue from comps

1. Use at least three comparable properties when enough true comps exist; do not manufacture weak comps just to reach a count.
2. Create rows `Comp #1`, `Comp #2`, `Comp #3` and columns `Occupancy`, `Monthly`, `Annual`.
3. Input annual comp revenue and occupancy from evidence such as AirDNA, actual operating statements or a documented comp set.
4. Total/annual revenue:

```excel
=AVERAGE(annual_comp_range)
```

5. Monthly revenue:

```excel
=annual_revenue/12
```

6. Paste formulas only with `Alt,H,V,F`; do not ordinary-paste over input formatting.

Important boundary: in the demonstration, comp revenue is already annual gross revenue. Occupancy is a comp attribute and turnover driver, not an additional haircut to annual revenue unless your comp source defines it that way.

### 4. Model operating expenses

Create categories and explicit helper inputs:

- Utilities: water, gas, electric, internet.
- STR-specific: cleaning, repairs and maintenance, supplies, software.
- Taxes and insurance: sales tax, occupancy tax, property tax, insurance.
- Other expense rows and total expenses.

Core conversions:

```excel
annual_cost = monthly_cost*12
monthly_cost = annual_cost/12
```

Cleaning logic demonstrated and arithmetic-validated:

```excel
turnovers_per_month = 30*average_occupancy/average_stay_duration
monthly_cleaning = turnovers_per_month*cleaning_fee
annual_cleaning = monthly_cleaning*12
```

The constant `30` is not spoken but is confirmed by the visible values: `30*90%/2.1 = 12.857` turnovers/month. Replace it with actual days/month or monthly booking data if you need precision.

Revenue-based taxes:

```excel
=$total_revenue*tax_rate
```

Property tax example:

```excel
=(assessed_value/100)*mill_rate
```

For the video's example, `$400,000/100*0.569 = $2,276/year`. The Warren County rate was externally verified for 2026, but jurisdiction/year/parcel overlays must be checked in real use.

### 5. Calculate NOI and expense ratio

```excel
NOI = revenue - expenses
expense_ratio = expenses/revenue
```

The demonstrated inputs reconcile to:

```text
revenue          110,000.00
expenses          45,454.57
NOI               64,545.43
expense ratio         41.32%
```

Use custom number formatting rather than typed text if appending labels such as `expense ratio`.

### 6. Build the total development budget

Required categories:

1. Land: purchase price and acquisition expenses.
2. Hard costs: contractor/construction contracts.
3. Soft costs: permits/inspections, design, surveys, FF&E, miscellaneous, financing/closing and other soft costs.
4. Contingency.
5. Interest reserve.
6. Developer fee.
7. Total development budget.

Do not omit miscellaneous project costs such as travel, meals, movers and gas if they are real project investment. They may not be lender-recognized direct costs, but they still consume cash.

In this lesson contingency and developer fee are both calculated on hard+soft costs, excluding land, interest reserve and the fee itself. This avoids circularity. Document the base explicitly.

Reference implementation:

```excel
G90 =SUM($G$57:$G$87)*$E90
G92 =SUM($G$57:$G$87)*$E92
G93 =SUM(G51:G92)
```

Budget summary:

```excel
G96  =SUM(G51:G54)
G97  =SUM(G57:G59)
G98  =SUM(G63:G87)
G99  =G90
G100 =G91
G101 =G92
G102 =SUM(G96:G101)
G103 =G93=G102
```

`G103` must be `TRUE`. Test it after row insertions and after changing inputs.

### 7. Add lender-recognized direct costs and financing assumptions

1. Add a `Direct cost?` switch column beside detailed budget rows.
2. Use Data > Data Validation > List with source:

```text
yes,no
```

3. Set switches only after asking the lender which rows count. Do not assume meals, furniture, developer fee or interest reserve are lendable.
4. Direct-cost total:

```excel
G114 =SUMIF($F$51:$F$92,"yes",$G$51:$G$92)
```

5. Construction debt and equity:

```excel
G116 =G115*G114
G117 =G118-G116
G118 =G102
G119 =G118-G114
```

Interpretation:

- `G116` construction loan amount.
- `G117` cash/equity required.
- `G119` budgeted cost the bank does not recognize. This is an early warning, not a rounding detail.

6. Permanent loan sizing under the video's two-close constraint:

```excel
G126 =MAX(G116,G124*G125)
```

7. Permanent monthly payment:

```excel
G129 =PMT(G127/12,G128,-G126)
```

This payment is principal and interest only. Taxes and insurance belong in operating expenses/escrow analysis, not inside this PMT result unless intentionally modeled.

8. Optional Goal Seek decision test: set the permanent loan amount one dollar above construction debt by changing appraised value. This reveals the appraisal threshold at which cash-out begins. In the tutorial example the threshold is about `$576,000`. Do not reuse that number; recalculate from the live project.

### 8. Build the month 0-72 timeline

Reference implementation:

```excel
K13 0
L13 =K13+1

K12 0
L12 =ROUNDUP(L13/12,0)

K14 =$J$14
L14 =EOMONTH($J$14,0)
M14 =EOMONTH(L14,1)
```

- `J14` is the acquisition date input. Format date cells with `Ctrl+Shift+3`.
- Month 72 is needed even for a maximum five-year hold because a year-five sale needs forward twelve-month/year-six NOI.
- If dates display as serial numbers, format them as dates; if `#####` appears, widen/autofit.

### 9. Build unlevered investment cash flow

Reference totals:

```excel
J17 =$G$96
J18 =$G$97
J19 =$G$98
J20 =$G$99
J22 =$G$101
```

Land in month 0:

```excel
K17 =(K$13=0)*$J17
```

Hard/soft/contingency equally spread through construction:

```excel
K18 =(K$13>0)*(K$13<=$G$121)*$J18/$G$121
K19 =(K$13>0)*(K$13<=$G$121)*$J19/$G$121
K20 =(K$13>0)*(K$13<=$G$121)*$J20/$G$121
```

Copy across K:CE. Add checks:

```excel
I18 =$J18=SUM($K18:$CE18)
```

Copy the check down for rows 19 and 20. All should be TRUE.

Developer fee in the month after construction:

```excel
K22 =(K$13=$G$121+1)*$J22
```

Net investment cash flow:

```excel
K23 =SUM(K17:K22)
J23 =SUM(K23:CE23)
```

### 10. Calculate simplified interest reserve, knowing its limit

The tutorial assumes land/month-zero spend approximately equals the equity contribution and treats later project spend as bank-funded. Interest in a month is based on cumulative hard+soft+contingency spend through the prior month:

```excel
K21 0
L21 =(L$13<=$G$121)*SUM($K$18:K$20)*$G$120/12
```

Copy `L21` through `CE21`. Then:

```excel
J21 =SUM(K21:CE21)
G91 =J21
G100 =G91
```

This deliberately avoids a circular reference. It is a simplified early-screening method, not a true draw schedule. For material projects, model actual loan advances, equity-first or pro-rata funding, lender retention, interest-reserve draws, fees and payoff mechanics.

### 11. Build operating cash flow

Year-1 references:

```excel
J26 =$G$19
J27 =$G$41
J28 =J26-J27
```

Growth inputs in `I26` and `I27`.

The video's demonstrated formula is:

```excel
K26 =(K$13>$G$121)*$J26/12*(1+$I26)^(K$12-2)
```

Do **not** use that exponent unchanged unless construction is always exactly 12 months. It hard-codes construction occupying project year 1. Use this corrected month-based version:

```excel
K26 =(K$13>$G$121)*$J26/12*(1+$I26)^MAX(0,ROUNDUP((K$13-$G$121)/12,0)-1)
K27 =(K$13>$G$121)*$J27/12*(1+$I27)^MAX(0,ROUNDUP((K$13-$G$121)/12,0)-1)
K28 =K26-K27
```

Copy K:CE. Test:

- first 12 months after construction sum to the year-1 amount if growth exponent is zero for that period;
- months 13-24 after operations use first growth step;
- setting growth to zero produces a flat untrended projection;
- changing construction duration moves the operations start correctly.

Conservatism note: the video deliberately excludes pre-opening bookings and spreads annual amounts evenly across months. That is simple and conservative in one sense, but unrealistic for seasonal STR markets. Add seasonality/ramp for real underwriting.

### 12. Build unlevered disposition and net cash flow

Exit flag and forward-NOI capitalization:

```excel
K31 =(K$13=12*$G$132)*SUM(L28:W28)/$G$133
K32 =-K31*$G$134
K33 =SUM(K31:K32)
```

Copy K:CE. Interpretation:

- exit occurs at month `12*hold_period`;
- sale value equals forward-looking twelve-month NOI divided by exit cap;
- seller closing cost is negative;
- month 72 must exist so a year-five sale still has twelve forward months.

Net unlevered cash flow:

```excel
K35 =(K$12<=$G$132)*(-K23+K28+K33)
```

Copy K:CE. Important control: the cutoff belongs in the net-cash-flow row, not in the operating rows. Forward NOI must continue past the sale month so the exit valuation can reference it.

### 13. Build levered investment cash flow

Total equity reference:

```excel
J39 =$G$117
```

Conservative early equity depletion:

```excel
K39 =MIN(K23,$J$39)
L39 =MIN(L23,$J$39-SUM($K$39:K39))
```

Copy `L39` through CE. Net levered investment cash flow:

```excel
K40 =K39
J40 =SUM(K40:CE40)
```

This assumes equity leaves as early as possible. Real funding order may differ; document any change because it can materially improve IRR.

### 14. Model refinance and cash-out

References:

```excel
J42 =$G$116
J43 =$G$126
J44 =J43-J42
```

Activate both loans at construction completion:

```excel
K42 =(K$13=$G$121)*$J42
K43 =(K$13=$G$121)*$J43
K44 =K43-K42
```

Copy K:CE. Positive cash out is cash received today but remains debt serviced later.

### 15. Build levered operating cash flow

Year-1 reference block:

```excel
J47 =J28
J48 =-$G$129*12
J49 =SUM(J47:J48)
```

Monthly rows:

```excel
K47 =K28
K48 =-(K47>0)*$G$129
K49 =SUM(K47:K48)
```

Copy K:CE. Debt service is negative; cash flow after financing is NOI plus negative debt service.

### 16. Build levered disposition and corrected loan payoff

Unlevered proceeds reference:

```excel
K52 =K33
```

The video demonstrates this payoff shape:

```excel
K53 =(K52>0)*PV($G$127/12,$G$128-K$13,$G$129)
```

That shape counts elapsed payments from land acquisition. Because the permanent loan starts after construction, use this corrected version:

```excel
K53 =(K52>0)*PV($G$127/12,$G$128-MAX(0,K$13-$G$121),$G$129)
```

Net levered proceeds and net levered cash flow:

```excel
K54 =SUM(K52:K53)
K56 =(K$12<=$G$132)*(-K40+K44+K49+K54)
```

Copy K:CE. Test the PV output against an amortization table at one known month. In the tutorial's `$520,000 / 6.75% / 360-month` example:

- payment: about `$3,372.71/month`
- demonstrated 24-elapsed-month balance: about `$508,530`
- corrected 12-payment balance at project month 24 after a 12-month build: about `$514,458`
- difference: about `$5,928` of overstated payoff

### 17. Calculate returns

Unlevered:

```excel
yield_on_cost = NOI/development_budget
IRR = XIRR(K35:CE35,K14:CE14)
equity_multiple = SUMIF(K35:CE35,">0")/-SUMIF(K35:CE35,"<0")
profit = SUM(K35:CE35)
```

Levered:

```excel
cash_on_cash = J49/equity_required
DSCR = J47/-J48
IRR = XIRR(K56:CE56,K14:CE14)
equity_multiple = SUMIF(K56:CE56,">0")/-SUMIF(K56:CE56,"<0")
profit = SUM(K56:CE56)
```

Interpretation:

- XIRR requires valid dates and at least one positive and one negative cash flow.
- Equity multiple ignores time; a 1.3x in one year and a 1.3x in ten years are not equivalent investments.
- DSCR 1.0 means operations exactly cover debt service with no residual cash.
- “Year 1” in this model means first operating year, not necessarily project calendar year 1.

### 18. Optional amortization-table cross-check

Columns: period, beginning balance, interest, principal, payment, ending balance.

```excel
interest = beginning_balance*annual_rate/12
principal = payment-interest
ending_balance = beginning_balance-principal
next_beginning_balance = prior_ending_balance
```

Start period 0 at the original permanent loan, extend through period 360, and verify final ending balance is zero. Use it to audit one PV payoff month, then hide or move the table if it clutters the model.

## Validation gates

Do not rely on the workbook until these pass:

1. `G103=TRUE`: detailed budget equals summary budget.
2. Every hard/soft/contingency row-total check is TRUE.
3. Sum of monthly investment cash flow equals total development budget unless a deliberate scope exclusion is documented.
4. Changing construction term moves hard/soft/contingency duration, developer-fee month, operations start and refinance month consistently.
5. First operating year sums to year-1 revenue and expenses when growth is zero.
6. Operations continue through the reversion year even though net cash flow stops after sale.
7. Exit value uses the twelve months after the selected exit month.
8. Construction loan amount is constant because the tutorial assumes interest-only construction debt.
9. Corrected permanent payoff equals amortization-table balance at the same permanent-loan age.
10. XIRR values/dates align and include both negative and positive cash flows.
11. Equity multiple denominator is positive capital invested.
12. Direct-cost yes/no toggles change direct cost, loan amount, equity required, delta and levered cash flow as expected.
13. All placeholder market inputs are either replaced with sourced inputs or clearly labeled example-only.
14. Before investor/acquisition use, add at minimum downside/base/upside scenarios for revenue, expenses, construction cost, construction duration, appraisal, exit cap, interest rate and lender direct-cost treatment.

## Failure modes and fixes

| Failure mode | Cause | Fix |
|---|---|---|
| Add-in shortcuts do nothing | Add-in absent or wrong platform | Confirm 4CRE ribbon; use PC Excel or native equivalents |
| Decimal shortcut confusion | Captions mishear angle-bracket keys as arrows | Official table: `Ctrl+Alt+>` / `Ctrl+Alt+<` for decimals; Ctrl+Alt+arrow separately jumps 12 cells |
| EOMONTH shows a serial number | Date format missing | `Ctrl+Shift+3`, widen column |
| Formulas copy wrong cells | Dollar signs wrong | Use repeated `F4`; inspect with `F2` after copying |
| Paste destroys formatting | Ordinary paste | `Alt,H,V,F` formulas-only; reapply number format |
| Custom units break math | Text typed into numeric cells | Use `Ctrl+1` custom number format |
| Budget total wrong | Rows inserted outside range | Maintain detailed/summary TRUE check |
| Developer fee circular | Fee base includes total cost | Use hard+soft base or explicitly design/enable circular solution |
| SUMIF zero | Quote/criteria/range mismatch | Criteria `"yes"`; identical row counts |
| Interest reserve inaccurate | Simplified land/equity assumption | Build true draw schedule for material projects |
| Boolean error | Missing parentheses/order of operations | Parenthesize comparisons and cash-flow sum explicitly |
| Operations start wrong | Static month references | Drive from construction term and test duration changes |
| Growth wrong | `year-2` exponent assumes 12-month build | Use corrected month-based exponent above |
| Exit disappears | Cutoff applied to operating rows | Cut off net row only; keep forward NOI |
| Payoff overstated | PV counts pre-refinance months | Subtract construction term from elapsed periods |
| XIRR error | Invalid dates/sign mix/nonconvergence | Validate dates and signs; check cutoff logic |
| Equity multiple negative | Negative cash-flow sum not sign-corrected | Divide by `-SUMIF(range,"<0")` |
| False confidence | Placeholder appraisal/comps/rates | Replace with sourced assumptions and scenario analysis |

## Mistakes to avoid

1. Treating the tutorial's round inputs as market evidence.
2. Treating lender cost recognition as a static guess rather than a term-sheet question.
3. Counting only the construction contract and forgetting soft costs, FF&E, closing costs, interest reserve or developer fee.
4. Assuming a two-close cash-out refinance is available without checking appraisal/LTV constraints.
5. Copying formulas across or down before testing one cell and locking references.
6. Hiding errors with yellow fills or accounting dashes instead of tracing formulas.
7. Using the static `year-2` growth exponent for non-12-month construction.
8. Using the uncorrected PV payoff clock.
9. Showing positive IRR/equity multiple without downside scenarios.
10. Confusing “complete build-along” with “complete institutional underwriting.”

## Definition of done

A usable output workbook has:

- an input register with source/date/confidence;
- deal and return summaries linked to the model;
- revenue/expense/NOI inputs and calculations;
- detailed and summary development budgets with a TRUE equality check;
- lender-recognized direct-cost analysis and equity delta;
- month 0-72 date-aware timeline;
- unlevered investment/operating/disposition/net rows;
- levered equity/refinance/operating/disposition/net rows;
- corrected growth and payoff logic;
- amortization cross-check;
- XIRR, equity multiple, profit, cash-on-cash, DSCR and yield-on-cost;
- scenario/sensitivity analysis before any real capital decision.
