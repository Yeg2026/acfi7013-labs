"""ACFI7013 International Finance. Week 5 practice lab: exchange rate policy and intervention."""
import streamlit as st

st.set_page_config(page_title="ACFI7013 Week 5 lab", layout="centered")


def text(words):
    """Write plain text; the dollar sign is protected so it is not read as maths."""
    st.markdown(words.replace("$", "\\$"))


def number(label, value, step, key, low=0.0001, fmt="%.4f"):
    return st.number_input(label, min_value=low, value=float(value),
                           step=float(step), format=fmt, key=key)


st.title("Week 5 lab: exchange rate policy and intervention")
text("ACFI7013 International Finance, Oxford Brookes Business School")
text("Change any number and the working updates. All starting figures are "
     "made up for practice. Try each question by hand before you open the working.")

tabs = st.tabs(["1. Did it work?", "2. Sell reserves", "3. Raise or let go",
                "4. Cost of reserves", "5. Two rates"])

# 1. Effect of intervention -------------------------------------------------
with tabs[0]:
    st.header("Did the intervention work?")
    text("**The idea.** A central bank buys its own currency to strengthen it. A "
         "higher number of units per United States (US) dollar means a weaker currency.")
    st.latex(r"\text{Gain in value} = \frac{S_{before}}{S_{after}} - 1")
    text("**Question.** How much did the currency gain on the first day, and how much "
         "of the gain was left later?")
    b = number("Rate the day before (per US dollar)", 150.0, 0.5, "a_b", fmt="%.2f")
    f = number("Rate on the first day of buying", 146.0, 0.5, "a_f", fmt="%.2f")
    later = number("Rate some months later", 153.0, 0.5, "a_l", fmt="%.2f")
    with st.expander("Open the working"):
        text(f"First-day gain = {b:,.2f} ÷ {f:,.2f} − 1 = {b / f - 1:.1%}")
        text(f"Gain left later = {b:,.2f} ÷ {later:,.2f} − 1 = {b / later - 1:.1%}")
        if b / later - 1 < 0:
            text("**The currency ended weaker than before the intervention.**")
        else:
            text("**The currency ended no weaker than before the intervention.**")
        text("**Think further.** What would have happened without the intervention?")

# Shared figures for the attack ---------------------------------------------
with tabs[1]:
    st.header("Defending the rate: sell reserves")
    text("**The idea.** The central bank sells US dollars and takes in pesos. "
         "If it does nothing else, the **monetary base** shrinks. If it **sterilises**, "
         "it buys government bonds and puts the pesos back.")
    st.latex(r"\text{Dollars sold} = \frac{\text{Pesos offered}}{S_0}")
    text("**Question.** What happens to reserves and the monetary base?")
    s0 = number("Rate held, pesos per US dollar", 50.0, 1.0, "b_s0", fmt="%.2f")
    res = number("Reserves, US$ billion", 30.0, 1.0, "b_r", fmt="%.1f")
    base = number("Monetary base, billion pesos", 2000.0, 50.0, "b_base", fmt="%.0f")
    offered = number("Pesos investors want to sell, billion", 500.0, 50.0, "b_off",
                     low=0.0, fmt="%.0f")
    with st.expander("Open the working"):
        sold = offered / s0
        text(f"Dollars sold = {offered:,.0f} ÷ {s0:,.2f} = US${sold:,.1f} billion")
        if sold > res:
            text("**The reserves are not large enough.** The central bank cannot "
                 "hold this rate by selling reserves alone.")
        elif offered > base:
            text("**The pesos offered exceed the monetary base.** Enter a smaller figure.")
        else:
            text(f"Reserves after = {res:,.1f} − {sold:,.1f} = US${res - sold:,.1f} billion")
            text(f"**Not sterilised:** monetary base = {base:,.0f} − {offered:,.0f} = "
                 f"{base - offered:,.0f} billion pesos, a fall of {offered / base:.0%}")
            text(f"**Sterilised:** the bank buys {offered:,.0f} billion pesos of bonds, "
                 f"so the monetary base stays at {base:,.0f} billion pesos")
        text("**Think further.** After sterilising, why might investors sell even more?")

