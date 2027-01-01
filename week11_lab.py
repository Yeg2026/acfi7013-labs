"""ACFI7013 International Finance. Week 11 practice lab: international investing."""
import streamlit as st

st.set_page_config(page_title="ACFI7013 Week 11 lab", layout="centered")


def text(words):
    """Write plain text; the dollar sign is protected so it is not read as maths."""
    st.markdown(words.replace("$", "\\$"))


def number(label, value, step, key, low=0.0001, fmt="%.4f"):
    return st.number_input(label, min_value=low, value=float(value),
                           step=float(step), format=fmt, key=key)


st.title("Week 11 lab: international investing")
text("ACFI7013 International Finance, Oxford Brookes Business School")
text("Change any number and the working updates. All starting figures are "
     "made up for practice. Try each question by hand before you open the working.")

tabs = st.tabs(["1. Currency and return", "2. Two countries", "3. Cost of capital",
                "4. Project value", "5. Foreign debt", "6. Tax"])

with tabs[0]:
    st.header("The currency is part of the return")
    text("**The idea.** A United Kingdom (UK) investor who buys United States (US) "
         "shares earns the share return and the change in the currency. A **forward** "
         "fixes today the rate for changing the dollars back.")
    st.latex(r"R_{\pounds} = (1+R_{US})\times\frac{S_0}{S_1} - 1 \qquad "
             r"F = S_0\times\frac{1+i_{US}}{1+i_{UK}}")
    text("S is US dollars for £1. i is the one-year interest rate.")
    text("**Question.** What is the return in pounds, with and without the hedge?")
    money = number("Amount invested, £", 20000.0, 1000.0, "a_m", fmt="%.0f")
    ret = number("Return on the shares in dollars, %", 12.0, 1.0, "a_r", low=-99.0,
                 fmt="%.1f")
    guess = number("Return you expect and sell forward, %", 10.0, 1.0, "a_g", low=-99.0,
                   fmt="%.1f")
    s0 = number("Rate today, S0", 1.25, 0.01, "a_s0")
    s1 = number("Rate in one year, S1", 1.34, 0.01, "a_s1")
    ius = number("US interest rate, %", 4.0, 0.25, "a_ius", low=0.0, fmt="%.2f")
    iuk = number("UK interest rate, %", 4.5, 0.25, "a_iuk", low=0.0, fmt="%.2f")
    with st.expander("Open the working"):
        start = money * s0
        end = start * (1 + ret / 100)
        open_value = end / s1
        fwd = s0 * (1 + ius / 100) / (1 + iuk / 100)
        expected = start * (1 + guess / 100)
        hedged = expected / fwd + (end - expected) / s1
        text(f"Pounds become dollars: £{money:,.0f} × {s0:.4f} = US${start:,.0f}")
        text(f"After one year: US${start:,.0f} × {1 + ret/100:.4f} = US${end:,.0f}")
        text(f"**Not hedged:** {end:,.0f} ÷ {s1:.4f} = £{open_value:,.0f}, a return of "
             f"{open_value / money - 1:.1%}")
        text(f"Forward rate = {s0:.4f} × {1 + ius/100:.4f} ÷ {1 + iuk/100:.4f} = "
             f"{fwd:.4f}")
        text(f"You expected a return of {guess:.1f}%, so you sold US${expected:,.0f} forward. The "
             "difference is changed at the rate on the day.")
        text(f"**Hedged:** {expected:,.0f} ÷ {fwd:.4f} + ({end:,.0f} − {expected:,.0f}) "
             f"÷ {s1:.4f} = £{hedged:,.0f}, a return of {hedged / money - 1:.1%}")
        text("**Think further.** Set the share return to −20%. What goes wrong with "
             "the hedge?")

