"""ACFI7013 International Finance. Week 6 practice lab: the foreign exchange market."""
import streamlit as st

st.set_page_config(page_title="ACFI7013 Week 6 lab", layout="centered")


def text(words):
    """Write plain text; the dollar sign is protected so it is not read as maths."""
    st.markdown(words.replace("$", "\\$"))


def number(label, value, step, key, low=0.0001, fmt="%.4f"):
    return st.number_input(label, min_value=low, value=float(value),
                           step=float(step), format=fmt, key=key)


st.title("Week 6 lab: the foreign exchange market")
text("ACFI7013 International Finance, Oxford Brookes Business School")
text("Change any number and the working updates. All starting figures are "
     "made up for practice. Try each question by hand before you open the working.")

tabs = st.tabs(["1. Cross rates", "2. Triangular arbitrage", "3. Spreads and points",
                "4. Forward premium", "5. Forward or option", "6. Interest rate swap"])

# 1. Cross rates ------------------------------------------------------------
with tabs[0]:
    st.header("Cross rates")
    text("**The idea.** A **cross rate** is the rate between two currencies worked "
         "out from each one's rate against a third.")
    text("**Question.** What is one euro (€) in pounds (£), and one United States "
         "dollar (US$) in euros and in Australian dollars (A$)?")
    usd = number("US dollars for £1", 1.25, 0.01, "a_usd")
    eur = number("Euros for £1", 1.16, 0.01, "a_eur")
    aud = number("Australian dollars for £1", 1.92, 0.01, "a_aud")
    with st.expander("Open the working"):
        text(f"€1 in pounds = 1 ÷ {eur:.4f} = £{1 / eur:.4f}")
        text(f"US$1 in euros = {eur:.4f} ÷ {usd:.4f} = €{eur / usd:.4f}")
        text(f"US$1 in Australian dollars = {aud:.4f} ÷ {usd:.4f} = A${aud / usd:.4f}")

# 2. Triangular arbitrage ---------------------------------------------------
with tabs[1]:
    st.header("Triangular arbitrage")
    text("**The idea.** If a quoted rate differs from the cross rate, trading through "
         "three currencies can give a profit with almost no risk.")
    text("**Question.** You start with pounds. Which way round do you trade, and "
         "what is the profit?")
    start = number("Pounds you start with", 1000000.0, 100000.0, "b_start", fmt="%.0f")
    usd2 = number("US dollars for £1", 1.25, 0.01, "b_usd")
    eur2 = number("Euros for £1", 1.16, 0.01, "b_eur")
    quote = number("Dealer's quote: US dollars for €1", 1.08, 0.001, "b_q")
    with st.expander("Open the working"):
        implied = usd2 / eur2
        text(f"Cross rate: US dollars for €1 = {usd2:.4f} ÷ {eur2:.4f} = {implied:.4f}")
        if quote >= implied:
            euros = start * eur2
            dollars = euros * quote
            end = dollars / usd2
            text(f"Buy euros: £{start:,.0f} × {eur2:.4f} = €{euros:,.0f}")
            text(f"Sell euros for dollars: {euros:,.0f} × {quote:.4f} = US${dollars:,.0f}")
            text(f"Sell dollars for pounds: {dollars:,.0f} ÷ {usd2:.4f} = £{end:,.0f}")
        else:
            dollars = start * usd2
            euros = dollars / quote
            end = euros / eur2
            text(f"Buy dollars: £{start:,.0f} × {usd2:.4f} = US${dollars:,.0f}")
            text(f"Buy euros with dollars: {dollars:,.0f} ÷ {quote:.4f} = €{euros:,.0f}")
            text(f"Sell euros for pounds: {euros:,.0f} ÷ {eur2:.4f} = £{end:,.0f}")
        text(f"**Profit = £{end - start:,.0f}**")
        text("**Think further.** What could stop you earning this profit?")

# 3. Spreads and forward points ----------------------------------------------
with tabs[2]:
    st.header("Spreads and forward points")
    text("**The idea.** The **bid** is the price the bank pays for one euro. The "
         "**ask** is the price it charges. One point, or pip, here is 0.0001.")
    text("**Question.** What is the spread today, and what is the forward quote? "
         "Quotes are US dollars for €1.")
    bid = number("Spot bid", 1.1000, 0.0005, "c_bid")
    ask = number("Spot ask", 1.1005, 0.0005, "c_ask")
    pb = number("Forward points, bid", 22.0, 1.0, "c_pb", low=0.0, fmt="%.0f")
    pa = number("Forward points, ask", 25.0, 1.0, "c_pa", low=0.0, fmt="%.0f")
    with st.expander("Open the working"):
        if ask < bid:
            text("The ask price should not be below the bid price.")
        else:
            sign = 1 if pb <= pa else -1
            word = "added" if sign == 1 else "subtracted"
            fb, fa = bid + sign * pb / 10000, ask + sign * pa / 10000
            text(f"Spot spread = {ask:.4f} − {bid:.4f} = {(ask - bid) * 10000:.0f} pips")
            text(f"The points are {word}, because of their order.")
            text(f"**Forward bid = {fb:.4f}, forward ask = {fa:.4f}**")
            text(f"Forward spread = {(fa - fb) * 10000:.0f} pips")
            text("**Think further.** Why is the forward spread wider than the spot spread?")

