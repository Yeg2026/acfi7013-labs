"""ACFI7013 International Finance. Week 3 practice lab: parity conditions."""
import streamlit as st

st.set_page_config(page_title="ACFI7013 Week 3 lab", layout="centered")


def text(words):
    """Write plain text; the dollar sign is protected so it is not read as maths."""
    st.markdown(words.replace("$", "\\$"))


def number(label, value, step, key, low=0.0001, fmt="%.4f"):
    return st.number_input(label, min_value=low, value=float(value),
                           step=float(step), format=fmt, key=key)


st.title("Week 3 lab: parity conditions")
text("ACFI7013 International Finance, Oxford Brookes Business School")
text("Change any number and the working updates. All starting figures are "
     "made up for practice. Try each question by hand before you open the working.")

tabs = st.tabs(["1. One price", "2. Real exchange rate", "3. Fisher effects",
                "4. Covered interest parity", "5. Carry trade"])

# 1. Law of one price -------------------------------------------------------
with tabs[0]:
    st.header("Law of one price")
    text("**The idea.** The same good should cost the same in two countries once "
         "both prices are in one currency. **Arbitrage** means buying where it is "
         "cheap and selling where it is dear.")
    st.latex(r"P = S \times P^{*}")
    text("P is the price at home. P* is the price abroad. S is the exchange rate: "
         "units of home currency for one unit of foreign currency.")
    text("**Question.** Silver is traded in London in United States (US) dollars "
         "and in Tokyo in Japanese yen. Is there a profit after costs?")
    s = number("Exchange rate, yen per US dollar", 150.0, 0.5, "a_s", fmt="%.2f")
    pf = number("Price in London, US dollars per ounce", 60.0, 1.0, "a_pf", fmt="%.2f")
    ph = number("Price in Tokyo, yen per ounce", 9200.0, 50.0, "a_ph", fmt="%.0f")
    c = number("Trading costs, % of the London value", 0.5, 0.1, "a_c", low=0.0,
               fmt="%.2f")
    with st.expander("Show the working"):
        parity = s * pf
        gap = ph - parity
        cost = parity * c / 100
        profit = abs(gap) - cost
        text(f"Parity price = {s:,.2f} × {pf:,.2f} = ¥{parity:,.0f}")
        text(f"Gap = Tokyo price − parity price = ¥{gap:,.0f}")
        text(f"Costs = {c:.2f}% × ¥{parity:,.0f} = ¥{cost:,.0f}")
        if profit > 0.5:
            buy, sell = ("London", "Tokyo") if gap > 0 else ("Tokyo", "London")
            text(f"**Profit = ¥{profit:,.0f} an ounce.** Buy in {buy} and sell in "
                 f"{sell}. This trading pushes the two prices towards each other.")
        else:
            text("**No profit.** The gap is no larger than the costs, so it can last.")

# 2. Real exchange rate -----------------------------------------------------
with tabs[1]:
    st.header("Purchasing power parity and the real exchange rate")
    text("**Relative purchasing power parity** says the exchange rate moves to "
         "offset the difference in inflation. The **real exchange rate** (q) "
         "compares the price of foreign goods with the price of home goods.")
    st.latex(r"S_1^{PPP} = S_0 \times \frac{1+\pi}{1+\pi^{*}}")
    st.latex(r"\frac{q_1}{q_0} = \frac{S_1}{S_0}\times\frac{1+\pi^{*}}{1+\pi}")
    text("π is inflation at home. π* is inflation abroad. S is home currency per "
         "unit of foreign currency.")
    text("**Question.** Over one year, did the home currency fall as far as prices "
         "implied? Are home goods now cheaper or dearer to foreigners?")
    s0 = number("Exchange rate at the start", 20.0, 0.5, "b_s0")
    s1 = number("Exchange rate one year later", 22.0, 0.5, "b_s1")
    pi = number("Inflation at home, % a year", 25.0, 0.5, "b_pi", low=-20.0, fmt="%.2f")
    pif = number("Inflation abroad, % a year", 3.0, 0.5, "b_pif", low=-20.0, fmt="%.2f")
    with st.expander("Show the working"):
        implied = s0 * (1 + pi / 100) / (1 + pif / 100)
        ratio = (s1 / s0) * (1 + pif / 100) / (1 + pi / 100)
        text(f"Rate implied by prices = {s0:,.4f} × {1 + pi/100:.4f} ÷ "
             f"{1 + pif/100:.4f} = {implied:,.4f}")
        text(f"Change in q = ({s1:,.4f} ÷ {s0:,.4f}) × {1 + pif/100:.4f} ÷ "
             f"{1 + pi/100:.4f} = {ratio:.4f}")
        if ratio < 0.9999:
            text(f"**Real appreciation of {(1 - ratio):.1%}.** q fell: home goods "
                 "became dearer to foreigners, so exporters find it harder to compete.")
        elif ratio > 1.0001:
            text(f"**Real depreciation of {(ratio - 1):.1%}.** q rose: home goods "
                 "became cheaper to foreigners, so exporters find it easier to compete.")
        else:
            text("**No real change.** The exchange rate offset the inflation gap.")

