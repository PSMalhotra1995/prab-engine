import streamlit as st
from engine.redactor import redact_personal_info
from engine.triage_response_generator import build_structured_summary, build_plan
from engine.rules_engine import RulesConfig

st.set_page_config(page_title="P.R.A.B.", layout="centered")

st.title("P.R.A.B.")
st.caption("Predictive Referral Analysis for Brain & Spine")
st.markdown("---")

rules = RulesConfig.load_from_file("config/rules.yaml")

referral_input = st.text_area("Paste referral text below:", height=300)

if st.button("Generate Response"):
    if referral_input.strip():
        redacted = redact_personal_info(referral_input)
        summary = build_structured_summary(redacted, rules)
        plan = build_plan(redacted, rules)
        full_output = f"{summary}\n\n{plan}"
        st.markdown("### PRAB Response")
        st.code(full_output)
        st.download_button("Copy/Download Response", full_output, file_name="prab_response.txt")
    else:
        st.warning("Please paste a referral before generating a response.")

st.markdown("---")
st.caption("Designed by Mr Malhotra")
