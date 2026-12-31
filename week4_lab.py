"""ACFI7013 International Finance. Week 4 practice lab: determinants and currency crises."""
import streamlit as st

st.set_page_config(page_title="ACFI7013 Week 4 lab", layout="centered")


def text(words):
    """Write plain text; the dollar sign is protected so it is not read as maths."""
    st.markdown(words.replace("$", "\\$"))


def number(label, value, step, key, low=0.0001, fmt="%.4f"):
    return st.number_input(label, min_value=low, value=float(value),
                           step=float(step), format=fmt, key=key)


st.title("Week 4 lab: determinants and currency crises")
text("ACFI7013 International Finance, Oxford Brookes Business School")
text("Change any number and the working updates. All starting figures are "
     "made up for practice. Try each question by hand before you open the working.")

tabs = st.tabs(["1. Size of a fall", "2. Monetary approach", "3. Expectations",
                "4. Reserves run out", "5. Cost of belief", "6. Balance sheet",
                "7. Warning signal"])

# 1. Size of a fall ---------------------------------------------------------
with tabs[0]:
    st.header("How large is a currency fall?")
    text("**The idea.** When a rate is quoted as local currency for one United States "
         "(US) dollar, a higher number means a weaker local currency.")
    st.latex(r"\text{Change in value} = \frac{S_0}{S_1} - 1")
    text("S0 is the rate before and S1 the rate after.")
    text("**Question.** By how much did the local currency lose value?")
    s0 = number("Local currency per US dollar, before", 100.0, 1.0, "a_s0", fmt="%.2f")
    s1 = number("Local currency per US dollar, after", 160.0, 1.0, "a_s1", fmt="%.2f")
    with st.expander("Open the working"):
        change = s0 / s1 - 1
        text(f"Change in value = {s0:,.2f} ÷ {s1:,.2f} − 1 = {change:.1%}")
        text(f"The price of a US dollar changed by {s1 / s0 - 1:.1%}. The two "
             "percentages differ because they start from different bases.")
        text("**Think further.** Did prices or interest rates change that much too?")

# 2. Monetary approach ------------------------------------------------------
with tabs[1]:
    st.header("The monetary approach")
    text("**The idea.** Money that grows faster than output raises prices, and "
         "higher prices weaken the currency. It assumes that purchasing power "
         "parity (PPP) holds and that money demand is stable.")
    st.latex(r"\frac{S_1}{S_0} = \frac{(1+m)/(1+y)}{(1+m^{*})/(1+y^{*})}")
    text("S is home currency per unit of foreign currency. m is money supply growth, "
         "y is real output growth, and * means abroad.")
    text("**Question.** What happens to the home currency over one year?")
    m = number("Money supply growth at home, %", 14.0, 0.5, "b_m", low=-20.0, fmt="%.2f")
    mf = number("Money supply growth abroad, %", 5.0, 0.5, "b_mf", low=-20.0, fmt="%.2f")
    y = number("Real output growth at home, %", 2.0, 0.5, "b_y", low=-20.0, fmt="%.2f")
    yf = number("Real output growth abroad, %", 3.0, 0.5, "b_yf", low=-20.0, fmt="%.2f")
    with st.expander("Open the working"):
        home = (1 + m / 100) / (1 + y / 100)
        abroad = (1 + mf / 100) / (1 + yf / 100)
        ratio = home / abroad
        text(f"Home prices factor = {1 + m/100:.4f} ÷ {1 + y/100:.4f} = {home:.4f}")
        text(f"Foreign prices factor = {1 + mf/100:.4f} ÷ {1 + yf/100:.4f} = {abroad:.4f}")
        text(f"S1 ÷ S0 = {home:.4f} ÷ {abroad:.4f} = {ratio:.4f}")
        if ratio > 1.00005:
            text(f"**The home currency loses {1 - 1/ratio:.1%} of its value.** "
                 f"The price of foreign currency rises by {ratio - 1:.1%}.")
        elif ratio < 0.99995:
            text(f"**The home currency gains {1/ratio - 1:.1%} in value.**")
        else:
            text("**The rate does not change.**")
        text("**Think further.** Set home output growth to −3%. Why does the currency "
             "weaken further?")

# 3. Expectations -----------------------------------------------------------
with tabs[2]:
    st.header("Asset markets: why news moves the rate today")
    text("**The idea.** Uncovered interest parity links the rate today to the rate "
         "people expect in a year.")
    st.latex(r"S_0 = E(S_1)\times\frac{1+i^{*}}{1+i}")
    text("S is home currency per unit of foreign currency. E(S1) is the rate expected "
         "in a year. i is the home interest rate and i* the foreign rate.")
    text("**Question.** Bad news changes the expected rate. What happens today?")
    i = number("Home interest rate, % a year", 8.0, 0.5, "c_i", low=0.0, fmt="%.2f")
    iff = number("Foreign interest rate, % a year", 4.0, 0.5, "c_if", low=0.0, fmt="%.2f")
    e1 = number("Expected rate before the news", 60.0, 1.0, "c_e1", fmt="%.2f")
    e2 = number("Expected rate after the news", 70.0, 1.0, "c_e2", fmt="%.2f")
    with st.expander("Open the working"):
        factor = (1 + iff / 100) / (1 + i / 100)
        before, after = e1 * factor, e2 * factor
        text(f"Rate today before = {e1:,.2f} × {1 + iff/100:.4f} ÷ {1 + i/100:.4f} "
             f"= {before:,.4f}")
        text(f"Rate today after = {e2:,.2f} × {1 + iff/100:.4f} ÷ {1 + i/100:.4f} "
             f"= {after:,.4f}")
        text(f"**The home currency's value changes by {before / after - 1:.1%} today**, "
             "although no price and no trade flow has changed.")
        text("**Think further.** What home interest rate would keep today's rate "
             "unchanged after the news?")
        needed = after / before * (1 + i / 100) - 1
        text(f"Answer: (1 + i) = {e2:,.2f} × {1 + iff/100:.4f} ÷ {before:,.4f}, so "
             f"i = {needed:.1%}")