with tabs[1]:
    st.header("Risk and return in two countries")
    text("**The idea.** **Standard deviation (SD)** measures risk. **Correlation** "
         "shows how two returns move in relation to each other, from −1 to +1.")
    st.latex(r"\sigma_p = \sqrt{w^2\sigma_1^2 + (1-w)^2\sigma_2^2 + "
             r"2w(1-w)\rho\,\sigma_1\sigma_2}")
    text("w is the share of money in UK shares, σ is the SD and ρ the correlation. "
         "All figures are in pounds.")
    text("**Question.** What are the return and risk of the two held in one portfolio?")
    r1 = number("UK shares: return, %", 7.0, 0.5, "b_r1", low=-50.0, fmt="%.1f")
    d1 = number("UK shares: SD, %", 15.0, 0.5, "b_d1", fmt="%.1f")
    r2 = number("Overseas shares: return, %", 9.0, 0.5, "b_r2", low=-50.0, fmt="%.1f")
    d2 = number("Overseas shares: SD, %", 22.0, 0.5, "b_d2", fmt="%.1f")
    rho = st.number_input("Correlation", -1.0, 1.0, 0.3, 0.1, key="b_rho")
    w = number("Share in UK shares, %", 50.0, 5.0, "b_w", low=0.0, fmt="%.0f")
    with st.expander("Open the working"):
        if w > 100:
            text("The share cannot be more than 100%.")
        else:
            a = w / 100
            mean = a * r1 + (1 - a) * r2
            var = ((a * d1) ** 2 + ((1 - a) * d2) ** 2
                   + 2 * a * (1 - a) * rho * d1 * d2)
            sd = max(var, 0) ** 0.5
            text(f"Return = {a:.2f} × {r1:.1f} + {1 - a:.2f} × {r2:.1f} = {mean:.1f}%")
            text(f"**SD = {sd:.1f}%**")
            text(f"SD if the correlation were 1 = {a * d1 + (1 - a) * d2:.1f}%")
            text("**Think further.** Correlations often rise in falling markets. Try "
                 "0.9. What happens to the benefit?")

with tabs[2]:
    st.header("Cost of capital: which market is the market?")
    text("**The idea.** The **weighted average cost of capital (WACC)** is the average "
         "return a firm must earn for shareholders and lenders. The capital asset "
         "pricing model (CAPM) uses the UK market; the international CAPM (ICAPM) "
         "uses a world market.")
    st.latex(r"k_e = r_f + \beta\,(r_m - r_f) \qquad "
             r"WACC = \frac{E}{V}k_e + \frac{D}{V}k_d(1-t)")
    text("**Question.** What is the WACC under each model?")
    rf = number("Safe rate, %", 3.5, 0.25, "c_rf", low=0.0, fmt="%.2f")
    debt = number("Debt as a share of value, %", 30.0, 5.0, "c_d", low=0.0, fmt="%.0f")
    kd = number("Cost of debt before tax, %", 6.0, 0.25, "c_kd", low=0.0, fmt="%.2f")
    tax = number("Tax rate, %", 25.0, 1.0, "c_t", low=0.0, fmt="%.0f")
    b1 = number("Beta against the UK market", 1.30, 0.05, "c_b1", fmt="%.2f")
    m1 = number("UK market return, %", 9.0, 0.25, "c_m1", fmt="%.2f")
    b2 = number("Beta against the world market", 1.00, 0.05, "c_b2", fmt="%.2f")
    m2 = number("World market return, %", 8.5, 0.25, "c_m2", fmt="%.2f")
    with st.expander("Open the working"):
        if debt > 100 or tax > 100:
            text("A share or tax rate cannot be more than 100%.")
        else:
            wd = debt / 100
            after = kd * (1 - tax / 100)
            text(f"Cost of debt after tax = {kd:.2f} × {1 - tax/100:.2f} = {after:.2f}%")
            for name, beta, mkt in (("CAPM", b1, m1), ("ICAPM", b2, m2)):
                ke = rf + beta * (mkt - rf)
                wacc = (1 - wd) * ke + wd * after
                text(f"{name}: cost of equity = {rf:.2f} + {beta:.2f} × "
                     f"({mkt:.2f} − {rf:.2f}) = {ke:.2f}%")
                text(f"**{name}: WACC = {1 - wd:.2f} × {ke:.2f} + {wd:.2f} × "
                     f"{after:.2f} = {wacc:.2f}%**")
            text("**Think further.** When would ICAPM give the higher figure?")

