"""ACFI7013 International Finance. Week 2 practice lab: balance of payments."""
import streamlit as st

st.set_page_config(page_title="ACFI7013 Week 2 lab", layout="centered")


def text(words):
    """Write plain text; the dollar sign is protected so it is not read as maths."""
    st.markdown(words.replace("$", "\\$"))


def number(label, value, step, key, low=0.0001, fmt="%.4f"):
    return st.number_input(label, min_value=low, value=float(value),
                           step=float(step), format=fmt, key=key)


st.title("Week 2 lab: the balance of payments")
text("ACFI7013 International Finance, Oxford Brookes Business School")
text("Change any number and the working updates. All starting figures are "
     "made up for practice. Try each question by hand before you open the working.")

tabs = st.tabs(["1. Current account", "2. Where does it go?", "3. Paying for the gap",
                "4. Saving and investment", "5. A weaker currency"])

with tabs[0]:
    st.header("Surplus or deficit?")
    text("**The idea.** The **current account** records what a country earns and spends "
         "with the rest of the world. A **credit** is money received; a **debit** is "
         "money paid. **Primary income** is interest, dividends and pay. **Secondary "
         "income** is transfers, such as money sent home.")
    st.latex(r"CA = \text{goods} + \text{services} + \text{primary income} + "
             r"\text{secondary income}")
    text("Each part is credits less debits.")
    text("**Question.** What is the current account balance, in money and as a share "
         "of **gross domestic product (GDP)**? All figures are in US$ billion.")
    parts = []
    for name, key, cr, db in (("Goods", "g", 180.0, 260.0),
                              ("Services", "s", 95.0, 60.0),
                              ("Primary income", "p", 20.0, 45.0),
                              ("Secondary income", "x", 40.0, 10.0)):
        c = number(f"{name}: credits", cr, 5.0, f"a_{key}c", low=0.0, fmt="%.1f")
        d = number(f"{name}: debits", db, 5.0, f"a_{key}d", low=0.0, fmt="%.1f")
        parts.append((name, c, d))
    gdp = number("GDP", 1500.0, 50.0, "a_gdp", low=1.0, fmt="%.0f")
    with st.expander("Open the working"):
        total = 0.0
        for name, c, d in parts:
            total += c - d
            text(f"{name}: {c:,.1f} − {d:,.1f} = {c - d:+,.1f}")
        word = "surplus" if total > 0 else "deficit" if total < 0 else "balance"
        text(f"**Current account = {total:+,.1f}, a {word} of "
             f"{abs(total) / gdp:.1%} of GDP**")
        text("**Think further.** Which part drives the result? Would that part worry you?")

with tabs[1]:
    st.header("Where does it go?")
    text("**The idea.** Each transaction belongs to one account. **Foreign direct "
         "investment (FDI)** gives control of a business. **Portfolio investment** is "
         "buying shares or bonds without control. **Reserves** are the central bank's "
         "gold and foreign currency.")
    text("**Question.** Choose an account for each transaction, then open the working.")
    options = ["Choose one", "Goods", "Services", "Primary income", "Secondary income",
               "Capital account", "Financial account: FDI",
               "Financial account: portfolio investment", "Reserves"]
    items = [
        ("A Filipino nurse in the United Kingdom (UK) sends money to her family",
         "Secondary income"),
        ("A Chinese student pays fees to a UK university", "Services"),
        ("A United States firm builds a factory in Viet Nam", "Financial account: FDI"),
        ("A Japanese pension fund buys UK government bonds",
         "Financial account: portfolio investment"),
        ("A French investor receives a dividend from a Brazilian company",
         "Primary income"),
        ("A UK firm buys machines from Germany", "Goods"),
        ("A government cancels a debt owed by a poorer country", "Capital account"),
        ("A central bank sells US dollars to support its currency", "Reserves"),
    ]
    picks = [st.selectbox(q, options, key=f"b_{n}") for n, (q, _) in enumerate(items)]
    with st.expander("Open the working"):
        right = 0
        for (q, answer), pick in zip(items, picks):
            ok = pick == answer
            right += ok
            text(f"{'✅' if ok else '❌'} {q}: **{answer}**")
        text(f"You have {right} out of {len(items)}.")
        text("**Think further.** For each one, which country records a credit?")

