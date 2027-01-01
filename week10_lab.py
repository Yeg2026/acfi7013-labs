"""ACFI7013 International Finance. Week 10 practice lab: foreign direct investment."""
import streamlit as st

st.set_page_config(page_title="ACFI7013 Week 10 lab", layout="centered")


def text(words):
    """Write plain text; the dollar sign is protected so it is not read as maths."""
    st.markdown(words.replace("$", "\\$"))


def number(label, value, step, key, low=0.0001, fmt="%.4f"):
    return st.number_input(label, min_value=low, value=float(value),
                           step=float(step), format=fmt, key=key)


st.title("Week 10 lab: foreign direct investment")
text("ACFI7013 International Finance, Oxford Brookes Business School")
text("Change any number and the working updates. All starting figures are "
     "made up for practice. Try each question by hand before you open the working.")
text("A United Kingdom (UK) maker of machines sells them in the United States (US) "
     "and now pays a tariff (import tax). It can **export**, **license** (a US firm "
     "builds and pays a fee) or **build** a US factory.")

tabs = st.tabs(["1. Profit a year", "2. Net present value", "3. Break-even tariff",
                "4. Ten per cent rule", "5. Country risk"])


def firm(key):
    """Figures shared by the first three tabs; each tab has its own boxes."""
    d = {}
    d["q"] = number("Machines sold a year", 8000.0, 500.0, key + "_q", fmt="%.0f")
    d["p"] = number("Price of each, US$", 50000.0, 1000.0, key + "_p", fmt="%.0f")
    d["cuk"] = number("Cost of each if built in the UK, £", 28000.0, 500.0,
                      key + "_cuk", fmt="%.0f")
    d["t"] = number("Tariff on each, US$", 8000.0, 500.0, key + "_t", low=0.0, fmt="%.0f")
    d["cus"] = number("Cost of each if built in the US, US$", 38000.0, 500.0,
                      key + "_cus", fmt="%.0f")
    d["roy"] = number("Royalty on each under licence, US$", 3000.0, 100.0, key + "_roy",
                      low=0.0, fmt="%.0f")
    d["s"] = number("Rate for yearly cash flows, US$ for £1", 1.30, 0.01, key + "_s")
    return d


def yearly(d):
    export = ((d["p"] - d["t"]) / d["s"] - d["cuk"]) * d["q"]
    licence = d["roy"] / d["s"] * d["q"]
    build = (d["p"] - d["cus"]) / d["s"] * d["q"]
    return export, licence, build


def investment(key):
    i_usd = number("Cost of the US factory today, US$ million", 300.0, 10.0, key + "_i",
                   low=0.0, fmt="%.0f")
    s_now = number("Rate when the factory is paid, US$ for £1", 1.30, 0.01, key + "_s0")
    r = number("Discount rate, %", 9.0, 0.5, key + "_r", low=0.1, fmt="%.1f")
    n = number("Number of years", 10.0, 1.0, key + "_n", low=1.0, fmt="%.0f")
    factor = (1 - (1 + r / 100) ** -n) / (r / 100)
    return i_usd / s_now, factor


with tabs[0]:
    st.header("What does each choice earn in a year?")
    text("**Question.** Which choice earns the most profit each year? Ignore tax.")
    d = firm("a")
    with st.expander("Open the working"):
        export, licence, build = yearly(d)
        text(f"Export: (({d['p']:,.0f} − {d['t']:,.0f}) ÷ {d['s']:.4f} − "
             f"{d['cuk']:,.0f}) × {d['q']:,.0f} = £{export / 1e6:,.1f} million")
        text(f"License: ({d['roy']:,.0f} ÷ {d['s']:.4f}) × {d['q']:,.0f} = "
             f"£{licence / 1e6:,.1f} million")
        text(f"Build: (({d['p']:,.0f} − {d['cus']:,.0f}) ÷ {d['s']:.4f}) × "
             f"{d['q']:,.0f} = £{build / 1e6:,.1f} million")
        text("**Think further.** Building has a cost that this step leaves out.")