with tabs[3]:
    st.header("The same project, two values")
    text("**The idea.** **Net present value (NPV)** is future cash flows in today's "
         "money, less the amount invested.")
    st.latex(r"NPV = CF\times\frac{1-(1+r)^{-n}}{r} - I")
    text("**Question.** How much does the discount rate change the value?")
    cf = number("Yearly cash flow, £ million", 60.0, 5.0, "d_cf", fmt="%.1f")
    inv = number("Investment, £ million", 250.0, 10.0, "d_i", low=0.0, fmt="%.1f")
    n = number("Number of years", 7.0, 1.0, "d_n", low=1.0, fmt="%.0f")
    ra = number("First discount rate, %", 9.5, 0.25, "d_r1", low=0.1, fmt="%.2f")
    rb = number("Second discount rate, %", 8.0, 0.25, "d_r2", low=0.1, fmt="%.2f")
    with st.expander("Open the working"):
        for rate in (ra, rb):
            factor = (1 - (1 + rate / 100) ** -n) / (rate / 100)
            text(f"At {rate:.2f}%: {cf:,.1f} × {factor:.3f} − {inv:,.1f} = "
                 f"**£{cf * factor - inv:,.1f} million**")
        text("**Think further.** Should a project abroad use the firm's own WACC?")

with tabs[4]:
    st.header("Is foreign currency debt cheaper?")
    text("**The idea.** The true cost in pounds depends on the interest rate and on "
         "the exchange rate when you repay.")
    st.latex(r"\text{True cost} = (1+i)\times\frac{S_0}{S_1} - 1")
    text("S is US dollars for £1.")
    text("**Question.** You borrow dollars for one year. What does it cost in pounds?")
    loan = number("Amount borrowed, US$", 500000.0, 50000.0, "e_l", fmt="%.0f")
    i = number("Dollar interest rate, %", 5.0, 0.25, "e_i", low=0.0, fmt="%.2f")
    b0 = number("Rate when you borrow", 1.25, 0.01, "e_s0")
    b_end = number("Rate when you repay", 1.18, 0.01, "e_s1")
    with st.expander("Open the working"):
        received = loan / b0
        repaid = loan * (1 + i / 100) / b_end
        text(f"You receive {loan:,.0f} ÷ {b0:.4f} = £{received:,.0f}")
        text(f"You repay {loan * (1 + i / 100):,.0f} ÷ {b_end:.4f} = £{repaid:,.0f}")
        text(f"**True cost = {repaid / received - 1:.1%}**")
        text("**Think further.** How would dollar earnings change the risk?")

with tabs[5]:
    st.header("What does the parent keep?")
    text("**The idea.** With **exemption**, the home country does not tax the foreign "
         "profit. With **credit**, it taxes it, less the foreign tax already paid.")
    text("**Question.** How much of the profit does the parent keep?")
    profit = number("Profit abroad, £", 400.0, 50.0, "f_p", fmt="%.0f")
    host = number("Host country tax rate, %", 15.0, 1.0, "f_h", low=0.0, fmt="%.0f")
    wht = number("Withholding tax on profit paid out, %", 10.0, 1.0, "f_w", low=0.0,
                 fmt="%.0f")
    home = number("Home country tax rate, %", 25.0, 1.0, "f_t", low=0.0, fmt="%.0f")
    with st.expander("Open the working"):
        if max(host, wht, home) > 100:
            text("A tax rate cannot be more than 100%.")
        else:
            net = profit * (1 - host / 100)
            paid_out = net * (1 - wht / 100)
            foreign = profit - paid_out
            extra = max(profit * home / 100 - foreign, 0)
            text(f"After host tax: {profit:,.2f} × {1 - host/100:.2f} = £{net:,.2f}")
            text(f"After withholding tax: {net:,.2f} × {1 - wht/100:.2f} = "
                 f"£{paid_out:,.2f}")
            text(f"**Exemption: the parent keeps £{paid_out:,.2f}**")
            text(f"Credit: home tax = {profit * home / 100:,.2f} − {foreign:,.2f} "
                 f"already paid, so £{extra:,.2f} more")
            text(f"**Credit: the parent keeps £{paid_out - extra:,.2f}**")
            text("**Think further.** Under which method does a low tax rate attract "
                 "investment?")
