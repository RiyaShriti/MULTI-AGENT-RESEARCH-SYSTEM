import streamlit as st

st.set_page_config(
    page_title="Multi-Agent Research System",
    page_icon="Research",
    layout="wide",
)

st.title("Multi-Agent Research System")
st.caption("Search Agent -> Reader Agent -> Writer -> Critic")

if "state" not in st.session_state:
    st.session_state.state = None

with st.form("research_form"):
    topic = st.text_input(
        "Research topic",
        placeholder="e.g. Impact of war on stock markets",
    )

    submitted = st.form_submit_button(
        "Run Research",
        use_container_width=True,
    )

if submitted:

    if not topic.strip():
        st.warning("Please enter a research topic.")
        st.stop()

    st.session_state.state = None

    status_box = st.status(
        "Starting multi-agent research...",
        expanded=True,
    )

    try:
        from pipeline import run_research_pipeline

        status_box.write("Step 1 - Search Agent is gathering sources...")
        status_box.write("Step 2 - Reader Agent is scraping content...")
        status_box.write("Step 3 - Writer is preparing the report...")
        status_box.write("Step 4 - Critic is reviewing the report...")

        result = run_research_pipeline(topic)

        st.session_state.state = result

        status_box.update(
            label="Pipeline complete",
            state="complete",
            expanded=False,
        )

    except Exception as e:

        status_box.update(
            label="Pipeline failed",
            state="error",
            expanded=True,
        )

        st.exception(e)


state = st.session_state.state

if state:

    tab_report, tab_feedback, tab_search, tab_scraped = st.tabs(
        [
            "Report",
            "Critic Feedback",
            "Search Results",
            "Scraped Content",
        ]
    )

    with tab_report:

        st.subheader("Final Report")

        report = state.get("report", "")

        if hasattr(report, "content"):
            report = report.content

        st.markdown(
            report if report else "_No report generated._"
        )

        st.download_button(
            "Download Report",
            data=str(report),
            file_name="report.md",
            mime="text/markdown",
        )

    with tab_feedback:

        st.subheader("Critic Feedback")

        feedback = state.get("feedback", "")

        if hasattr(feedback, "content"):
            feedback = feedback.content

        st.markdown(
            feedback if feedback else "_No feedback generated._"
        )

    with tab_search:

        st.subheader("Search Results")

        st.text_area(
            "Search Agent Output",
            value=str(state.get("search_results", "")),
            height=400,
        )

    with tab_scraped:

        st.subheader("Scraped Content")

        st.text_area(
            "Reader Agent Output",
            value=str(state.get("scraped_content", "")),
            height=400,
        )

else:

    st.info(
        "Enter a research topic above and click "
        "Run Research to start."
    )