# 4. Reserves run out -------------------------------------------------------
with tabs[3]:
    st.header("First model: the reserves run out")
    text("**The idea.** A government holds the exchange rate fixed while it pays its "
         "deficit with new money. It loses foreign reserves each month.")
    st.latex(r"T = \frac{R}{D}")
    text("T is months until reserves are gone, R is reserves and D is the reserves "
         "lost each month.")
    text("**Question.** How many months do the reserves last?")
    r = number("Reserves, US$ billion", 48.0, 1.0, "d_r", fmt="%.1f")
    d = number("Reserves lost each month, US$ billion", 4.0, 0.5, "d_d", fmt="%.1f")
    with st.expander("Open the working"):
        text(f"T = {r:,.1f} ÷ {d:,.1f} = **{r / d:,.1f} months**")
        text("**Think further.** Will investors wait that long? Each one wants to sell "
             "before the others, so the attack comes while some reserves remain "
             "(Krugman, 1979).")

# 5. Cost of belief ---------------------------------------------------------
with tabs[4]:
    st.header("Second model: belief can cause the crisis")
    text("**The idea.** If investors expect a devaluation, the government must pay "
         "extra interest to keep them. That cost can make it give up.")
    st.latex(r"i - i^{*} \approx p \times d")
    text("p is the chance of a devaluation within one month and d is the size of "
         "the fall.")
    text("**Question.** What extra interest is needed for one month, and over a year?")
    p = number("Chance of devaluation within a month, %", 40.0, 5.0, "e_p", low=0.0,
               fmt="%.1f")
    size = number("Size of the fall, %", 15.0, 1.0, "e_d", low=0.0, fmt="%.1f")
    with st.expander("Open the working"):
        month = p / 100 * size / 100
        text(f"Extra interest for one month = {p:.1f}% × {size:.1f}% = {month:.2%}")
        text(f"Over a year, without compounding = {month:.2%} × 12 = {month * 12:.0%}")
        text(f"**Over a year, with compounding** = (1 + {month:.4f}) to the power 12, "
             f"minus 1 = {(1 + month) ** 12 - 1:.0%}")
        text("**Think further.** Which jobs and loans could survive that rate?")

# 6. Balance sheet ----------------------------------------------------------
with tabs[5]:
    st.header("Third model: the balance sheet breaks")
    text("**The idea.** A firm earns local currency but owes US dollars. When the "
         "local currency falls, the debt grows and the assets do not.")
    st.latex(r"\text{Owners' stake} = \text{Assets} - S \times \text{Debt in US\$}")
    text("**Question.** An Indonesian firm (assumed figures). Is it still solvent "
         "after the fall?")
    a = number("Value of assets, billion rupiah", 900.0, 10.0, "f_a", fmt="%.0f")
    debt = number("Debt, US$ million", 40.0, 1.0, "f_debt", fmt="%.1f")
    r0 = number("Rupiah per US dollar, before", 14000.0, 100.0, "f_r0", fmt="%.0f")
    r1 = number("Rupiah per US dollar, after", 24000.0, 100.0, "f_r1", fmt="%.0f")
    with st.expander("Open the working"):
        for label, rate in (("Before", r0), ("After", r1)):
            owed = debt * rate / 1000
            text(f"{label}: debt = US${debt:,.1f} million × {rate:,.0f} = "
                 f"{owed:,.0f} billion rupiah. Owners' stake = {a:,.0f} − "
                 f"{owed:,.0f} = {a - owed:,.0f} billion rupiah")
        if a - debt * r1 / 1000 < 0:
            text("**The firm is insolvent:** it owes more than it owns.")
        else:
            text("**The firm is still solvent.**")
        text(f"Break-even rate = assets ÷ debt = {a * 1000 / debt:,.0f} rupiah per "
             "US dollar")
        text("**Think further.** What happens to the banks that lent to this firm?")

# 7. Warning signal ---------------------------------------------------------
with tabs[6]:
    st.header("Can crises be predicted?")
    text("**The idea.** A warning signal can catch crises and still give many false "
         "alarms (Kaminsky et al., 1998).")
    st.latex(r"\text{Share caught} = \frac{A}{A+C} \qquad "
             r"\text{Chance of crisis when on} = \frac{A}{A+B}")
    text("**Question.** How good is this signal? All counts are made up.")
    A = st.number_input("A: signal on, crisis followed", min_value=0, value=12, key="g_a")
    B = st.number_input("B: signal on, no crisis", min_value=0, value=24, key="g_b")
    C = st.number_input("C: signal off, crisis followed", min_value=0, value=4, key="g_c")
    D = st.number_input("D: signal off, no crisis", min_value=0, value=110, key="g_d")
    with st.expander("Open the working"):
        if A + C and A + B and B + D:
            text(f"Share of crises caught = {A} ÷ ({A} + {C}) = {A / (A + C):.0%}")
            text(f"Chance of a crisis when the signal is on = {A} ÷ ({A} + {B}) = "
                 f"{A / (A + B):.0%}")
            text(f"Share of calm periods with a false alarm = {B} ÷ ({B} + {D}) = "
                 f"{B / (B + D):.0%}")
            text("**Think further.** Which costs more, a false alarm or a missed crisis?")
        else:
            text("Enter counts above zero to see the working.")
