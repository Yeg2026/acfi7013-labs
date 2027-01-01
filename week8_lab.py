"""ACFI7013 International Finance. Week 8 practice lab: managing exposure and hedging."""
import streamlit as st

st.set_page_config(page_title="ACFI7013 Week 8 lab", layout="centered")


def text(words):
    """Write plain text; the dollar sign is protected so it is not read as maths."""
    st.markdown(words.replace("$", "\\$"))


def number(label, value, step, key, low=0.0001, fmt="%.4f"):
    return st.number_input(label, min_value=low, value=float(value),
                           step=float(step), format=fmt, key=key)


st.title("Week 8 lab: managing exposure and hedging")
text("ACFI7013 International Finance, Oxford Brookes Business School")
text("Change any number and the working updates. All starting figures are "
     "made up for practice. Try each question by hand before you open the working.")
text("A United Kingdom (UK) firm is due United States (US) dollars in three months. "
     "Tabs 1 to 5 use this payment.")

tabs = st.tabs(["1. Exposure", "2. Forward and money market", "3. Futures",
                "4. Option", "5. Sharing the risk", "6. Netting", "7. Translation"])

with tabs[0]:
    st.header("Transaction exposure")
    text("**The idea.** The value in pounds of an agreed foreign payment changes "
         "with the exchange rate. This is **transaction exposure**.")
    st.latex(r"\text{Pounds} = \frac{\text{US\$ due}}{S}")
    text("S is the number of US dollars for £1.")
    text("**Question.** How many pounds arrive at each rate, and is it enough?")
    due = number("US dollars due", 8000000.0, 500000.0, "a_due", fmt="%.0f")
    need = number("Pounds the firm needs", 6200000.0, 100000.0, "a_need", fmt="%.0f")
    low = number("Rate if the pound is weaker", 1.18, 0.01, "a_lo")
    high = number("Rate if the pound is stronger", 1.32, 0.01, "a_hi")
    with st.expander("Open the working"):
        for rate in (low, high):
            got = due / rate
            gap = got - need
            word = "spare" if gap >= 0 else "short"
            text(f"At {rate:.4f}: {due:,.0f} ÷ {rate:.4f} = £{got:,.0f}, "
                 f"which is £{abs(gap):,.0f} {word}")
        text("**Think further.** Can a firm with a profitable sale still be unable "
             "to pay its bills?")

with tabs[1]:
    st.header("Forward hedge and money market hedge")
    text("**The idea.** A **forward** fixes the rate today. A **money market hedge** "
         "borrows dollars today, changes them into pounds and deposits the pounds. "
         "The customer's payment repays the loan.")
    text("**Question.** Which hedge gives more pounds in three months?")
    due2 = number("US dollars due", 8000000.0, 500000.0, "b_due", fmt="%.0f")
    spot = number("Spot rate paid for pounds (ask), US$ for £1", 1.2504, 0.001, "b_s")
    fwd = number("Three-month forward rate (ask)", 1.2530, 0.001, "b_f")
    borrow = number("Borrow US dollars, % a year", 4.8, 0.1, "b_rb", low=0.0, fmt="%.2f")
    deposit = number("Deposit pounds, % a year", 4.0, 0.1, "b_rd", low=0.0, fmt="%.2f")
    with st.expander("Open the working"):
        forward = due2 / fwd
        loan = due2 / (1 + borrow / 100 * 3 / 12)
        pounds = loan / spot
        market = pounds * (1 + deposit / 100 * 3 / 12)
        text(f"**Forward:** {due2:,.0f} ÷ {fwd:.4f} = £{forward:,.0f}")
        text(f"1. Borrow {due2:,.0f} ÷ (1 + {borrow/100:.4f} × 3/12) = US${loan:,.0f}")
        text(f"2. Change at spot: {loan:,.0f} ÷ {spot:.4f} = £{pounds:,.0f}")
        text(f"3. Deposit: {pounds:,.0f} × (1 + {deposit/100:.4f} × 3/12) = £{market:,.0f}")
        better = "money market hedge" if market > forward else "forward"
        text(f"**The {better} gives £{abs(market - forward):,.0f} more.**")
        text("**Think further.** Why are the two results so close? Think of covered "
             "interest parity (week 3).")

with tabs[2]:
    st.header("Futures hedge")
    text("**The idea.** A **future** is an exchange contract of standard size. The firm "
         "will need pounds, so it buys pound futures. One contract is £62,500.")
    st.latex(r"\text{Contracts} = \frac{\text{US\$ due}/F}{62{,}500}")
    text("F is the futures price. We assume the contract ends on the payment date.")
    text("**Question.** How many contracts, and how many pounds arrive?")
    due3 = number("US dollars due", 8000000.0, 500000.0, "c_due", fmt="%.0f")
    price = number("Futures price, US$ for £1", 1.2525, 0.001, "c_f")
    end = number("Rate on the payment date", 1.1800, 0.01, "c_s")
    with st.expander("Open the working"):
        exact = due3 / price / 62500
        n = int(exact + 0.5)
        gain = n * 62500 * (end - price)
        total = due3 + gain
        label = "Gain" if gain >= 0 else "Loss"
        text(f"Contracts = {due3:,.0f} ÷ {price:.4f} ÷ 62,500 = {exact:.1f}, so {n}")
        text(f"{label} on futures = {n} × 62,500 × ({end:.4f} − {price:.4f}) = "
             f"US${abs(gain):,.0f}")
        text(f"**Pounds received = {total:,.0f} ÷ {end:.4f} = £{total / end:,.0f}**")
        text("**Think further.** Losses are paid as they arise. Where does the cash "
             "come from before the customer pays?")