# 3. Raise the rate or let go -----------------------------------------------
with tabs[2]:
    st.header("Raise the interest rate, or let the currency go")
    text("**The idea.** Under uncovered interest parity, investors stay only if the "
         "interest rate makes up for the fall they expect.")
    st.latex(r"1+i = \frac{E(S_1)}{S_0}\times(1+i^{*})")
    text("S0 is the rate today and E(S1) the rate expected in a year, both in pesos "
         "per US dollar. i is the peso interest rate and i* the US rate.")
    text("**Question.** What interest rate holds the currency? Where does the rate go "
         "if the interest rate stays unchanged?")
    now = number("Rate today, S0", 50.0, 1.0, "c_s0", fmt="%.2f")
    exp = number("Expected rate in a year, E(S1)", 53.0, 1.0, "c_e", fmt="%.2f")
    iff = number("US interest rate, %", 3.0, 0.25, "c_if", low=0.0, fmt="%.2f")
    old = number("Peso interest rate if left unchanged, %", 3.0, 0.25, "c_i", low=0.0,
                 fmt="%.2f")
    with st.expander("Open the working"):
        need = exp / now * (1 + iff / 100) - 1
        text(f"**Raise the rate:** i = ({exp:,.2f} ÷ {now:,.2f}) × {1 + iff/100:.4f} − 1 "
             f"= {need:.2%}")
        free = exp * (1 + iff / 100) / (1 + old / 100)
        text(f"**Let it go:** rate today = {exp:,.2f} × {1 + iff/100:.4f} ÷ "
             f"{1 + old/100:.4f} = {free:,.2f} pesos per US dollar")
        text(f"Change in the peso's value = {now:,.2f} ÷ {free:,.2f} − 1 = "
             f"{now / free - 1:.1%}")
        text("**Think further.** Who pays for each choice: borrowers, importers or "
             "the government?")

# 4. Cost of holding reserves ------------------------------------------------
with tabs[3]:
    st.header("Holding a currency down also costs money")
    text("**The idea.** The central bank buys foreign currency and sterilises by "
         "selling its own bills (short-term debt). It often pays more than it earns.")
    st.latex(r"\text{Cost} = \text{Amount}\times(i - i^{*})")
    text("**Question.** What is the cost for one year, ignoring exchange rate changes?")
    amt = number("Amount, billion pesos", 500.0, 10.0, "d_a", fmt="%.0f")
    ib = number("Interest paid on own bills, %", 9.0, 0.25, "d_i", low=0.0, fmt="%.2f")
    ie = number("Interest earned on reserves, %", 3.0, 0.25, "d_if", low=0.0, fmt="%.2f")
    with st.expander("Open the working"):
        paid, earned = amt * ib / 100, amt * ie / 100
        text(f"Pays = {amt:,.0f} × {ib:.2f}% = {paid:,.1f} billion pesos")
        text(f"Earns = {amt:,.0f} × {ie:.2f}% = {earned:,.1f} billion pesos")
        label = "cost" if paid >= earned else "gain"
        text(f"**Net {label} = {abs(paid - earned):,.1f} billion pesos**")
        text("**Think further.** How could a stronger peso add to this cost?")

# 5. Multiple exchange rates --------------------------------------------------
with tabs[4]:
    st.header("One currency, several prices")
    text("**The idea.** With multiple exchange rates, the state sets a cheaper rate "
         "for some uses. Everyone else pays the open market price.")
    st.latex(r"\text{Premium} = \frac{S_{market}}{S_{official}} - 1")
    text("**Question.** How much more does the open market charge for a US dollar?")
    off = number("Official rate per US dollar", 400.0, 10.0, "e_o", fmt="%.0f")
    mkt = number("Open market rate per US dollar", 700.0, 10.0, "e_m", fmt="%.0f")
    amount = number("US dollars a firm needs", 1000000.0, 100000.0, "e_a", fmt="%.0f")
    with st.expander("Open the working"):
        text(f"Premium = {mkt:,.0f} ÷ {off:,.0f} − 1 = {mkt / off - 1:.0%}")
        text(f"**Saving from access to the official rate = ({mkt:,.0f} − {off:,.0f}) × "
             f"{amount:,.0f} = {(mkt - off) * amount:,.0f} in local currency**")
        text("**Think further.** Who gains from this access, and who pays?")
