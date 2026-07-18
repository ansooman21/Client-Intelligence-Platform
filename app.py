import json
import streamlit as st

from utils import read_docx, read_txt
from prompt import SYSTEM_PROMPT
from gemini_service import analyze

st.set_page_config(
    page_title="FUME Client Intelligence",
    layout="wide"
)

st.title("FUME Client Intelligence Prototype")
st.write(
    "Analyze a client-coach conversation and generate structured client intelligence."
)

uploaded_file = st.file_uploader(
    "Upload Conversation",
    type=["docx", "txt"]
)


def show_section(title, data):
    st.subheader(title)

    if not isinstance(data, dict):
        st.write(data)
        st.divider()
        return

    st.write("**Status**")
    st.write(data.get("status", "Not Available"))

    st.write("**Summary**")
    st.write(data.get("summary", "Not Available"))

    if "information_type" in data:
        st.write("**Information Type**")
        st.info(data["information_type"])

    evidence = data.get("evidence", [])

    if evidence:
        with st.expander("Supporting Evidence"):
            for item in evidence:
                day = item.get("day", "")
                quote = item.get("quote", "")

                st.markdown(f"**{day}**")
                st.write(f"> {quote}")

    st.divider()


if uploaded_file:

    if uploaded_file.name.endswith(".docx"):
        conversation = read_docx(uploaded_file)
    else:
        conversation = read_txt(uploaded_file)

    with st.expander("View Conversation"):
        st.text(conversation)

    if st.button("Analyze Conversation", type="primary"):

        with st.spinner("Generating client intelligence..."):

            report = analyze(
                conversation,
                SYSTEM_PROMPT
            )

        if "error" in report:

            st.error("Failed to generate structured output.")

            st.code(report["raw_output"])

            st.stop()

        st.success("Analysis Complete")

        st.header("Weekly Client Summary")
        st.write(report.get("weekly_summary", "Not Available"))

        show_section(" Nutrition", report.get("nutrition", {}))
        show_section(" Exercise", report.get("exercise", {}))
        show_section(" Sleep", report.get("sleep", {}))
        show_section(" Water Intake", report.get("water", {}))
        show_section(" Symptoms", report.get("symptoms", {}))
        show_section(" Stress", report.get("stress", {}))
        show_section(" Engagement", report.get("engagement", {}))

        show_section("🚧 Key Barriers", report.get("barriers", {}))

        st.divider()

        show_section(
            "📝 Pending Actions",
            report.get("pending_actions", {})
            )

        st.divider()

        st.subheader("⚠ Risk / Attention Flags")

        risks = report.get("risk_flags", [])

        if risks:
            for risk in risks:

                st.warning(
                    f"**{risk.get('level', 'Unknown')} Risk:** {risk.get('issue', 'No Issue')}"
                )

                st.write(f"**Reason:** {risk.get('reason', 'Not Available')}")

                if "information_type" in risk:
                    st.write(f"**Information Type:** {risk['information_type']}")

                evidence = risk.get("evidence", [])

                if evidence:
                    with st.expander("Supporting Evidence"):
                        for item in evidence:
                            st.markdown(f"**{item.get('day', '')}**")
                            st.write(f"> {item.get('quote', '')}")

                st.divider()

        else:
            st.success("No significant risk flags.")

        st.divider()

        st.subheader("Recommended Next Action")


        coach = report.get("coach_recommendation", {})

        recommendations = coach.get("recommendations", [])

        if recommendations:
            for rec in recommendations:
                st.write(f"• {rec}")
        else:
            st.write("No recommendation available.")

        st.divider()

        st.subheader("Human Review")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.button("✅ Approve")

        with col2:
            st.button("✏ Edit")

        with col3:
            st.button("❌ Reject")

        st.divider()

        st.subheader("Structured JSON Output")

        st.json(report)

        st.download_button(
            "Download JSON",
            data=json.dumps(report, indent=4),
            file_name="client_intelligence.json",
            mime="application/json"
        )