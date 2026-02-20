import os
from pathlib import Path

import streamlit as st

# Streamlit runs user code in a worker thread; disable telemetry signal handlers.
os.environ.setdefault("CREWAI_DISABLE_TELEMETRY", "true")
os.environ.setdefault("OTEL_SDK_DISABLED", "true")

from latest_ai_development.main import kickoff_with_topic


st.set_page_config(page_title="Latest AI Development", page_icon=":robot_face:")
st.title("Latest AI Development Crew")
st.caption("Run your CrewAI pipeline from a Streamlit interface.")

topic = st.text_input("Topic", value="AI LLMs")

col1, col2 = st.columns(2)
run_clicked = col1.button("Run Crew", type="primary")
show_files = col2.checkbox("Show generated files", value=True)

if run_clicked:
    if not topic.strip():
        st.error("Please enter a topic.")
    else:
        with st.spinner("Running crew..."):
            try:
                result = kickoff_with_topic(topic.strip())
                st.success("Crew run completed.")
                if result is not None:
                    st.write(result)
            except Exception as exc:
                st.exception(exc)

if show_files:
    st.subheader("Generated Outputs")
    output_files = ["qa_report.md", "backend_implementation.md", "report.md"]
    for name in output_files:
        path = Path(name)
        if path.exists():
            st.markdown(f"**{name}**")
            st.code(path.read_text(encoding="utf-8"), language="markdown")
        else:
            st.info(f"{name} not found yet.")