with tabs[1]:
    st.header("Net present value")
    text("**The idea.** **Net present value (NPV)** is future cash flows in today's "
         "money, less the amount invested. The **discount rate** is the return "
         "investors require.")
    st.latex(r"NPV = CF\times\frac{1-(1+r)^{-n}}{r} - I")
    text("CF is the yearly cash flow, r the discount rate, n the years and I the "
         "investment.")
    text("**Question.** Which choice has the highest NPV?")
    d = firm("b")
    invest, factor = investment("b")
    with st.expander("Open the working"):
        export, licence, build = yearly(d)
        values = {"Export": export * factor, "License": licence * factor,
                  "Build": build * factor - invest * 1e6}
        text(f"Factor = {factor:.3f}. Investment = £{invest:,.1f} million")
        text(f"Export: £{export / 1e6:,.1f} million × {factor:.3f} = "
             f"£{values['Export'] / 1e6:,.1f} million")
        text(f"License: £{licence / 1e6:,.1f} million × {factor:.3f} = "
             f"£{values['License'] / 1e6:,.1f} million")
        text(f"Build: £{build / 1e6:,.1f} million × {factor:.3f} − £{invest:,.1f} "
             f"million = £{values['Build'] / 1e6:,.1f} million")
        best = max(values, key=values.get)
        if values[best] > 0:
            text(f"**Highest NPV: {best}.**")
        else:
            text("**No choice has a positive NPV.**")
        text("**Think further.** A tariff can be removed, but a factory cannot easily "
             "be moved. What would you do?")

with tabs[2]:
    st.header("How high must the tariff be?")
    text("**The idea.** At the **break-even tariff**, exporting and building have the "
         "same NPV. Above it, building is better.")
    st.latex(r"T^{*} = C_{US} - S\times C_{UK} + \frac{I\times S}{Q\times A}")
    text("C is the cost of each machine, S the rate for yearly cash flows, I the "
         "investment in pounds, Q the machines a year and A the discount factor.")
    text("**Question.** What tariff on each machine makes the two choices equal?")
    d = firm("c")
    invest, factor = investment("c")
    with st.expander("Open the working"):
        even = (d["cus"] - d["s"] * d["cuk"]) + invest * 1e6 * d["s"] / (d["q"] * factor)
        text(f"T* = {d['cus']:,.0f} − {d['s']:.4f} × {d['cuk']:,.0f} + "
             f"(£{invest:,.1f} million × {d['s']:.4f}) ÷ ({d['q']:,.0f} × {factor:.3f})")
        if even > 0:
            text(f"**Break-even tariff = US${even:,.0f}**")
            side = "building" if d["t"] > even else "exporting"
            text(f"The tariff you entered is US${d['t']:,.0f}, so {side} is better "
                 "of these two.")
        else:
            text("**Building is better even with no tariff.**")
        text("**Think further.** Change the rate for yearly cash flows. Why does the "
             "break-even tariff move?")

with tabs[3]:
    st.header("Is it foreign direct investment?")
    text("**The idea.** **Foreign direct investment (FDI)** gives a lasting interest in "
         "a business abroad. The usual line is at least 10% of the voting power. Below "
         "that, it is **portfolio investment**.")
    text("**Question.** A firm buys shares in a foreign company. Which kind is it?")
    bought = number("Voting shares bought, million", 12.0, 1.0, "d_b", low=0.0, fmt="%.1f")
    total = number("All voting shares, million", 150.0, 5.0, "d_t", fmt="%.1f")
    with st.expander("Open the working"):
        if bought > total:
            text("The shares bought cannot be more than all the shares.")
        else:
            share = bought / total * 100
            text(f"Share = {bought:,.1f} ÷ {total:,.1f} = {share:.1f}%")
            kind = "foreign direct investment" if share >= 10 else "portfolio investment"
            text(f"**This is {kind}.**")
        text("**Think further.** Why should 10% be the line?")

with tabs[4]:
    st.header("Would you invest there?")
    text("**The idea.** Score a country from 1 (low risk) to 5 (high risk) on ten areas "
         "of operational risk used by the Economist Intelligence Unit.")
    text("**Question.** Choose a country. Which areas worry you most?")
    text("The starting scores are made up. Enter your own, with evidence.")
    areas = ["Security", "Political stability", "Government effectiveness",
             "Law and regulation", "The economy", "Trade and payments", "Finance",
             "Tax", "Labour market", "Infrastructure"]
    starts = [2, 3, 3, 3, 4, 3, 2, 2, 3, 4]
    scores = {}
    for index, (area, start) in enumerate(zip(areas, starts)):
        scores[area] = st.slider(area, 1, 5, start, key=f"e_{index}")
    with st.expander("Open the working"):
        mean = sum(scores.values()) / len(scores)
        top = max(scores.values())
        worst = ", ".join(a for a, v in scores.items() if v == top)
        text(f"**Simple average = {mean:.1f} out of 5**")
        text(f"Highest score, {top}: {worst}")
        text("**Think further.** Is a simple average fair? Which area would stop the "
             "investment on its own?")
