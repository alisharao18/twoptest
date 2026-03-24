import numpy as np
from scipy.stats import norm
import streamlit as st

st.set_page_config(page_title="Alisha's 2-Sample Proportion Z-Test", page_icon="📊")

def twoptest(n1,p1_hat,n2,p2_hat,alpha,alt):
    p = ((n1 * p1_hat) + (n2 * p2_hat)) / (n1+n2)
    q = 1-p
    se = np.sqrt(((p*q)/n1) + ((p*q)/n2))
    z_cal = (p1_hat - p2_hat) / se
    p = norm.cdf(z_cal)

    if(alt == 'lesser'):
        z_neg = norm.ppf(alpha)
        dictt = {'z_calculated':z_cal , 'z_neg':z_neg , 'p-value' : p}
        return dictt
    elif(alt == 'greater'):
        z_pos = norm.ppf(1-alpha)
        p = 1-p
        dictt = {'z_calculated':z_cal , 'z_pos':z_pos , 'p-value' : p}
        return dictt
    elif(alt == 'two-sided'):
        z_neg = norm.ppf(alpha/2)
        z_pos = norm.ppf(1-(alpha)/2)
        p = (1 - norm.cdf(abs(z_cal))) * 2
        dictt = {'z_calculated':z_cal , 'z_neg':z_neg , 'z_pos':z_pos , 'p-value' : p}
        return dictt
# ── UI ────────────────────────────────────────────────────────────────────────
st.title("📊 Alisha's 2-Sample Proportion Z-Test")
st.markdown("Test whether two population proportions are equal.")
 
st.divider()
 
# ── Sample 1 ──────────────────────────────────────────────────────────────────
st.subheader("Sample 1")
col1, col2 = st.columns(2)
with col1:
    n1 = st.number_input("Sample Size (n₁)", min_value=1, value=200, step=1)
with col2:
    input_type1 = st.radio("Input as", ["Proportion", "Count"], horizontal=True, key="t1")
 
if input_type1 == "Count":
    x1 = st.number_input("Number of Successes (x₁)", min_value=0, value=104, step=1)
    p1_hat = x1 / n1
    st.caption(f"p̂₁ = {x1}/{n1} = {p1_hat:.4f}")
else:
    p1_hat = st.number_input("Sample Proportion (p̂₁)", min_value=0.0, max_value=1.0, value=0.52, step=0.01)
 
st.divider()
 
# ── Sample 2 ──────────────────────────────────────────────────────────────────
st.subheader("Sample 2")
col3, col4 = st.columns(2)
with col3:
    n2 = st.number_input("Sample Size (n₂)", min_value=1, value=150, step=1)
with col4:
    input_type2 = st.radio("Input as", ["Proportion", "Count"], horizontal=True, key="t2")
 
if input_type2 == "Count":
    x2 = st.number_input("Number of Successes (x₂)", min_value=0, value=60, step=1)
    p2_hat = x2 / n2
    st.caption(f"p̂₂ = {x2}/{n2} = {p2_hat:.4f}")
else:
    p2_hat = st.number_input("Sample Proportion (p̂₂)", min_value=0.0, max_value=1.0, value=0.40, step=0.01)
 
st.divider()
 
# ── Test Settings ─────────────────────────────────────────────────────────────
st.subheader("Test Settings")
col5, col6 = st.columns(2)
with col5:
    alpha = st.number_input("Significance Level (α)", min_value=0.01, max_value=0.20, value=0.05, step=0.01)
with col6:
    alt = st.selectbox(
        "Alternative Hypothesis (Hₐ)",
        options=['two-sided', 'greater', 'lesser'],
        format_func=lambda x: {
            'two-sided': 'Two-sided: p₁ ≠ p₂',
            'greater':   'Right-tailed: p₁ > p₂',
            'lesser':    'Left-tailed: p₁ < p₂'
        }[x]
    )
 
st.divider()
 
# ── Run Test ──────────────────────────────────────────────────────────────────
if st.button("Run Z-Test", type="primary", use_container_width=True):
 
    result = twoptest(n1, p1_hat, n2, p2_hat, alpha, alt)
 
    # ── Metrics ───────────────────────────────────────────────────────────────
    st.subheader("Results")
    m1, m2, m3 = st.columns(3)
    m1.metric("p̂₁", f"{p1_hat:.4f}")
    m2.metric("p̂₂", f"{p2_hat:.4f}")
    m3.metric("p̂₁ - p̂₂", f"{p1_hat - p2_hat:.4f}")
 
    st.divider()
 
    c1, c2, c3 = st.columns(3)
    c1.metric("Z Calculated", f"{result['z_calculated']:.4f}")
    c2.metric("P-Value", f"{result['p-value']:.4f}")
    if 'z_pos' in result:
        c3.metric("Z Positive", f"{result['z_pos']:.4f}")
    if 'z_neg' in result:
        c3.metric("Z Negative", f"{result['z_neg']:.4f}")
 
    # ── Decision ──────────────────────────────────────────────────────────────
    st.subheader("Decision")
    p_value = result['p-value']
    if p_value < alpha:
        st.success(f"✅ Reject H₀  —  p-value ({p_value:.4f}) < α ({alpha})")
    else:
        st.error(f"❌ Fail to Reject H₀  —  p-value ({p_value:.4f}) ≥ α ({alpha})")
 
    # ── Hypotheses ────────────────────────────────────────────────────────────
    with st.expander("Hypotheses"):
        st.markdown("**H₀ :** p₁ = p₂")
        labels = {
            'two-sided': "p₁ ≠ p₂",
            'greater':   "p₁ > p₂",
            'lesser':    "p₁ < p₂"
        }
        st.markdown(f"**Hₐ :** {labels[alt]}")