# 3. Fisher effects ---------------------------------------------------------
with tabs[2]:
    st.header("Fisher effect and international Fisher effect")
    text("The **nominal interest rate** (i) is the rate you see. It covers a "
         "**real interest rate** (r), the gain in what you can buy, and expected "
         "inflation. The **international Fisher effect** says the currency with "
         "the higher interest rate is expected to fall.")
    st.latex(r"(1+i) = (1+r)(1+\pi^{e})")
    st.latex(r"E(S_1) = S_0 \times \frac{1+i}{1+i^{*}}")
    text("πᵉ is expected inflation. i is the home rate and i* the foreign rate. "
         "E(S₁) is the exchange rate expected in one year.")
    text("**Question.** Both countries pay the same real rate. What are the two "
         "nominal rates, and what exchange rate is expected in a year?")
    s0f = number("Exchange rate today, home currency per unit of foreign currency",
                 80.0, 1.0, "c_s0")
    r = number("Real interest rate in both countries, %", 2.0, 0.25, "c_r",
               low=-5.0, fmt="%.2f")
    e = number("Expected inflation at home, %", 8.0, 0.5, "c_e", low=-20.0, fmt="%.2f")
    ef = number("Expected inflation abroad, %", 3.0, 0.5, "c_ef", low=-20.0, fmt="%.2f")
    with st.expander("Show the working"):
        i = (1 + r / 100) * (1 + e / 100) - 1
        fi = (1 + r / 100) * (1 + ef / 100) - 1
        es = s0f * (1 + i) / (1 + fi)
        text(f"Home rate = {1 + r/100:.4f} × {1 + e/100:.4f} − 1 = {i:.2%}")
        text(f"Foreign rate = {1 + r/100:.4f} × {1 + ef/100:.4f} − 1 = {fi:.2%}")
        text(f"Expected rate = {s0f:,.4f} × {1 + i:.4f} ÷ {1 + fi:.4f} = {es:,.4f}")
        if es > s0f + 0.00005:
            text("**The home currency is expected to fall.** Its higher interest "
                 "rate only makes up for that fall.")
        elif es < s0f - 0.00005:
            text("**The home currency is expected to rise.** Its lower interest "
                 "rate is balanced by that rise.")
        else:
            text("**No change is expected.** The two interest rates are equal.")

