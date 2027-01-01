"""ACFI7013 International Finance. Week 9 practice lab: operating exposure."""
import streamlit as st

st.set_page_config(page_title="ACFI7013 Week 9 lab", layout="centered")


def text(words):
    """Write plain text; the dollar sign is protected so it is not read as maths."""
    st.markdown(words.replace("$", "\\$"))


def number(label, value, step, key, low=0.0001, fmt="%.4f"):
    return st.number_input(label, min_value=low, value=float(value),
                           step=float(step), format=fmt, key=key)


st.title("Week 9 lab: operating exposure")
text("ACFI7013 International Finance, Oxford Brookes Business School")
text("Change any number and the working updates. All starting figures are "
     "made up for practice. Try each question by hand before you open the working.")
text("A United Kingdom (UK) maker of machines sells them in the United States (US). "
     "Its costs are in pounds and its prices in US dollars (US$). "
     "S is the number of US dollars for £1.")

tabs = st.tabs(["1. Future profit", "2. Value lost", "3. Raise the price?",
                "4. Real exchange rate", "5. Source abroad", "6. Scenarios"])


def firm(key):
    """Figures shared by several tabs; each tab has its own boxes."""
    units = number("Machines sold a year", 5000.0, 500.0, key + "_q", fmt="%.0f")
    price = number("Price of each, US$", 60000.0, 1000.0, key + "_p", fmt="%.0f")
    cost = number("Cost of each, £", 32000.0, 1000.0, key + "_c", fmt="%.0f")
    s0 = number("Rate now, S", 1.25, 0.01, key + "_s0")
    s1 = number("Rate after the pound rises, S", 1.32, 0.01, key + "_s1")
    return units, price, cost, s0, s1


with tabs[0]:
    st.header("Future profit")
    text("**The idea.** **Operating exposure** is how a change in exchange rates alters "
         "future cash flows, and so the value of the firm.")
    st.latex(r"\text{Profit} = \left(\frac{\text{Price}}{S} - \text{Cost}\right)"
             r"\times\text{Units}")
    text("**Question.** By what percentage do the pound and the profit change?")
    q, p, c, s0, s1 = firm("a")
    with st.expander("Open the working"):
        m0, m1 = p / s0 - c, p / s1 - c
        a, b = m0 * q, m1 * q
        text(f"Margin now = {p:,.0f} ÷ {s0:.4f} − {c:,.0f} = £{m0:,.0f}")
        text(f"Margin after = {p:,.0f} ÷ {s1:.4f} − {c:,.0f} = £{m1:,.0f}")
        text(f"Profit now = £{a:,.0f}. Profit after = £{b:,.0f}")
        text(f"The pound changes by {s1 / s0 - 1:.1%}")
        if a > 0:
            text(f"**Profit changes by {b / a - 1:.1%}**")
        text("**Think further.** Why does profit change by more than the exchange rate?")

with tabs[1]:
    st.header("The loss in value over several years")
    text("**The idea.** A firm's value is its future cash flows, each brought back to "
         "today's money at the **discount rate** (the return investors require).")
    st.latex(r"\text{Value lost} = \text{Yearly loss}\times"
             r"\frac{1-(1+r)^{-n}}{r}")
    text("r is the discount rate and n the number of years.")
    text("**Question.** What is the loss in value today?")
    loss = number("Yearly loss of profit, £ million", 12.7, 0.5, "b_l", low=0.0, fmt="%.1f")
    r = number("Discount rate, %", 9.0, 0.5, "b_r", low=0.1, fmt="%.1f")
    n = number("Number of years", 6.0, 1.0, "b_n", low=1.0, fmt="%.0f")
    with st.expander("Open the working"):
        factor = (1 - (1 + r / 100) ** -n) / (r / 100)
        text(f"Factor for {n:.0f} years at {r:.1f}% = {factor:.3f}")
        text(f"**Value lost = £{loss:,.1f} million × {factor:.3f} = "
             f"£{loss * factor:,.1f} million**")
        text("**Think further.** What if the change lasts only one year?")