# 4. Forward premium or discount ---------------------------------------------
with tabs[3]:
    st.header("Forward premium and discount")
    text("**The idea.** A **premium** means the currency costs more forward than "
         "spot. A **discount** means it costs less.")
    st.latex(r"\text{Premium} = \frac{F-S}{S}\times\frac{360}{n}")
    text("F is the forward rate, S the spot rate (both US dollars for £1) and n the "
         "number of days.")
    text("**Question.** Is the pound at a premium or a discount, and by how much a year?")
    sp = number("Spot rate, S", 1.2500, 0.001, "d_s")
    fw = number("Forward rate, F", 1.2560, 0.001, "d_f")
    days = number("Number of days, n", 90.0, 30.0, "d_n", low=1.0, fmt="%.0f")
    with st.expander("Open the working"):
        prem = (fw - sp) / sp * 360 / days
        text(f"({fw:.4f} − {sp:.4f}) ÷ {sp:.4f} × 360 ÷ {days:.0f} = {prem:.2%}")
        if prem > 0.000005:
            text(f"**The pound is at a premium of {prem:.2%} a year.**")
        elif prem < -0.000005:
            text(f"**The pound is at a discount of {-prem:.2%} a year.**")
        else:
            text("**No premium and no discount.**")

# 5. Forward, option or nothing ----------------------------------------------
with tabs[4]:
    st.header("Forward, option or nothing?")
    text("**The idea.** A forward fixes the rate. An option gives the right, but no "
         "duty, to use a set rate, and you pay a premium for it.")
    text("**Question.** A United Kingdom (UK) firm will receive US dollars. How many "
         "pounds does each choice give?")
    due = number("US dollars due", 5000000.0, 500000.0, "e_due", fmt="%.0f")
    fwd = number("Forward rate, US dollars for £1", 1.2550, 0.005, "e_f")
    strike = number("Option rate, US dollars for £1", 1.2550, 0.005, "e_k")
    fee = number("Option premium, £", 80000.0, 5000.0, "e_fee", low=0.0, fmt="%.0f")
    later = number("Rate on the day, US dollars for £1", 1.3200, 0.01, "e_s")
    with st.expander("Open the working"):
        nothing = due / later
        forward = due / fwd
        used = strike < later
        option = max(due / strike, due / later) - fee
        text(f"Do nothing: {due:,.0f} ÷ {later:.4f} = £{nothing:,.0f}")
        text(f"Forward: {due:,.0f} ÷ {fwd:.4f} = £{forward:,.0f}")
        action = "use the option" if used else "let the option lapse"
        text(f"Option: {action}, then take off the premium = £{option:,.0f}")
        best = max((nothing, "doing nothing"), (forward, "the forward"),
                   (option, "the option"))
        text(f"**At this rate, {best[1]} gives the most pounds.**")
        text("**Think further.** Could you have known that three months earlier? "
             "Try 1.18 as the rate on the day.")

# 6. Interest rate swap ------------------------------------------------------
with tabs[5]:
    st.header("Interest rate swap")
    text("**The idea.** Two parties exchange interest payments in one currency. The "
         "**principal** (the amount the interest is worked out on) is not exchanged.")
    st.latex(r"\text{Net payment} = \text{Principal}\times(\text{fixed} - \text{floating})")
    text("**Question.** You pay fixed and receive floating. What is the net payment "
         "for one year?")
    nom = number("Principal, £", 20000000.0, 1000000.0, "f_p", fmt="%.0f")
    fixed = number("Fixed rate you pay, %", 5.0, 0.1, "f_fx", low=0.0, fmt="%.2f")
    floating = number("Floating rate you receive, %", 4.2, 0.1, "f_fl", low=0.0, fmt="%.2f")
    with st.expander("Open the working"):
        net = nom * (fixed - floating) / 100
        who = "You pay" if net >= 0 else "You receive"
        text(f"£{nom:,.0f} × ({fixed:.2f}% − {floating:.2f}%) = £{net:,.0f}")
        text(f"**{who} £{abs(net):,.0f}**")
        text("**Think further.** Why might a firm agree to pay fixed, even so?")