with tabs[3]:
    st.header("Option hedge")
    text("**The idea.** A **put option** on the dollar gives the right, but no duty, "
         "to sell dollars at a set rate, called the **strike**. You pay a premium today.")
    text("**Question.** How many pounds arrive, and when does the option beat the forward?")
    due4 = number("US dollars due", 8000000.0, 500000.0, "d_due", fmt="%.0f")
    strike = number("Strike, US$ for £1", 1.2530, 0.001, "d_k")
    fwd4 = number("Forward rate for comparison", 1.2530, 0.001, "d_f")
    fee = number("Premium paid today, £", 120000.0, 5000.0, "d_fee", low=0.0, fmt="%.0f")
    rate4 = number("Interest on pounds, % a year", 4.0, 0.1, "d_r", low=0.0, fmt="%.2f")
    later = number("Rate on the payment date", 1.1800, 0.01, "d_s")
    with st.expander("Open the working"):
        cost = fee * (1 + rate4 / 100 * 3 / 12)
        used = later > strike
        gross = due4 / (strike if used else later)
        text(f"Cost of the premium in three months = £{cost:,.0f}")
        action = "Use the option" if used else "Do not use the option"
        text(f"{action}: pounds before premium = £{gross:,.0f}")
        text(f"**Pounds after premium = £{gross - cost:,.0f}**")
        text(f"Lowest possible result = {due4:,.0f} ÷ {strike:.4f} − {cost:,.0f} = "
             f"£{due4 / strike - cost:,.0f}")
        even = due4 / (due4 / fwd4 + cost)
        if even < strike:
            text(f"The option beats the forward if the rate ends below US${even:.4f}.")
        text("**Think further.** Why might a firm pay a premium when a forward has none?")

with tabs[4]:
    st.header("Sharing the risk")
    text("**The idea.** **Risk shifting** means you invoice in your own currency. "
         "**Risk sharing** means each side takes part of the risk.")
    text("**Question.** Part of the price is fixed in pounds. What arrives?")
    due5 = number("Full price if all in US dollars", 8000000.0, 500000.0, "e_due",
                  fmt="%.0f")
    fixed = number("Rate used to fix the pound part", 1.2530, 0.001, "e_f")
    share = number("Share invoiced in pounds, %", 50.0, 5.0, "e_sh", low=0.0, fmt="%.0f")
    later5 = number("Rate on the payment date", 1.3200, 0.01, "e_s")
    with st.expander("Open the working"):
        if share > 100:
            text("The share cannot be more than 100%.")
        else:
            part_gbp = due5 * share / 100 / fixed
            part_usd = due5 * (1 - share / 100) / later5
            text(f"Pound part = {due5:,.0f} × {share:.0f}% ÷ {fixed:.4f} = £{part_gbp:,.0f}")
            text(f"Dollar part = {due5:,.0f} × {100 - share:.0f}% ÷ {later5:.4f} = "
                 f"£{part_usd:,.0f}")
            text(f"**Total = £{part_gbp + part_usd:,.0f}**")
            text("**Think further.** Why might the customer refuse a price in pounds?")

with tabs[5]:
    st.header("Netting inside a group")
    text("**The idea.** With **netting**, two units of one group pay only the "
         "difference between what they owe each other.")
    text("**Question.** How much money moves, and what does the group save?")
    x = number("Unit A owes Unit B, € million", 6.0, 0.5, "f_x", low=0.0, fmt="%.2f")
    y = number("Unit B owes Unit A, € million", 4.5, 0.5, "f_y", low=0.0, fmt="%.2f")
    c = number("Cost of moving currency, %", 0.05, 0.01, "f_c", low=0.0, fmt="%.2f")
    with st.expander("Open the working"):
        net = abs(x - y)
        payer = "Unit A" if x > y else "Unit B"
        less = x + y - net
        text(f"Without netting: {x:,.2f} + {y:,.2f} = €{x + y:,.2f} million moves")
        if net:
            text(f"**With netting: {payer} pays €{net:,.2f} million**")
        else:
            text("**With netting: no money moves**")
        text(f"Saving = €{less:,.2f} million × {c:.2f}% = €{less * 1000000 * c / 100:,.0f}")

with tabs[6]:
    st.header("Translation exposure")
    text("**The idea.** A unit abroad keeps its accounts in local currency. When "
         "these are turned into euros for the group, a weaker local currency gives "
         "a smaller value. A **balance sheet hedge** borrows locally so less is exposed.")
    text("**Question.** A German group has a unit in Viet Nam. What is the loss?")
    assets = number("Net assets, million dong", 560000.0, 10000.0, "g_a", fmt="%.0f")
    before = number("Dong for €1 now", 28000.0, 500.0, "g_s0", fmt="%.0f")
    after = number("Dong for €1 after the fall", 31000.0, 500.0, "g_s1", fmt="%.0f")
    covered = number("Share covered by a dong loan, %", 50.0, 5.0, "g_c", low=0.0,
                     fmt="%.0f")
    with st.expander("Open the working"):
        if covered > 100:
            text("The share cannot be more than 100%.")
        else:
            v0, v1 = assets / before, assets / after
            loss = v0 - v1
            text(f"Value now = {assets:,.0f} million ÷ {before:,.0f} = €{v0:,.2f} million")
            text(f"Value after = {assets:,.0f} million ÷ {after:,.0f} = €{v1:,.2f} million")
            word = "Loss" if loss >= 0 else "Gain"
            text(f"{word} with no hedge = €{abs(loss):,.2f} million")
            text(f"**{word} with {covered:.0f}% covered = "
                 f"€{abs(loss) * (1 - covered / 100):,.2f} million**")
            text("**Think further.** What does the dong loan cost, and who pays it?")