with tabs[2]:
    st.header("Raise the dollar price?")
    text("**The idea.** The firm can raise its dollar price to keep the same pounds for "
         "each machine. **Elasticity** is the percentage fall in sales for each 1% rise "
         "in price.")
    text("**Question.** Which gives more profit: the old price or the higher price?")
    q, p, c, s0, s1 = firm("c")
    e = number("Elasticity of demand", 2.0, 0.5, "c_e", low=0.0, fmt="%.1f")
    with st.expander("Open the working"):
        new_price = p * s1 / s0
        rise = new_price / p - 1
        new_q = max(q * (1 - e * rise), 0)
        keep = (p / s1 - c) * q
        up = (p / s0 - c) * new_q
        text(f"New price = {p:,.0f} × {s1:.4f} ÷ {s0:.4f} = US${new_price:,.0f}, "
             f"a rise of {rise:.1%}")
        text(f"Sales = {q:,.0f} × (1 − {e:.1f} × {rise:.1%}) = {new_q:,.0f}")
        text(f"Keep the price: profit = £{keep:,.0f}")
        text(f"Raise the price: profit = £{up:,.0f}")
        best = "raising the price" if up > keep else "keeping the price"
        text(f"**Here {best} gives more profit.**")
        text("**Think further.** Try an elasticity of 5. What makes buyers stay?")

with tabs[3]:
    st.header("It is the real exchange rate that matters")
    text("**The idea.** The **real exchange rate** is the market rate adjusted for price "
         "levels in both countries.")
    st.latex(r"S_1^{offset} = S_0\times\frac{1+\pi_{US}}{1+\pi_{UK}}")
    text("π is inflation over one year.")
    text("**Question.** Which market rate leaves the firm about as well off as before?")
    s = number("Rate now, S", 1.25, 0.01, "d_s")
    us = number("US inflation, %", 6.0, 0.5, "d_us", low=-20.0, fmt="%.1f")
    uk = number("UK inflation, %", 2.0, 0.5, "d_uk", low=-20.0, fmt="%.1f")
    actual = number("Actual rate one year later, S", 1.32, 0.01, "d_a")
    with st.expander("Open the working"):
        offset = s * (1 + us / 100) / (1 + uk / 100)
        text(f"Offsetting rate = {s:.4f} × {1 + us/100:.4f} ÷ {1 + uk/100:.4f} = "
             f"{offset:.4f}")
        if actual > offset + 0.00005:
            text("**The pound has risen in real terms.** This hurts the UK exporter.")
        elif actual < offset - 0.00005:
            text("**The pound has fallen in real terms.** This helps the UK exporter.")
        else:
            text("**No real change.**")
        text("**Think further.** Can a higher market rate leave the firm no worse off?")

with tabs[4]:
    st.header("Where to source inputs")
    text("**The idea.** A **natural hedge** means you earn and spend in the same "
         "currency. Here some parts are bought in US dollars.")
    text("**Question.** How much smaller is the fall in profit with dollar parts?")
    q, p, c, s0, s1 = firm("e")
    share = number("Share of cost moved to dollar parts, %", 40.0, 5.0, "e_sh", low=0.0,
                   fmt="%.0f")
    with st.expander("Open the working"):
        if share > 100:
            text("The share cannot be more than 100%.")
        else:
            gbp = c * (1 - share / 100)
            usd = c * share / 100 * s0
            fall_uk = (p / s0 - c) * q - (p / s1 - c) * q
            before = (p / s0 - gbp - usd / s0) * q
            after = (p / s1 - gbp - usd / s1) * q
            text(f"Each machine: UK costs £{gbp:,.0f} and dollar parts US${usd:,.0f}")
            text(f"Profit now = £{before:,.0f}. Profit after = £{after:,.0f}")
            text(f"Fall with all costs in pounds = £{fall_uk:,.0f}")
            text(f"**Fall with dollar parts = £{before - after:,.0f}**")
            text("**Think further.** What new risks come with a supplier abroad?")

with tabs[5]:
    st.header("Test the plan against scenarios")
    text("**The idea.** **Scenario analysis** recalculates the cash flow under different "
         "assumptions. Each scenario here has the stronger pound.")
    text("**Question.** Which scenario gives the lowest profit?")
    q, p, c, s0, s1 = firm("f")
    volume = number("Rise in sales volume, %", 5.0, 1.0, "f_v", low=0.0, fmt="%.1f")
    costup = number("Rise in cost, %", 4.0, 1.0, "f_cu", low=0.0, fmt="%.1f")
    with st.expander("Open the working"):
        base = (p / s1 - c) * q
        more = (p / s1 - c) * q * (1 + volume / 100)
        dear = (p / s1 - c * (1 + costup / 100)) * q
        both = (p / s1 - c * (1 + costup / 100)) * q * (1 + volume / 100)
        results = [("1. No other change", base), ("2. Sales up", more),
                   ("3. Cost up", dear), ("4. Sales up and cost up", both)]
        for name, value in results:
            text(f"{name}: £{value:,.0f}")
        worst = min(results, key=lambda item: item[1])
        text(f"**Lowest: scenario {worst[0]}, £{worst[1]:,.0f}**")
        text(f"Before the pound rose, profit was £{(p / s0 - c) * q:,.0f}")
        text("**Think further.** Which scenario is most likely, and what evidence "
             "would you use?")