with tabs[2]:
    st.header("How is the gap paid for?")
    text("**The idea.** The accounts balance. A country that spends more than it earns "
         "borrows, sells assets or uses reserves.")
    st.latex(r"CA + \text{capital} + \text{financial} + \text{errors} + "
             r"\text{reserves} = 0")
    text("A plus sign means money coming in. For reserves, a plus sign means the "
         "central bank has used them. All figures are in US$ billion.")
    text("**Question.** What are the basic balance, the overall balance and the change "
         "in reserves?")
    ca = number("Current account", -40.0, 5.0, "c_ca", low=-10000.0, fmt="%.1f")
    ka = number("Capital account", 1.0, 1.0, "c_ka", low=-10000.0, fmt="%.1f")
    fdi = number("Financial account: FDI, net", 18.0, 1.0, "c_f", low=-10000.0, fmt="%.1f")
    port = number("Financial account: portfolio, net", -7.0, 1.0, "c_p", low=-10000.0,
                  fmt="%.1f")
    other = number("Financial account: loans and deposits, net", 15.0, 1.0, "c_o",
                   low=-10000.0, fmt="%.1f")
    err = number("Net errors and omissions", -2.0, 1.0, "c_e", low=-10000.0, fmt="%.1f")
    with st.expander("Open the working"):
        fin = fdi + port + other
        basic = ca + ka + fin
        overall = basic + err
        text(f"Financial account = {fdi:+,.1f} {port:+,.1f} {other:+,.1f} = {fin:+,.1f}")
        text(f"Basic balance = {ca:+,.1f} {ka:+,.1f} {fin:+,.1f} = {basic:+,.1f}")
        text(f"Overall balance = {basic:+,.1f} {err:+,.1f} = {overall:+,.1f}")
        if overall < 0:
            text(f"**The central bank uses {-overall:,.1f} of reserves.**")
        elif overall > 0:
            text(f"**Reserves rise by {overall:,.1f}.**")
        else:
            text("**Reserves do not change.**")
        text("**Think further.** Which kind of money coming in could leave fastest?")

with tabs[3]:
    st.header("Saving, investment and the government")
    text("**The idea.** A country that invests more than it saves runs a current "
         "account deficit.")
    st.latex(r"CA = S - I = (\text{private saving} - I) + (T - G)")
    text("T is taxes, G is government spending and I is investment.")
    text("**Question.** What is the current account? All figures are in US$ billion.")
    sp = number("Private saving", 320.0, 10.0, "d_s", low=0.0, fmt="%.1f")
    inv = number("Investment", 300.0, 10.0, "d_i", low=0.0, fmt="%.1f")
    t = number("Taxes", 250.0, 10.0, "d_t", low=0.0, fmt="%.1f")
    g = number("Government spending", 310.0, 10.0, "d_g", low=0.0, fmt="%.1f")
    with st.expander("Open the working"):
        private = sp - inv
        gov = t - g
        text(f"Private saving less investment: {sp:,.1f} − {inv:,.1f} = {private:+,.1f}")
        text(f"Taxes less government spending: {t:,.1f} − {g:,.1f} = {gov:+,.1f}")
        text(f"**Current account = {private:+,.1f} {gov:+,.1f} = {private + gov:+,.1f}**")
        text("**Think further.** Raise government spending by 40. What happens to the "
             "current account if nothing else changes?")

with tabs[4]:
    st.header("A weaker currency: worse before better?")
    text("**The idea.** When the pound falls, imports cost more at once. Buyers take "
         "time to change what they buy. This path is called the **J curve**.")
    st.latex(r"\text{Trade balance} = \text{exports} - "
             r"\frac{\text{imports in US\$}}{S}")
    text("S is US dollars for £1. Exports are priced in pounds and imports in dollars.")
    text("**Question.** What is the trade balance before the fall, just after it and later?")
    ex = number("Exports, £ billion", 90.0, 5.0, "e_x", low=0.0, fmt="%.1f")
    im = number("Imports, US$ billion", 125.0, 5.0, "e_m", low=0.0, fmt="%.1f")
    s0 = number("Rate before", 1.25, 0.01, "e_s0")
    s1 = number("Rate after the fall", 1.10, 0.01, "e_s1")
    up = number("Later: export volume rises by, %", 12.0, 1.0, "e_u", low=0.0, fmt="%.1f")
    down = number("Later: import volume falls by, %", 10.0, 1.0, "e_d", low=0.0,
                  fmt="%.1f")
    with st.expander("Open the working"):
        if down > 100:
            text("Imports cannot fall by more than 100%.")
        else:
            before = ex - im / s0
            just = ex - im / s1
            ex2 = ex * (1 + up / 100)
            im2 = im * (1 - down / 100)
            later = ex2 - im2 / s1
            text(f"Before: {ex:,.1f} − {im:,.1f} ÷ {s0:.4f} = {before:+,.1f} (£ billion)")
            text(f"Just after: {ex:,.1f} − {im:,.1f} ÷ {s1:.4f} = {just:+,.1f} (£ billion)")
            text(f"Later: {ex2:,.1f} − {im2:,.1f} ÷ {s1:.4f} = {later:+,.1f} (£ billion)")
            text("**Think further.** Set both later changes to 3%. Does the balance "
                 "recover?")