# 4. Covered interest parity ------------------------------------------------
with tabs[3]:
    st.header("Covered interest parity")
    text("A **forward rate** is an exchange rate agreed today for payment later. "
         "The **spot rate** is today's rate. **Covered interest parity** says the "
         "forward rate leaves no profit from borrowing in one currency and lending "
         "in another without currency risk.")
    st.latex(r"F = S \times \frac{1+i\times d/360}{1+i^{*}\times d/360}")
    text("F is the forward rate. S is the spot rate. i is the yen rate and i* the "
         "US dollar rate, each a year. d is the number of days.")
    text("**Question.** A bank quotes you a forward rate. Is it fair? If not, "
         "which currency would you borrow, and what is your profit?")
    sp = number("Spot rate, yen per US dollar", 150.0, 0.5, "d_s", fmt="%.2f")
    q = number("Bank's forward quote, yen per US dollar", 149.50, 0.1, "d_q", fmt="%.2f")
    iy = number("Yen interest rate, % a year", 1.0, 0.25, "d_iy", low=-2.0, fmt="%.3f")
    iu = number("US dollar interest rate, % a year", 5.0, 0.25, "d_iu", low=-2.0,
                fmt="%.3f")
    days = st.selectbox("Days until payment", [30, 90, 180, 360], index=2, key="d_d")
    amount = number("Amount you can borrow, yen", 200000000.0, 10000000.0, "d_a",
                    fmt="%.0f")
    with st.expander("Show the working"):
        gy = 1 + iy / 100 * days / 360
        gu = 1 + iu / 100 * days / 360
        fair = sp * gy / gu
        text(f"Parity forward rate = {sp:,.2f} × {gy:.6f} ÷ {gu:.6f} = "
             f"{fair:,.2f} yen per US dollar")
        if abs(q - fair) < 0.005:
            text("**The quote is fair.** There is no profit to make.")
        elif q > fair:
            usd = amount / sp
            end = usd * gu
            back = end * q
            owe = amount * gy
            text("The bank pays too many yen for a later dollar. Borrow yen and "
                 "lend dollars.")
            text(f"1. Borrow ¥{amount:,.0f}.")
            text(f"2. Buy dollars today: US${usd:,.0f}.")
            text(f"3. Lend them: US${usd:,.0f} × {gu:.6f} = US${end:,.0f}.")
            text(f"4. Agree today to sell them at {q:,.2f}: ¥{back:,.0f}.")
            text(f"5. Repay the loan: ¥{owe:,.0f}.")
            text(f"**Profit = ¥{back - owe:,.0f}**, fixed on the first day.")
        else:
            usd = amount / sp
            yen_end = amount * gy
            back = yen_end / q
            owe = usd * gu
            text("The bank asks too few yen for a later dollar. Borrow dollars and "
                 "lend yen.")
            text(f"1. Borrow US${usd:,.0f}.")
            text(f"2. Buy yen today: ¥{amount:,.0f}.")
            text(f"3. Lend them: ¥{amount:,.0f} × {gy:.6f} = ¥{yen_end:,.0f}.")
            text(f"4. Agree today to buy dollars at {q:,.2f}: US${back:,.0f}.")
            text(f"5. Repay the loan: US${owe:,.0f}.")
            text(f"**Profit = US${back - owe:,.0f}**, fixed on the first day.")

# 5. Carry trade ------------------------------------------------------------
with tabs[4]:
    st.header("Carry trade: no forward contract")
    text("A **carry trade** borrows where interest rates are low and lends where "
         "they are high, and leaves the exchange rate open. The **break-even rate** "
         "is the future rate at which you neither gain nor lose.")
    st.latex(r"S^{break\text{-}even} = S_0 \times \frac{1+i}{1+i^{*}}")
    text("i is the interest rate where you borrow (yen) and i* where you lend "
         "(US dollars), for one year.")
    text("**Question.** You borrow yen and lend US dollars for one year. What do "
         "you gain or lose?")
    loan = number("Amount borrowed, yen", 50000000.0, 10000000.0, "e_a", fmt="%.0f")
    e0 = number("Spot rate today, yen per US dollar", 150.0, 0.5, "e_s0", fmt="%.2f")
    e1 = number("Spot rate in one year, yen per US dollar", 138.0, 0.5, "e_s1",
                fmt="%.2f")
    bi = number("Yen interest rate, % a year", 1.0, 0.25, "e_i", low=-2.0, fmt="%.3f")
    li = number("US dollar interest rate, % a year", 5.0, 0.25, "e_if", low=-2.0,
                fmt="%.3f")
    with st.expander("Show the working"):
        usd = loan / e0
        end = usd * (1 + li / 100)
        back = end * e1
        owe = loan * (1 + bi / 100)
        even = e0 * (1 + bi / 100) / (1 + li / 100)
        text(f"Dollars today = ¥{loan:,.0f} ÷ {e0:,.2f} = US${usd:,.0f}")
        text(f"Dollars in one year = US${end:,.0f}")
        text(f"Changed back into yen = US${end:,.0f} × {e1:,.2f} = ¥{back:,.0f}")
        text(f"Loan to repay = ¥{owe:,.0f}")
        text(f"Break-even rate = {even:,.2f} yen per US dollar")
        result = back - owe
        word = "Gain" if result >= 0 else "Loss"
        text(f"**{word} = ¥{abs(result):,.0f}**")
        text("This trade carries currency risk: the rate in one year is not known "
             "on the first day.")
