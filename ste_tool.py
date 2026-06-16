import streamlit as st

# Title and subtitle
st.title("United Airlines – TDM DocCheck Prototype")
st.write("Tech Data Management Compliance Checker for Aviation Bulletins")

# Input box
user_text = st.text_area("Paste bulletin text here:")

# Simple STE correction rules (prototype)
def apply_corrections(text):
    corrections = []
    score = 100

    # Example rule: replace "&" with "and"
    if "&" in text:
        text = text.replace("&", "and")
        corrections.append("Replaced '&' with 'and'")
        score -= 5

    # Example rule: numbers less than 10 should be written out
    for i in range(1, 10):
        if str(i) in text:
            text = text.replace(str(i), f"{i} ({['one','two','three','four','five','six','seven','eight','nine'][i-1]})")
            corrections.append(f"Converted {i} to word form")
            score -= 5

    return text, corrections, max(score, 0)

# Process input
if user_text:
    corrected_text, corrections, score = apply_corrections(user_text)

    st.subheader("Corrected Text")
    st.write(corrected_text)

    st.subheader("Corrections Applied")
    for c in corrections:
        st.write("- " + c)

    st.subheader("Compliance Score")
    st.write(f"{score}%")

    # Download button
    st.download_button(
        label="Download Report",
        data=corrected_text,
        file_name="tdm_doccheck_report.txt",
        mime="text/plain"
    )
