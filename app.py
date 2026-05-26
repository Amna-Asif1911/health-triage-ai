import io
import streamlit as st
import pandas as pd
import plotly.express as px

from engine.triage_engine import process_report
from engine.outbreak_detector import detect_outbreak_clusters

from utils.database import (
    create_table,
    save_report,
    fetch_reports,
    clear_reports
)

# =========================
# CREATE DATABASE
# =========================

create_table()

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="Health Triage",
    page_icon="🏥",
    layout="wide"
)

# =========================
# TITLE
# =========================

st.markdown(
    """
    <h1 style='text-align: center; color: #0E7490;'>
    🏥 Health Triage
    </h1>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    AI-Powered Health Workflow Automation Agent
    """
)

# =========================
# SIDEBAR
# =========================

st.sidebar.title("🏥 Health Triage")

portal = st.sidebar.radio(

    "Navigation",

    [
        "🩺 Health Worker Portal",
        "📊 District Officer Portal"
    ]
)

st.sidebar.markdown("---")

if "Health Worker" in portal:

    st.sidebar.info(
        """
        Submit health field reports using text,
        Excel, or CSV files and receive instant
        AI-powered severity analysis.
        """
    )

else:

    st.sidebar.info(
        """
        Monitor nationwide health reports,
        outbreak alerts, severe cases,
        and district-level analytics automatically.
        """
    )

# ==================================================
# MOCK DATA SECTION
# ==================================================

st.markdown("---")

st.subheader("🧪 Demo Sample Reports")

if st.button("Generate Mock Data"):

    mock_reports = [

        "2 patients have mild fever in Lahore.",

        "Rawalpindi me 3 bachay dehydration aur diarrhea ka shikar hain.",

        "Pasrur me wabaa ka shak hai.",

        "Karachi me elderly patient ko cough aur fever hai.",

        "Chak 47 me severe diarrhea cases report hue hain.",

        "Multan me dirty water ki wajah se log beemar ho rahe hain.",

        "Sector F7 Islamabad main 4 bachy bemar hain."
    ]

    for report_text in mock_reports:

        result = process_report(report_text)

        save_report(result)

    st.success(
        "Mock data generated successfully!"
    )

# ==================================================
# RESET DATA
# ==================================================

if st.button("🗑 Reset Demo Data"):

    clear_reports()

    st.success(
        "All reports deleted successfully!"
    )

# ==================================================
# HEALTH WORKER PORTAL
# ==================================================

if "Health Worker" in portal:

    st.header("🩺 Health Worker Portal")

    # =====================================
    # TEXT REPORT
    # =====================================

    report = st.text_area(
        "Enter Health Report"
    )

    if st.button("Submit Report"):

        result = process_report(report)

        save_report(result)

        # Verdict
        st.subheader("🚨 Verdict")

        if result["verdict"] == "DANGER":

            st.error("DANGER")

        else:

            st.success("NORMAL")

        # Severity
        st.subheader("📊 Severity")

        st.write(
            f"{result['severity']} / 5"
        )

        # Confidence
        st.subheader("🎯 Confidence")

        st.write(
            f"{result['confidence']}%"
        )

        # Location
        st.subheader("📍 Detected Location")

        st.write(
            result["location"]
        )

        # Explanation
        st.subheader("🧠 Explainability")

        for item in result["explanation"]:

            st.write(f"• {item}")

    st.markdown("---")

    # =====================================
    # FILE UPLOAD
    # =====================================

    st.subheader("📂 Upload Excel or CSV File")

    uploaded_file = st.file_uploader(

        "Upload Excel or CSV Reports",

        type=["xlsx", "csv"]
    )

    if uploaded_file is not None:

        # =====================================
        # READ FILE
        # =====================================

        if uploaded_file.name.endswith(".csv"):

            df = pd.read_csv(uploaded_file)

        else:

            df = pd.read_excel(uploaded_file)

        st.write("Preview of Uploaded File")

        st.dataframe(df)

        # =====================================
        # SELECT COLUMN
        # =====================================

        selected_column = st.selectbox(

            "Select the column containing reports",

            df.columns
        )

        # =====================================
        # PROCESS FILE
        # =====================================

        if st.button("Process Uploaded Reports"):

            processed_count = 0

            for report_text in df[selected_column]:

                result = process_report(
                    str(report_text)
                )

                save_report(result)

                processed_count += 1

            st.success(
                f"{processed_count} reports processed successfully!"
            )

# ==================================================
# DISTRICT OFFICER DASHBOARD
# ==================================================

elif "District Officer" in portal:

    st.header("📊 District Officer Dashboard")

    st.info(
        """
        All reports submitted by field workers
        appear here automatically.

        Cluster alerts are generated when
        3 or more severe reports are detected
        from the same location within 72 hours.
        """
    )

    # =====================================
    # FETCH REPORTS
    # =====================================

    reports = fetch_reports()

    # =====================================
    # OUTBREAK ALERTS
    # =====================================

    outbreak_alerts = detect_outbreak_clusters()

    if outbreak_alerts:

        st.error(
            "🚨 Possible outbreak clusters detected in the following locations"
        )

        for alert in outbreak_alerts:

            st.warning(
                f"""
                🚨 Outbreak Location: {alert['location']}

                Severe Reports Detected: {alert['count']}
                """
            )

    else:

        st.success(
            "✅ No outbreak clusters detected."
        )

    st.markdown("---")

    # =====================================
    # NO REPORTS
    # =====================================

    if len(reports) == 0:

        st.warning("No reports found.")

    else:

        # =====================================
        # DATAFRAME
        # =====================================

        columns = [

            "ID",
            "Report",
            "Cleaned Text",
            "Severity",
            "Verdict",
            "Confidence",
            "Location",
            "Timestamp"
        ]

        df = pd.DataFrame(
            reports,
            columns=columns
        )

        # =====================================
        # KPI CARDS
        # =====================================

        total_reports = len(df)

        danger_reports = len(
            df[df["Verdict"] == "DANGER"]
        )

        normal_reports = len(
            df[df["Verdict"] == "NORMAL"]
        )

        average_severity = round(
            df["Severity"].mean(),
            1
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Reports",
            total_reports
        )

        col2.metric(
            "Danger Reports",
            danger_reports
        )

        col3.metric(
            "Normal Reports",
            normal_reports
        )

        col4.metric(
            "Avg Severity",
            average_severity
        )

        st.markdown("---")

        # =====================================
        # CHARTS
        # =====================================

        col1, col2 = st.columns(2)

        # Severity Chart
        with col1:

            severity_chart = px.histogram(

                df,

                x="Severity",

                title="Severity Distribution"
            )

            st.plotly_chart(
                severity_chart,
                use_container_width=True
            )

        # Verdict Pie Chart
        with col2:

            verdict_chart = px.pie(

                df,

                names="Verdict",

                title="Danger vs Normal Reports"
            )

            st.plotly_chart(
                verdict_chart,
                use_container_width=True
            )

        # =====================================
        # LOCATION ANALYTICS
        # =====================================

        location_chart = px.bar(

            df,

            x="Location",

            title="Reports by Location"
        )

        st.plotly_chart(
            location_chart,
            use_container_width=True
        )

        st.markdown("---")

        # =====================================
        # REPORT TABLE
        # =====================================

        st.subheader("📝 All Submitted Reports")

        st.dataframe(
            df,
            use_container_width=True
        )

# ==================================================
# FOOTER
# ==================================================

st.markdown("---")

st.caption(
    "Health Triage AI | Workflow Automation Agent for Healthcare Monitoring"
)