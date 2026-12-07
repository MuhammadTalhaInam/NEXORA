
import streamlit as st
import pandas as pd
import plotly.express as px
import os

# =========================================================
# NEXORA - INTERNSHIP INTELLIGENCE PLATFORM
# =========================================================

st.set_page_config(
    page_title="NEXORA | Internship Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
PROCESSED_DIR = os.path.join(BASE_DIR, "data", "processed")


# ---------------------- THEME ----------------------------

st.markdown("""
<style>
    /* Main application */
    .stApp {
        background: #F4F7FC;
        color: #172B4D;
    }

    .block-container {
        max-width: 1500px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* Typography */
    h1, h2, h3, h4 {
        color: #142B4D !important;
        font-weight: 700 !important;
        letter-spacing: -0.4px;
    }

    p, label, .stMarkdown, .stCaption {
        color: #475569;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: #FFFFFF;
        border-right: 1px solid #E5EAF2;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding: 1.5rem 1rem;
    }

    [data-testid="stSidebar"] * {
        color: #263B59;
    }

    [data-testid="stSidebar"] h1 {
        color: #173B70 !important;
        font-size: 30px !important;
        font-weight: 800 !important;
        letter-spacing: 1px;
    }

    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
        color: #64748B !important;
    }

    /* Sidebar navigation */
    [data-testid="stSidebar"] div[role="radiogroup"] {
        gap: 7px;
    }

    [data-testid="stSidebar"] div[role="radiogroup"] label {
        background: #F7F9FD;
        border: 1px solid transparent;
        border-radius: 9px;
        padding: 9px 12px;
        transition: all 0.2s ease;
    }

    [data-testid="stSidebar"] div[role="radiogroup"] label:hover {
        background: #EAF2FF;
        border-color: #D7E6FF;
    }

    /* KPI metric cards */
    [data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #E5EAF2;
        border-top: 3px solid #3B82F6;
        border-radius: 13px;
        padding: 18px 20px;
        box-shadow: 0 4px 14px rgba(20, 43, 77, 0.055);
        min-height: 112px;
        transition: all 0.2s ease;
    }

    [data-testid="stMetric"]:hover {
        border-color: #BFDBFE;
        border-top-color: #2563EB;
        box-shadow: 0 7px 20px rgba(37, 99, 235, 0.09);
        transform: translateY(-2px);
    }

    [data-testid="stMetricLabel"] p {
        color: #64748B !important;
        font-weight: 600 !important;
    }

    [data-testid="stMetricLabel"] {
        color: #64748B !important;
        font-size: 13px !important;
        font-weight: 600 !important;
    }

    [data-testid="stMetricValue"] {
        color: #173B70 !important;
        font-size: 28px !important;
        font-weight: 750 !important;
    }

    [data-testid="stMetricDelta"] {
        font-size: 12px !important;
    }

    /* Inputs and filters */
    .stSelectbox > div > div,
    .stMultiSelect > div > div,
    .stTextInput > div > div {
        border-radius: 9px;
        border-color: #DCE4F0;
        background: #FFFFFF;
    }

    /* Buttons */
    .stButton > button,
    .stDownloadButton > button {
        border-radius: 9px;
        border: 1px solid #D7E3F5;
        font-weight: 600;
        transition: all 0.2s ease;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        border-color: #2563EB;
        color: #2563EB;
    }

    /* Tables */
    [data-testid="stDataFrame"] {
        border: 1px solid #E5EAF2;
        border-radius: 12px;
        overflow: hidden;
        background: #FFFFFF;
    }

    /* Dividers and captions */
    hr {
        border-color: #E5EAF2;
        margin-top: 1.5rem;
        margin-bottom: 1.5rem;
    }

    .brand-tagline {
        color: #64748B;
        font-size: 14px;
        margin-top: -10px;
        margin-bottom: 25px;
    }

    .section-caption {
        color: #64748B;
        font-size: 13px;
    }

    /* Alerts and information panels */
    [data-testid="stAlert"] {
        border-radius: 10px;
    }

    /* Responsive spacing */
    @media (max-width: 768px) {
        .block-container {
            padding: 1rem 1rem 2rem;
        }

        [data-testid="stMetric"] {
            padding: 14px;
        }

        [data-testid="stMetricValue"] {
            font-size: 23px !important;
        }
    }
</style>
""", unsafe_allow_html=True)

# ---------------------- DATA LOADING ---------------------

@st.cache_data
def load_csv(folder, filename):
    path = os.path.join(folder, filename)
    if not os.path.exists(path):
        return pd.DataFrame()
    return pd.read_csv(path)


@st.cache_data
def load_all_data():
    data = {}

    data["interns"] = load_csv(
        RAW_DIR, "internlytic_interns.csv"
    )

    data["tasks"] = load_csv(
        RAW_DIR, "internlytic_tasks.csv"
    )

    processed_files = [
        "internlytic_executive_kpi_summary.csv",
        "internlytic_overall_kpi_summary.csv",
        "internlytic_risk_summary.csv",
        "internlytic_intern_risk_analysis.csv",
        "internlytic_high_priority_intervention_list.csv",
        "internlytic_management_intervention_report.csv",
        "internlytic_management_insights.csv",
        "internlytic_management_action_plan.csv",
        "internlytic_consolidated_management_report.csv",
        "internlytic_performance_segmentation.csv",
        "internlytic_track_analysis.csv",
        "internlytic_track_performance_analysis.csv",
        "internlytic_track_risk_analysis.csv",
        "internlytic_track_submission_analysis.csv",
        "internlytic_track_overdue_analysis.csv",
        "internlytic_weekly_performance_analysis.csv",
        "internlytic_task_status_analysis.csv",
        "internlytic_submission_analysis.csv",
        "internlytic_duration_performance_analysis.csv",
        "internlytic_overdue_task_details.csv",
        "internlytic_top_10_interns.csv",
        "internlytic_bottom_10_interns.csv",
        "internlytic_risk_driver_analysis.csv",
        "internlytic_intervention_action_summary.csv"
    ]

    for filename in processed_files:
        key = filename.replace("internlytic_", "").replace(".csv", "")
        data[key] = load_csv(PROCESSED_DIR, filename)

    return data


data = load_all_data()

interns = data["interns"]
tasks = data["tasks"]

if interns.empty or tasks.empty:
    st.error(
        "Raw datasets could not be loaded. "
        "Please verify the NEXORA data/raw folder."
    )
    st.stop()


# ---------------------- BRANDING -------------------------

st.sidebar.markdown("# NEXORA")
st.sidebar.caption("INTERNSHIP INTELLIGENCE PLATFORM")
st.sidebar.markdown("---")

st.sidebar.markdown(
    "**Turning Talent Data Into Intelligent Decisions.**"
)

pages = [
    "Executive Overview",
    "Intern Explorer",
    "Task Intelligence",
    "Risk & Interventions",
    "Management Insights"
]

selected_page = st.sidebar.radio(
    "NAVIGATION",
    pages
)

st.sidebar.markdown("---")
st.sidebar.caption("NEXORA | Analytics & Decision Support")
st.sidebar.caption("Dataset: 300 interns | 2,452 tasks")


# ---------------------- GLOBAL FILTERS -------------------

st.sidebar.subheader("Dashboard Filters")

tracks = sorted(interns["track"].dropna().unique().tolist())

selected_tracks = st.sidebar.multiselect(
    "Internship Tracks",
    tracks,
    default=tracks
)

statuses = sorted(
    interns["internship_status"].dropna().unique().tolist()
)

selected_statuses = st.sidebar.multiselect(
    "Internship Status",
    statuses,
    default=statuses
)

filtered_interns = interns[
    interns["track"].isin(selected_tracks)
    & interns["internship_status"].isin(selected_statuses)
].copy()

filtered_ids = filtered_interns["intern_id"].tolist()

filtered_tasks = tasks[
    tasks["intern_id"].isin(filtered_ids)
].copy()

st.sidebar.caption(
    f"Showing {len(filtered_interns)} of {len(interns)} interns"
)


# ---------------------- HELPER FUNCTIONS -----------------

def section_title(title, description=None):
    st.subheader(title)
    if description:
        st.caption(description)


def show_metric(label, value, delta=None):
    """Render a clean NEXORA KPI card."""
    with st.container(border=True):
        st.metric(
            label=label,
            value=value,
            delta=delta,
            border=False
        )


def style_chart(fig, height=None):
    """Apply consistent NEXORA light-theme styling."""

    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="Arial, sans-serif",
            size=12,
            color="#334155"
        ),
        title=dict(
            font=dict(size=17, color="#173B70"),
            x=0.02,
            xanchor="left"
        ),
        margin=dict(l=25, r=25, t=60, b=35),
        legend=dict(
            bgcolor="rgba(255,255,255,0)",
            font=dict(color="#475569")
        ),
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            bordercolor="#DCE4F0",
            font=dict(color="#172B4D", size=12)
        )
    )

    if height is not None:
        fig.update_layout(height=height)

    fig.update_xaxes(
        showgrid=False,
        zeroline=False,
        linecolor="#E5EAF2",
        tickfont=dict(color="#64748B")
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor="#EDF1F7",
        zeroline=False,
        linecolor="#E5EAF2",
        tickfont=dict(color="#64748B")
    )

    return fig


def make_bar(df, x, y, title, color=None, horizontal=False):
    if df.empty:
        st.info("No data available for this chart.")
        return

    if horizontal:
        fig = px.bar(
            df, x=y, y=x, orientation="h",
            color=color, title=title,
            template="plotly_white"
        )
    else:
        fig = px.bar(
            df, x=x, y=y,
            color=color, title=title,
            template="plotly_white"
        )

    fig.update_layout(
        height=380,
        margin=dict(l=20, r=20, t=55, b=20),
        title_font_size=17
    )

    st.plotly_chart(style_chart(fig), use_container_width=True)


def show_table(df, height=350):
    if df.empty:
        st.info("No records available.")
    else:
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True,
            height=height
        )


# =========================================================
# PAGE 1: EXECUTIVE OVERVIEW
# =========================================================

if selected_page == "Executive Overview":

    st.title("Executive Overview")
    st.markdown(
        '<div class="brand-tagline">'
        'A complete overview of internship performance and operations'
        '</div>',
        unsafe_allow_html=True
    )

    total_interns = len(filtered_interns)
    total_tasks = len(filtered_tasks)

    completed_tasks = (
        filtered_tasks["task_status"] == "Completed"
    ).sum()

    pending_tasks = total_tasks - completed_tasks

    task_completion = (
        completed_tasks / total_tasks * 100
        if total_tasks else 0
    )

    avg_progress = (
        filtered_interns["progress_percentage"].mean()
        if total_interns else 0
    )

    avg_performance = (
        filtered_interns["performance_score"].mean()
        if total_interns else 0
    )

    avg_on_time = (
        filtered_interns["on_time_rate"].mean()
        if total_interns else 0
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        show_metric("Total Interns", f"{total_interns:,}")

    with col2:
        show_metric("Assigned Tasks", f"{total_tasks:,}")

    with col3:
        show_metric("Completed Tasks", f"{completed_tasks:,}")

    col4, col5, col6 = st.columns(3)

    with col4:
        show_metric("Task Completion", f"{task_completion:.1f}%")

    with col5:
        show_metric("Average Progress", f"{avg_progress:.1f}%")

    with col6:
        show_metric("Average Performance", f"{avg_performance:.1f}/100")

    st.markdown("---")

    left, right = st.columns(2)

    with left:
        section_title("Internship Status Distribution")

        status_data = (
            filtered_interns["internship_status"]
            .value_counts()
            .reset_index()
        )
        status_data.columns = ["Status", "Interns"]

        fig = px.pie(
            status_data,
            names="Status",
            values="Interns",
            hole=0.55,
            template="plotly_white"
        )
        fig.update_layout(height=380)
        st.plotly_chart(style_chart(fig), use_container_width=True)

    with right:
        section_title("Task Status Distribution")

        task_data = (
            filtered_tasks["task_status"]
            .value_counts()
            .reset_index()
        )
        task_data.columns = ["Task Status", "Tasks"]

        fig = px.pie(
            task_data,
            names="Task Status",
            values="Tasks",
            hole=0.55,
            template="plotly_white"
        )
        fig.update_layout(height=380)
        st.plotly_chart(style_chart(fig), use_container_width=True)

    st.markdown("---")

    section_title("Track-wise Performance")

    track_data = (
        filtered_interns.groupby("track")
        .agg(
            total_interns=("intern_id", "count"),
            average_performance=("performance_score", "mean"),
            average_progress=("progress_percentage", "mean")
        )
        .reset_index()
        .sort_values("average_performance", ascending=False)
    )

    if not track_data.empty:
        fig = px.bar(
            track_data,
            x="track",
            y="average_performance",
            color="average_performance",
            hover_data=["total_interns", "average_progress"],
            template="plotly_white"
        )
        fig.update_layout(
            height=420,
            xaxis_title="Internship Track",
            yaxis_title="Average Performance",
            xaxis_tickangle=-40
        )
        st.plotly_chart(style_chart(fig), use_container_width=True)

    section_title("Performance Segmentation")

    segmentation = (
        filtered_interns["performance_category"]
        .value_counts()
        .rename_axis("Category")
        .reset_index(name="Interns")
    )

    fig = px.bar(
        segmentation,
        x="Category",
        y="Interns",
        color="Category",
        template="plotly_white"
    )
    fig.update_layout(height=320)
    st.plotly_chart(style_chart(fig), use_container_width=True)


# =========================================================
# PAGE 2: INTERN EXPLORER
# =========================================================

elif selected_page == "Intern Explorer":

    st.title("Intern Explorer")
    st.caption("Explore individual intern profiles and performance.")

    search = st.text_input(
        "Search by intern name or ID",
        placeholder="e.g. Intern_001 or INT-2026-000001"
    )

    profile_data = filtered_interns.copy()

    if search:
        mask = (
            profile_data["intern_name"].astype(str).str.contains(
                search, case=False, na=False
            )
            |
            profile_data["intern_id"].astype(str).str.contains(
                search, case=False, na=False
            )
        )
        profile_data = profile_data[mask]

    category_options = sorted(
        profile_data["performance_category"].dropna().unique()
    )

    selected_categories = st.multiselect(
        "Performance Category",
        category_options,
        default=category_options
    )

    profile_data = profile_data[
        profile_data["performance_category"].isin(selected_categories)
    ]

    st.write(f"**{len(profile_data)} interns found**")

    columns_to_show = [
        "intern_id",
        "intern_name",
        "track",
        "performance_score",
        "progress_percentage",
        "on_time_rate",
        "performance_category",
        "internship_status"
    ]

    show_table(profile_data[columns_to_show], height=420)

    st.markdown("---")
    section_title("Individual Intern Profile")

    if not profile_data.empty:

        selected_id = st.selectbox(
            "Select an intern",
            profile_data["intern_id"].tolist()
        )

        intern = profile_data[
            profile_data["intern_id"] == selected_id
        ].iloc[0]

        intern_tasks = tasks[
            tasks["intern_id"] == selected_id
        ].copy()

        st.subheader(str(intern["intern_name"]))

        st.caption(
            f'{intern["intern_id"]} | {intern["track"]}'
        )

        c1, c2, c3, c4 = st.columns(4)

        show_metric(
            "Performance",
            f'{intern["performance_score"]:.1f}/100'
        )

        show_metric(
            "Progress",
            f'{intern["progress_percentage"]:.1f}%'
        )

        show_metric(
            "Completed Tasks",
            f'{intern["completed_tasks"]}/{intern["assigned_tasks"]}'
        )

        show_metric(
            "On-time Rate",
            f'{intern["on_time_rate"]:.1f}%'
        )

        st.write("**Internship Details**")

        details = {
            "Track": intern["track"],
            "Duration": intern["internship_duration"],
            "Mode": intern["internship_mode"],
            "Joining Date": intern["joining_date"],
            "Internship Status": intern["internship_status"],
            "Performance Category": intern["performance_category"]
        }

        detail_df = pd.DataFrame(
            list(details.items()),
            columns=["Attribute", "Value"]
        )

        show_table(detail_df, height=250)

        st.write("**Task History**")
        show_table(intern_tasks, height=300)

    else:
        st.info("No intern matches the selected filters.")


# =========================================================
# PAGE 3: TASK INTELLIGENCE
# =========================================================

elif selected_page == "Task Intelligence":

    st.title("Task Intelligence")
    st.caption("Monitor assignments, completion and submission behaviour.")

    total = len(filtered_tasks)

    completed = (
        filtered_tasks["task_status"] == "Completed"
    ).sum()

    in_progress = (
        filtered_tasks["task_status"] == "In Progress"
    ).sum()

    not_started = (
        filtered_tasks["task_status"] == "Not Started"
    ).sum()

    on_time = (
        filtered_tasks["submission_status"] == "On Time"
    ).sum()

    late = (
        filtered_tasks["submission_status"] == "Late"
    ).sum()

    pending = (
        filtered_tasks["submission_status"] == "Pending"
    ).sum()

    c1, c2, c3 = st.columns(3)

    show_metric("Total Tasks", f"{total:,}")
    show_metric("Completed", f"{completed:,}")
    show_metric(
        "Completion Rate",
        f"{completed / total * 100:.1f}%" if total else "0%"
    )

    c4, c5, c6 = st.columns(3)

    show_metric("On Time", f"{on_time:,}")
    show_metric("Late", f"{late:,}")
    show_metric("Pending Submissions", f"{pending:,}")

    st.markdown("---")

    left, right = st.columns(2)

    with left:
        section_title("Task Status")

        task_status = (
            filtered_tasks["task_status"]
            .value_counts()
            .reset_index()
        )
        task_status.columns = ["Status", "Tasks"]

        fig = px.pie(
            task_status,
            names="Status",
            values="Tasks",
            hole=0.5,
            template="plotly_white"
        )
        st.plotly_chart(style_chart(fig), use_container_width=True)

    with right:
        section_title("Submission Status")

        submission = (
            filtered_tasks["submission_status"]
            .value_counts()
            .reset_index()
        )
        submission.columns = ["Status", "Tasks"]

        fig = px.bar(
            submission,
            x="Status",
            y="Tasks",
            color="Status",
            template="plotly_white"
        )
        st.plotly_chart(style_chart(fig), use_container_width=True)

    st.markdown("---")

    section_title("Weekly Task Performance")

    weekly = data["weekly_performance"]

    if not weekly.empty:
        fig = px.line(
            weekly,
            x="week_number",
            y=["completion_rate", "pending_rate"],
            markers=True,
            template="plotly_white",
            labels={
                "week_number": "Week",
                "value": "Percentage",
                "variable": "Metric"
            }
        )
        fig.update_layout(height=400)
        st.plotly_chart(style_chart(fig), use_container_width=True)

        show_table(weekly)

    st.markdown("---")

    section_title("Task Records")

    task_search = st.text_input(
        "Search task name or intern ID",
        key="task_search"
    )

    task_view = filtered_tasks.copy()

    if task_search:
        task_view = task_view[
            task_view["task_name"].astype(str).str.contains(
                task_search, case=False, na=False
            )
            |
            task_view["intern_id"].astype(str).str.contains(
                task_search, case=False, na=False
            )
        ]

    show_table(task_view, height=450)

    st.download_button(
        "Download Filtered Tasks CSV",
        data=task_view.to_csv(index=False).encode("utf-8"),
        file_name="nexora_filtered_tasks.csv",
        mime="text/csv"
    )


# =========================================================
# PAGE 4: RISK & INTERVENTIONS
# =========================================================

elif selected_page == "Risk & Interventions":

    st.title("Risk & Interventions")
    st.caption(
        "Identify interns requiring attention and review "
        "recommended management actions."
    )

    risk_data = data["intern_risk_analysis"]

    if not risk_data.empty:

        risk_filtered = risk_data[
            risk_data["intern_id"].isin(filtered_ids)
        ].copy()

        risk_counts = (
            risk_filtered["risk_level"]
            .value_counts()
            .reindex(["High", "Medium", "Low"], fill_value=0)
        )

        c1, c2, c3 = st.columns(3)

        show_metric("High Risk", int(risk_counts["High"]))
        show_metric("Medium Risk", int(risk_counts["Medium"]))
        show_metric("Low Risk", int(risk_counts["Low"]))

        st.markdown("---")

        left, right = st.columns(2)

        with left:
            section_title("Risk Distribution")

            risk_plot = risk_counts.rename_axis(
                "Risk Level"
            ).reset_index(name="Interns")

            fig = px.pie(
                risk_plot,
                names="Risk Level",
                values="Interns",
                hole=0.5,
                template="plotly_white"
            )
            st.plotly_chart(style_chart(fig), use_container_width=True)

        with right:
            section_title("Risk Drivers")

            drivers = data["risk_driver_analysis"]

            if not drivers.empty:
                fig = px.bar(
                    drivers,
                    x="total_interns",
                    y="risk_reason",
                    orientation="h",
                    template="plotly_white"
                )
                fig.update_layout(height=380)
                st.plotly_chart(style_chart(fig), use_container_width=True)

        st.markdown("---")

        section_title("High-Priority Intervention List")

        interventions = data["management_intervention_report"]

        if not interventions.empty:
            interventions = interventions[
                interventions["intern_id"].isin(filtered_ids)
            ].copy()

            show_table(interventions, height=420)

            st.download_button(
                "Download Intervention List",
                data=interventions.to_csv(
                    index=False
                ).encode("utf-8"),
                file_name="nexora_intervention_list.csv",
                mime="text/csv"
            )

        st.markdown("---")

        section_title("Track-wise Risk Analysis")

        track_risk = data["track_risk_analysis"]

        if not track_risk.empty:
            track_risk_filtered = track_risk[
                track_risk["track"].isin(selected_tracks)
            ]

            fig = px.bar(
                track_risk_filtered,
                x="track",
                y=["High Risk", "Medium Risk", "Low Risk"],
                barmode="stack",
                template="plotly_white"
            )
            fig.update_layout(
                height=420,
                xaxis_tickangle=-40
            )
            st.plotly_chart(style_chart(fig), use_container_width=True)

    else:
        st.warning("Risk analysis report is unavailable.")

    st.info(
        "Note: Current risk levels are rule-based classifications, "
        "not outputs from a validated predictive machine-learning model."
    )


# =========================================================
# PAGE 5: MANAGEMENT INSIGHTS
# =========================================================

elif selected_page == "Management Insights":

    st.title("Management Insights")
    st.caption(
        "Translate internship analytics into practical decisions."
    )

    st.markdown("---")

    section_title("Key Management Insights")

    insights = data["management_insights"]

    if not insights.empty:
        for _, row in insights.iterrows():
            with st.container(border=True):
                st.markdown(f"### {row['Area']}")
                st.markdown("**Key Finding**")
                st.write(row["Key Finding"])
                st.caption(
                    f"Recommended Action: {row['Recommended Action']}"
                )
    else:
        st.info("Management insights report is unavailable.")

    st.markdown("---")

    section_title("Management Action Plan")

    action_plan = data["management_action_plan"]
    show_table(action_plan, height=350)

    st.markdown("---")

    section_title("Consolidated Management Report")

    consolidated = data["consolidated_management_report"]
    show_table(consolidated, height=350)

    st.markdown("---")

    section_title("Intervention Action Summary")

    action_summary = data["intervention_action_summary"]

    if not action_summary.empty:
        fig = px.bar(
            action_summary,
            x="recommended_action",
            y="total_interns",
            color="total_interns",
            template="plotly_white"
        )
        fig.update_layout(
            height=420,
            xaxis_tickangle=-25,
            xaxis_title="Recommended Management Action",
            yaxis_title="Number of Interns",
            showlegend=False
        )
        st.plotly_chart(style_chart(fig), use_container_width=True)


# ---------------------- FOOTER ---------------------------

st.markdown("---")

st.markdown(
    "<div style='text-align:center;color:#64748B;font-size:12px;'>"
    "NEXORA | Internship Intelligence Platform<br>"
    "Turning Talent Data Into Intelligent Decisions."
    "</div>",
    unsafe_allow_html=True
)
