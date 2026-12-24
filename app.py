import html

import altair as alt
import pandas as pd
import streamlit as st

from workflows.graph import run_cfo


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="AI CFO | Financial Management System",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="auto",
)


# ============================================================
# SESSION STATE
# ============================================================

if "active_view" not in st.session_state:
    st.session_state.active_view = "Overview"

if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None

if "analysis_question" not in st.session_state:
    st.session_state.analysis_question = ""

if "last_error" not in st.session_state:
    st.session_state.last_error = None


# ============================================================
# GLOBAL CSS
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600;700;800&display=swap');
:root{--ink:#101828;--muted:#667085;--line:#e6e8ef;--bg:#f7f6fc;--accent:#6d4aff;--soft:#f0ecff;}
.stApp{background:var(--bg);color:var(--ink);}
.stApp :is(h1,h2,h3,h4,p,li,label,button,input,textarea,table,div){font-family:'Schibsted Grotesk',sans-serif;}
#MainMenu,footer,[data-testid="stDecoration"]{visibility:hidden;}
header[data-testid="stHeader"]{background:transparent;}
.block-container{max-width:1160px;padding-top:3rem;}
[data-testid="stSidebar"]{background:#fff;border-right:1px solid var(--line);}
[data-testid="stSidebar"] .stButton>button{justify-content:flex-start;background:transparent;border:0;color:var(--muted);padding-left:12px;}
[data-testid="stSidebar"] .stButton>button>div{justify-content:flex-start;}
[data-testid="stSidebar"] .stButton>button:hover{background:var(--bg);color:var(--ink);}
[data-testid="stSidebar"] .stButton>button[kind="primary"]{background:var(--soft);color:var(--accent);}
.cfo-brand{font-size:24px;font-weight:800;letter-spacing:-.5px;color:var(--ink);}
.cfo-subtitle{font-size:12px;color:var(--muted);margin-bottom:22px;}
.stButton>button,.stDownloadButton>button{border-radius:10px;font-weight:600;min-height:42px;}
.stMain .stButton>button[kind="primary"]{background:var(--accent);border-color:var(--accent);color:#fff;}
.stMain .stButton>button[kind="secondary"]{background:#fff;border:1px solid var(--line);color:var(--ink);}
.stMain .stButton>button[kind="secondary"]:hover{border-color:var(--accent);color:var(--accent);}
.stButton>button:focus-visible{outline:2px solid var(--accent);outline-offset:2px;}
[data-testid="stVerticalBlockBorderWrapper"]{background:#fff;border-radius:16px;border-color:var(--line);}
.stTextArea textarea{background:var(--bg);color:var(--ink);font-size:15px;}
.page-title{font-size:38px;font-weight:800;letter-spacing:-1.2px;line-height:1.15;}
.page-description{color:var(--muted);font-size:15px;margin:4px 0 22px;}
.section-title{font-size:18px;font-weight:700;margin:26px 0 2px;}
.section-description{color:var(--muted);font-size:13px;margin-bottom:10px;}
.action-title{font-size:16px;font-weight:700;}
.action-text{color:var(--muted);font-size:13px;line-height:1.5;height:42px;overflow:hidden;}
.ledger{display:flex;flex-wrap:wrap;gap:12px;margin:8px 0 12px;}
.cell{flex:1 1 180px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px 20px;}
.kpi-label{color:var(--muted);font-size:13px;}
.kpi-value{font-size:30px;font-weight:700;letter-spacing:-.8px;font-variant-numeric:tabular-nums;word-break:break-word;}
.kpi-sub{color:var(--muted);font-size:11px;}
.finding,.insight-card{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 18px;margin-bottom:8px;font-size:14px;line-height:1.7;}
.badge{display:inline-block;border-radius:999px;padding:4px 12px;font-size:12px;font-weight:600;margin:0 6px 6px 0;background:#f2f4f7;color:var(--muted);}
.badge-green{background:#e7f7ef;color:#067647;}
.badge-purple,.badge-blue{background:var(--soft);color:var(--accent);}
.badge-orange{background:#fff4e5;color:#93540a;}
.card,.system-card,.workflow-card,.empty-card{background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px;margin-bottom:10px;}
.system-name,.workflow-name,.empty-title{font-weight:700;margin-bottom:5px;}
.system-text{font-size:13px;color:var(--muted);min-height:40px;}
.empty-card{text-align:center;color:var(--muted);border-style:dashed;background:transparent;padding:36px;}
.context-question{font-size:14px;color:var(--muted);background:var(--soft);border-radius:12px;padding:12px 16px;margin:16px 0 10px;}
.cfo-table-wrapper{background:#fff;border:1px solid var(--line);border-radius:14px;overflow:auto;max-height:420px;margin-bottom:12px;}
.cfo-table{width:100%;border-collapse:collapse;font-size:13px;font-variant-numeric:tabular-nums;}
.cfo-table th{position:sticky;top:0;background:#fafbfc;color:var(--muted);text-align:left!important;padding:11px 16px;border:0;}
.cfo-table td{padding:10px 16px;border:0;border-top:1px solid var(--line);white-space:nowrap;}
.stTabs [data-baseweb="tab"]{font-weight:600;padding:8px 14px;}
.stTabs [aria-selected="true"]{color:var(--accent);}
.footer{text-align:center;color:var(--muted);font-size:11px;padding-top:28px;}
[data-testid="stTextArea"] [data-baseweb="textarea"]{border:1px solid var(--line);border-radius:12px;background:var(--bg);}
[data-testid="stTextArea"] [data-baseweb="textarea"]:focus-within{border-color:var(--accent);box-shadow:0 0 0 3px var(--soft);}
[data-testid="stTextArea"] [data-baseweb="base-input"],.stTextArea textarea{border:0;background:transparent;}
.stButton>button{transition:background-color .15s,border-color .15s,color .15s,box-shadow .15s;}
.stMain .stButton>button:hover{box-shadow:0 4px 12px rgba(16,24,40,.08);}
.stMain .stButton>button[kind="primary"]:hover{background:#5635e0;color:#fff;}
@media (max-width:1100px) and (min-width:641px){
 [data-testid="stHorizontalBlock"]{flex-wrap:wrap;}
 [data-testid="stHorizontalBlock"]>[data-testid="stColumn"]{flex:1 1 calc(50% - 1rem);min-width:calc(50% - 1rem);}
}
@media (max-width:640px){
 .page-title{font-size:28px;}
 .kpi-value{font-size:24px;}
 .cell{flex-basis:140px;padding:14px;}
 .action-text{height:auto;}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important;}}
[data-testid="stSidebar"]{background:#17143a;border:0;}
[data-testid="stSidebar"] .cfo-brand{color:#fff;}
[data-testid="stSidebar"] .cfo-subtitle{color:#a9a5d0;}
[data-testid="stSidebar"] .stButton>button{color:#c9c6e8;}
[data-testid="stSidebar"] .stButton>button:hover{background:#27235a;color:#fff;}
[data-testid="stSidebar"] .stButton>button[kind="primary"]{background:#6d4aff;color:#fff;}
[data-testid="stSidebar"] hr{border-color:#322e66;}
[data-testid="stSidebar"] [data-testid="stIconMaterial"]{color:inherit;}
.action-title::before{content:"";display:block;width:34px;height:5px;border-radius:9px;background:var(--tone,#6d4aff);margin-bottom:12px;}
[data-testid="stColumn"]:nth-of-type(1){--tone:#0ea5a4;}
[data-testid="stColumn"]:nth-of-type(2){--tone:#f9635c;}
[data-testid="stColumn"]:nth-of-type(3){--tone:#f59e0b;}
[data-testid="stColumn"]:nth-of-type(4){--tone:#6d4aff;}
.cell{border-top:3px solid #6d4aff;}
.cell:nth-child(4n+2){border-top-color:#0ea5a4;}
.cell:nth-child(4n+3){border-top-color:#f59e0b;}
.cell:nth-child(4n+4){border-top-color:#f9635c;}
</style>
""", unsafe_allow_html=True)


# ============================================================
# GENERAL HELPERS
# ============================================================

def safe_number(value, default=None):
    try:
        if value is None:
            return default

        number = float(value)

        if pd.isna(number):
            return default

        return number

    except (TypeError, ValueError):
        return default


def format_number(value, decimals=2):
    number = safe_number(value)

    if number is None:
        return "—"

    if decimals:
        return f"{number:,.{decimals}f}"

    return f"{number:,.0f}"


def compact_number(value):
    number = safe_number(value)

    if number is None:
        return "—"

    absolute = abs(number)

    if absolute >= 1_000_000_000_000:
        return f"{number / 1_000_000_000_000:.2f}T"

    if absolute >= 1_000_000_000:
        return f"{number / 1_000_000_000:.2f}B"

    if absolute >= 1_000_000:
        return f"{number / 1_000_000:.2f}M"

    if absolute >= 1_000:
        return f"{number / 1_000:.2f}K"

    return f"{number:,.0f}"


def safe_text(value):
    return html.escape(str(value)) if value is not None else ""


# ============================================================
# RESULT ACCESS
# ============================================================

def result_dict(result, key):
    if not isinstance(result, dict):
        return {}

    value = result.get(key)

    return value if isinstance(value, dict) else {}


def get_sql_result(result):
    return result_dict(result, "sql_result")


def get_risk_result(result):
    return result_dict(result, "risk_result")


def get_forecast_result(result):
    return result_dict(result, "forecast_result")


def get_validation(result):
    if not isinstance(result, dict):
        return {}

    # Current LangGraph state uses "validation".
    value = result.get("validation")

    if isinstance(value, dict):
        return value

    # Backward compatibility.
    value = result.get("validation_result")

    if isinstance(value, dict):
        return value

    if isinstance(value, bool):
        return {"valid": value}

    return {}


def normalize_report(report):
    if report is None:
        return ""

    if isinstance(report, str):
        return report.strip()

    if isinstance(report, dict):
        for key in [
            "report",
            "content",
            "text",
            "message",
            "insight",
        ]:
            value = report.get(key)

            if value:
                return str(value).strip()

    return str(report).strip()


def get_report(result):
    if not isinstance(result, dict):
        return ""

    for key in [
        "report",
        "final_report",
        "management_report",
    ]:
        value = result.get(key)

        if value:
            return normalize_report(value)

    return ""


def get_insight(result):
    if not isinstance(result, dict):
        return ""

    for key in [
        "insight",
        "final_insight",
        "insight_result",
        "business_insight",
        "business_insights",
    ]:
        value = result.get(key)

        if value:
            return normalize_report(value)

    return ""


# ============================================================
# AGENT STATE
# ============================================================

def normalize_agent_name(agent_name):
    if agent_name is None:
        return ""

    name = str(agent_name).strip().upper()

    aliases = {
        "SQL_AGENT": "SQL",
        "SQL": "SQL",

        "RISK_AGENT": "RISK",
        "RISK": "RISK",

        "FORECAST_AGENT": "FORECAST",
        "FORECAST": "FORECAST",

        "INSIGHT_AGENT": "INSIGHT",
        "INSIGHT": "INSIGHT",

        "REPORT_AGENT": "REPORT",
        "REPORT": "REPORT",

        "REPORT_VALIDATOR": "VALIDATOR",
        "REPORT VALIDATOR": "VALIDATOR",
        "VALIDATOR": "VALIDATOR",
    }

    return aliases.get(name, name)


def normalize_agent_list(agents):
    if isinstance(agents, str):
        agents = agents.split(",")

    if not isinstance(agents, list):
        return []

    normalized = []

    for agent in agents:
        name = normalize_agent_name(agent)

        if name and name not in normalized:
            normalized.append(name)

    return normalized


def get_selected_agents(result):
    """
    Read Supervisor routing information.

    The current graph stores the Supervisor output
    in the "next_agent" state field.
    """

    if not isinstance(result, dict):
        return []

    next_agent = result.get("next_agent", "")

    return normalize_agent_list(next_agent)


def get_executed_agents(result):
    """
    Infer executed agents from the current CFOState.

    This keeps the UI compatible with the current graph
    without requiring extra execution-tracking fields.
    """

    if not isinstance(result, dict):
        return []

    executed = []

    if result.get("sql_result"):
        executed.append("SQL")

    if result.get("risk_result"):
        executed.append("RISK")

    if result.get("forecast_result"):
        executed.append("FORECAST")

    if result.get("insight"):
        executed.append("INSIGHT")

    if result.get("report"):
        executed.append("REPORT")

    if result.get("validation"):
        executed.append("VALIDATOR")

    return executed


def agent_executed(result, agent):
    return normalize_agent_name(agent) in get_executed_agents(result)


def agent_selected(result, agent):
    return normalize_agent_name(agent) in get_selected_agents(result)


def agent_state(result, agent):
    agent = normalize_agent_name(agent)

    if agent_executed(result, agent):
        return "Completed"

    if agent_selected(result, agent):
        return "Selected"

    return "Not used"


# ============================================================
# SQL METRICS
# ============================================================

def normalize_column_name(column):
    return (
        str(column)
        .strip()
        .lower()
        .replace(" ", "_")
        .replace("-", "_")
    )


def find_metric(columns, aliases):
    normalized_columns = {
        normalize_column_name(column): column
        for column in columns
    }

    for alias in aliases:
        normalized_alias = normalize_column_name(alias)

        if normalized_alias in normalized_columns:
            return normalized_columns[normalized_alias]

    return None


def extract_financial_metrics(result):
    sql_result = get_sql_result(result)

    if not sql_result:
        return {}

    columns = sql_result.get("columns", [])
    rows = sql_result.get("rows", [])

    if not isinstance(columns, list) or not columns:
        return {}

    if not isinstance(rows, list) or not rows:
        return {}

    first_row = rows[0]

    if not isinstance(first_row, (list, tuple)):
        return {}

    raw_metrics = dict(zip(columns, first_row))

    aliases = {
        "transactions": [
            "transaction_count",
            "total_transactions",
            "transactions",
        ],
        "received": [
            "total_amount_received",
            "total_received",
            "received_amount",
            "money_received",
        ],
        "paid": [
            "total_amount_paid",
            "total_paid",
            "paid_amount",
            "money_paid",
        ],
        "average": [
            "average_transaction_amount",
            "avg_transaction_amount",
            "average_amount",
            "avg_amount",
        ],
        "laundering": [
            "laundering_transaction_count",
            "laundering_count",
            "total_laundering",
            "laundering_transactions",
            "laundering_tagged",
        ],
    }

    metrics = {}

    for metric_name, metric_aliases in aliases.items():
        key = find_metric(columns, metric_aliases)

        metrics[metric_name] = (
            safe_number(raw_metrics.get(key))
            if key
            else None
        )

    return metrics


# ============================================================
# RISK / FORECAST METRICS
# ============================================================

def extract_risk_metrics(result):
    risk = get_risk_result(result)

    return {
        "threshold": risk.get("amount_threshold"),
        "frequency_threshold": risk.get("frequency_threshold"),
        "high_value": risk.get("high_value_transactions"),
        "high_value_laundering": risk.get(
            "high_value_laundering"
        ),
        "rate": risk.get(
            "high_value_laundering_rate"
        ),
        "high_frequency_accounts": risk.get(
            "high_frequency_accounts"
        ),
        "transactions_from_frequency": risk.get(
            "transactions_from_high_frequency_accounts"
        ),
        "top_accounts": risk.get(
            "top_high_frequency_accounts",
            [],
        ),
    }


def extract_forecast_metrics(result):
    forecast = get_forecast_result(result)

    return {
        "model": forecast.get("selected_model")
        or forecast.get("method"),

        "forecast": forecast.get(
            "forecast_next_day_transactions"
        ),

        "mae": forecast.get(
            "backtest_mae"
        ),

        "observations": forecast.get(
            "backtest_test_observations"
        ),

        "baseline_method": forecast.get(
            "baseline_method"
        ),

        "baseline_mae": forecast.get(
            "baseline_mae"
        ),

        "improvement": forecast.get(
            "improvement_vs_baseline"
        ),

        "recent_3_day_average": forecast.get(
            "recent_3_day_average"
        ),

        "recent_7_day_average": forecast.get(
            "recent_7_day_average"
        ),

        "last_day_change_percentage": forecast.get(
            "last_day_change_percentage"
        ),

        "data_quality_status": forecast.get(
            "data_quality_status"
        ),

        "forecast_warning": forecast.get(
            "forecast_warning"
        ),

        "data_quality_conditions": forecast.get(
            "data_quality_conditions",
            [],
        ),

        "candidate_models": forecast.get(
            "candidate_models",
            [],
        ),

        "historical_days": forecast.get(
            "historical_days",
            [],
        ),
    }


# ============================================================
# RENDER HELPERS
# ============================================================

def render_section(title, description=None):
    st.markdown(
        f'<div class="section-title">{safe_text(title)}</div>',
        unsafe_allow_html=True,
    )

    if description:
        st.markdown(
            f'<div class="section-description">'
            f'{safe_text(description)}'
            f'</div>',
            unsafe_allow_html=True,
        )


def render_kpis(items):
    cells = "".join(
        '<div class="cell">'
        f'<div class="kpi-label">{safe_text(label)}</div>'
        f'<div class="kpi-value">{safe_text(value)}</div></div>'
        for label, value in items
    )
    st.markdown(f'<div class="ledger">{cells}</div>', unsafe_allow_html=True)


def go_to(view):
    st.session_state.active_view = view


def render_empty(title, message):
    st.markdown(
        '<div class="empty-card">'
        f'<div class="empty-title">{safe_text(title)}</div>'
        f'{safe_text(message)}'
        '</div>',
        unsafe_allow_html=True,
    )
    if st.session_state.active_view != "Overview":
        st.button("Go to Overview", key="empty_go", type="primary",
                  on_click=go_to, args=("Overview",))


def render_dataframe(dataframe):
    if dataframe is None or dataframe.empty:
        return

    display_df = dataframe.copy()

    html_table = display_df.to_html(
        index=False,
        escape=True,
        classes="cfo-table",
        border=0,
    )

    st.markdown(
        f'<div class="cfo-table-wrapper">'
        f'{html_table}'
        f'</div>',
        unsafe_allow_html=True,
    )


# ============================================================
# ANALYSIS CONTEXT
# ============================================================

def render_analysis_context(result):
    if not isinstance(result, dict):
        return

    question = (
        result.get("question")
        or result.get("user_question")
        or ""
    )

    selected = get_selected_agents(result)
    executed = get_executed_agents(result)

    if question:
        st.markdown(
            '<div class="context-question">'
            '<strong>Analysis Query</strong><br>'
            f'{safe_text(question)}'
            '</div>',
            unsafe_allow_html=True,
        )

    if selected:
        render_section(
            "Agent Selection",
            "Agents selected by the Supervisor for this analysis.",
        )

        badges = []

        for agent in selected:
            completed = agent in executed

            badge_class = (
                "badge-green"
                if completed
                else "badge-blue"
            )

            state = (
                "Completed"
                if completed
                else "Selected"
            )

            badges.append(
                f'<span class="badge {badge_class}">'
                f'{safe_text(agent)} · {state}'
                '</span>'
            )

        st.markdown(
            "".join(badges),
            unsafe_allow_html=True,
        )


# ============================================================
# FINANCIAL OVERVIEW
# ============================================================

def render_financial_overview(result):
    metrics = extract_financial_metrics(result)

    if not metrics:
        render_empty(
            "Financial overview unavailable",
            "No structured financial summary was returned by the SQL Agent.",
        )
        return

    render_section(
        "Financial Overview",
        "Core financial activity calculated from the underlying transaction database.",
    )

    render_kpis([
        ('Transactions', format_number(metrics.get('transactions'), 0)),
        ('Money Received', compact_number(metrics.get('received'))),
        ('Money Paid', compact_number(metrics.get('paid'))),
        ('Average Transaction', compact_number(metrics.get('average'))),
        ('Laundering Tagged', format_number(metrics.get('laundering'), 0)),
    ])

# ============================================================
# KEY FINDINGS
# ============================================================

def render_key_findings(result):
    executed = set(
        get_executed_agents(result)
    )

    findings = []

    if "RISK" in executed:
        risk = extract_risk_metrics(result)

        high_value = safe_number(
            risk.get("high_value")
        )

        high_value_laundering = safe_number(
            risk.get("high_value_laundering")
        )

        rate = safe_number(
            risk.get("rate")
        )

        if high_value is not None:
            findings.append(
                f"{format_number(high_value, 0)} "
                "high-value transactions were identified "
                "using the analytical amount threshold."
            )

        if high_value_laundering is not None:
            findings.append(
                f"{format_number(high_value_laundering, 0)} "
                "high-value transactions were "
                "laundering-tagged."
            )

        if rate is not None:
            findings.append(
                "The laundering-tagged rate within the "
                f"high-value group is {rate:.2f}%."
            )

    if "FORECAST" in executed:
        forecast = extract_forecast_metrics(result)

        forecast_value = safe_number(
            forecast.get("forecast")
        )

        if forecast_value is not None:
            findings.append(
                "The selected forecasting method estimates "
                f"{format_number(forecast_value, 0)} "
                "transactions for the next observation."
            )

    if not findings:
        return

    render_section(
        "Key Findings",
        "Important observations extracted from the agents that were executed.",
    )

    for finding in findings:
        st.markdown(
            f'<div class="finding">'
            f'{safe_text(finding)}'
            f'</div>',
            unsafe_allow_html=True,
        )


# ============================================================
# INSIGHTS
# ============================================================

def render_insight(result):
    insight = get_insight(result)

    if not insight:
        return

    render_section(
        "AI Insights",
        "Business observations produced by the Insight Agent.",
    )

    safe_insight = safe_text(
        insight
    ).replace("\n", "<br>")

    st.markdown(
        '<div class="insight-card">'
        f'{safe_insight}'
        '</div>',
        unsafe_allow_html=True,
    )


# ============================================================
# RISK VIEW
# ============================================================

def render_risk_summary(result):
    risk = extract_risk_metrics(result)

    values = [
        risk.get(key)
        for key in [
            "threshold",
            "frequency_threshold",
            "high_value",
            "high_value_laundering",
            "rate",
            "high_frequency_accounts",
            "transactions_from_frequency",
        ]
    ]

    if not any(
        value is not None
        for value in values
    ):
        render_empty(
            "Risk analysis unavailable",
            "No risk indicators were returned for this analysis.",
        )
        return

    render_section(
        "Risk & Anomaly Analysis",
        "Analytical indicators derived from transaction amount and account-frequency patterns.",
    )

    rate = safe_number(risk.get('rate'))
    render_kpis([
        ('High-Value Transactions', format_number(risk.get('high_value'), 0)),
        ('High-Value Laundering', format_number(risk.get('high_value_laundering'), 0)),
        ('High-Value Laundering Rate', f'{rate:.2f}%' if rate is not None else '—'),
        ('High-Frequency Accounts', format_number(risk.get('high_frequency_accounts'), 0)),
    ])

    render_kpis([
        ('Amount Threshold', format_number(risk.get('threshold'), 2)),
        ('Frequency Threshold', format_number(risk.get('frequency_threshold'), 0)),
        ('Transactions From High-Frequency Accounts', format_number(risk.get('transactions_from_frequency'), 0)),
    ])

    st.info(
        "Risk indicators are analytical signals and do not "
        "establish fraud or financial crime."
    )

    top_accounts = risk.get(
        "top_accounts"
    )

    if (
        not isinstance(
            top_accounts,
            list,
        )
        or not top_accounts
    ):
        return

    render_section(
        "Top High-Frequency Accounts",
        "Accounts with the highest transaction activity among the identified high-frequency group.",
    )

    rows = []

    for account in top_accounts:
        if (
            not isinstance(
                account,
                (list, tuple),
            )
            or len(account) < 4
        ):
            continue

        transactions = safe_number(
            account[1]
        )

        laundering = safe_number(
            account[2]
        )

        laundering_rate = safe_number(
            account[3]
        )

        rows.append(
            {
                "Account": str(
                    account[0]
                ),
                "Transactions": (
                    f"{transactions:,.0f}"
                    if transactions is not None
                    else "—"
                ),
                "Laundering Tagged": (
                    f"{laundering:,.0f}"
                    if laundering is not None
                    else "—"
                ),
                "Laundering Rate": (
                    f"{laundering_rate:.2f}%"
                    if laundering_rate is not None
                    else "—"
                ),
            }
        )

    if rows:
        render_dataframe(
            pd.DataFrame(rows)
        )


# ============================================================
# FORECAST VIEW
# ============================================================

def build_historical_dataframe(
    historical_days
):
    rows = []

    if not isinstance(
        historical_days,
        list,
    ):
        return pd.DataFrame()

    for item in historical_days:
        date_value = None
        count_value = None

        if isinstance(item, dict):
            date_value = (
                item.get("date")
                or item.get("day")
                or item.get("timestamp")
            )

            count_value = item.get(
                "transactions"
            )

            if count_value is None:
                count_value = item.get(
                    "transaction_count"
                )

            if count_value is None:
                count_value = item.get(
                    "count"
                )

        elif (
            isinstance(
                item,
                (list, tuple),
            )
            and len(item) >= 2
        ):
            date_value = item[0]
            count_value = item[1]

        numeric_count = safe_number(
            count_value
        )

        if (
            date_value is not None
            and numeric_count is not None
        ):
            parsed_date = pd.to_datetime(
                date_value,
                errors="coerce",
            )

            if pd.notna(parsed_date):
                rows.append(
                    {
                        "Date": parsed_date,
                        "Transactions": numeric_count,
                    }
                )

    if not rows:
        return pd.DataFrame()

    dataframe = pd.DataFrame(rows)

    return (
        dataframe
        .drop_duplicates(
            subset=["Date"]
        )
        .sort_values("Date")
        .reset_index(drop=True)
    )


def render_forecast(result):
    forecast = extract_forecast_metrics(
        result
    )

    values = [
        value
        for key, value in forecast.items()
        if key not in [
            "candidate_models",
            "historical_days",
        ]
    ]

    if not any(
        value is not None
        for value in values
    ):
        render_empty(
            "Forecast unavailable",
            "No forecasting result was returned for this analysis.",
        )
        return

    render_section(
        "Forecast",
        "Transaction-count forecasting based on historical daily observations.",
    )

    render_kpis([
        ('Selected Model', str(forecast.get('model') or '—')),
        ('Next-Day Transactions', format_number(forecast.get('forecast'), 0)),
        ('Backtesting MAE', format_number(forecast.get('mae'), 2)),
        ('Backtesting Observations', format_number(forecast.get('observations'), 0)),
    ])

    st.info(
        "The forecast is a statistical estimate based on "
        "historical transaction observations and is not "
        "a guaranteed future value."
    )

    forecast_warning = forecast.get(
        "forecast_warning"
    )

    data_quality_status = forecast.get(
        "data_quality_status"
    )

    if forecast_warning:
        if (
            str(
                data_quality_status
                or ""
            ).upper()
            == "WARNING"
        ):
            st.warning(
                str(forecast_warning)
            )
        else:
            st.caption(
                str(forecast_warning)
            )

    conditions = forecast.get(
        "data_quality_conditions",
        [],
    )

    if (
        isinstance(
            conditions,
            list,
        )
        and conditions
    ):
        render_section(
            "Forecast Data Quality",
            "Conditions reported by the Forecast Agent for the available history.",
        )

        for condition in conditions:
            st.markdown(
                f'<div class="finding">'
                f'{safe_text(condition)}'
                f'</div>',
                unsafe_allow_html=True,
            )

    baseline_method = forecast.get(
        "baseline_method"
    )

    baseline_mae = safe_number(
        forecast.get(
            "baseline_mae"
        )
    )

    improvement = safe_number(
        forecast.get(
            "improvement"
        )
    )

    if (
        baseline_method
        and baseline_mae is not None
    ):
        text = (
            f"Primary baseline: {baseline_method} "
            f"with MAE {baseline_mae:,.2f}"
        )

        if improvement is not None:
            text += (
                f" · MAE difference versus baseline: "
                f"{improvement:.2f}%"
            )

        st.caption(
            text + "."
        )

    recent_3 = safe_number(
        forecast.get(
            "recent_3_day_average"
        )
    )

    recent_7 = safe_number(
        forecast.get(
            "recent_7_day_average"
        )
    )

    last_change = safe_number(
        forecast.get(
            "last_day_change_percentage"
        )
    )

    if any(
        value is not None
        for value in [
            recent_3,
            recent_7,
            last_change,
        ]
    ):
        render_kpis([
            ('Recent 3-Day Average', format_number(recent_3, 2)),
            ('Recent 7-Day Average', format_number(recent_7, 2)),
            ('Last-Day Change', f'{last_change:.2f}%' if last_change is not None else '—'),
        ])

    candidate_models = forecast.get(
        "candidate_models"
    )

    if (
        isinstance(
            candidate_models,
            list,
        )
        and candidate_models
    ):
        render_section(
            "Candidate Model Comparison",
            "Models evaluated during the forecasting workflow.",
        )

        rows = []

        for item in candidate_models:
            if not isinstance(
                item,
                dict,
            ):
                continue

            row = {}

            for key, value in item.items():
                clean_key = (
                    str(key)
                    .replace("_", " ")
                    .title()
                )

                numeric_value = safe_number(
                    value
                )

                if numeric_value is not None:
                    if "mae" in str(
                        key
                    ).lower():
                        row[clean_key] = (
                            f"{numeric_value:,.2f}"
                        )

                    elif "alpha" in str(
                        key
                    ).lower():
                        row[clean_key] = (
                            f"{numeric_value:.4f}"
                        )

                    else:
                        row[clean_key] = (
                            f"{numeric_value:,.2f}"
                        )

                elif (
                    value is None
                    or str(value).lower()
                    == "nan"
                ):
                    row[clean_key] = "N/A"

                else:
                    row[clean_key] = value

            rows.append(row)

        if rows:
            render_dataframe(
                pd.DataFrame(rows)
            )

    historical_df = build_historical_dataframe(
        forecast.get(
            "historical_days"
        )
    )

    if not historical_df.empty:
        render_section(
            "Transaction Volume Trend",
            "Daily transaction counts used by the forecasting workflow.",
        )

        chart = (
            alt.Chart(historical_df)
            .mark_area(color="#6d4aff", opacity=0.18,
                       line={"color": "#6d4aff"}, point={"color": "#6d4aff"})
            .encode(
                x=alt.X("Date:T", title=None),
                y=alt.Y("Transactions:Q", title="Transactions per day"),
                tooltip=["Date:T", alt.Tooltip("Transactions:Q", format=",")],
            )
            .properties(height=320)
        )
        st.altair_chart(chart, use_container_width=True)

        render_section(
            "Historical Daily Observations",
            "Exact daily observations returned by the Forecast Agent.",
        )

        display_df = historical_df.copy()

        display_df["Date"] = (
            display_df["Date"]
            .dt.strftime("%Y-%m-%d")
        )

        display_df["Transactions"] = (
            display_df["Transactions"]
            .map(
                lambda x: f"{x:,.0f}"
            )
        )

        render_dataframe(
            display_df
        )


# ============================================================
# WORKFLOW
# ============================================================

def render_process(result):
    executed = get_executed_agents(
        result
    )

    selected = get_selected_agents(
        result
    )

    active_agents = []

    for agent in selected + executed:
        if agent not in active_agents:
            active_agents.append(agent)

    if not active_agents:
        return

    render_section(
        "AI CFO Workflow",
        "Execution status of the financial intelligence components.",
    )

    agents = [
        ("SQL", "SQL Agent"),
        ("RISK", "Risk Agent"),
        ("FORECAST", "Forecast Agent"),
        ("INSIGHT", "Insight Agent"),
        ("REPORT", "Report Agent"),
        ("VALIDATOR", "Report Validator"),
    ]

    visible_agents = [
        item
        for item in agents
        if item[0] in active_agents
    ]

    if not visible_agents:
        return

    cols = st.columns(
        min(
            3,
            len(visible_agents),
        )
    )

    for index, (
        agent_key,
        label,
    ) in enumerate(
        visible_agents
    ):
        state = agent_state(
            result,
            agent_key,
        )

        if state == "Completed":
            badge = "badge-green"

        elif state == "Selected":
            badge = "badge-blue"

        else:
            badge = "badge-gray"

        content = (
            '<div class="workflow-card">'
            f'<div class="workflow-name">'
            f'{safe_text(label)}'
            f'</div>'
            f'<span class="badge {badge}">'
            f'{safe_text(state)}'
            f'</span>'
            '</div>'
        )

        with cols[
            index % len(cols)
        ]:
            st.markdown(
                content,
                unsafe_allow_html=True,
            )


# ============================================================
# VALIDATION
# ============================================================

def render_validation(result):
    validation = get_validation(
        result
    )

    if not validation:
        return

    valid = validation.get(
        "valid"
    )

    if valid is False:
        st.warning(
            "Report validation returned warnings or errors."
        )

    numerical_integrity = validation.get(
        "numerical_integrity"
    )

    section_integrity = validation.get(
        "section_integrity"
    )

    consistency_integrity = validation.get(
        "consistency_integrity"
    )

    render_section(
        "Report Validation",
        "Automated integrity checks performed against the analytical agent outputs.",
    )

    render_kpis([
        ('Overall', 'PASSED' if valid is True else 'FAILED' if valid is False else '—'),
        ('Numerical Integrity', 'PASSED' if numerical_integrity is True else 'FAILED' if numerical_integrity is False else '—'),
        ('Section Integrity', 'PASSED' if section_integrity is True else 'FAILED' if section_integrity is False else '—'),
        ('Consistency', 'PASSED' if consistency_integrity is True else 'FAILED' if consistency_integrity is False else '—'),
    ])

    invalid_numbers = (
        validation.get(
            "invalid_numbers"
        )
        or []
    )

    missing_sections = (
        validation.get(
            "missing_sections"
        )
        or []
    )

    consistency_errors = (
        validation.get(
            "consistency_errors"
        )
        or []
    )

    if invalid_numbers:
        render_section(
            "Invalid Numbers"
        )

        for number in invalid_numbers:
            st.markdown(
                f'<div class="finding">'
                f'{safe_text(number)}'
                f'</div>',
                unsafe_allow_html=True,
            )

    if missing_sections:
        render_section(
            "Missing Sections"
        )

        for section in missing_sections:
            st.markdown(
                f'<div class="finding">'
                f'{safe_text(section)}'
                f'</div>',
                unsafe_allow_html=True,
            )

    if consistency_errors:
        render_section(
            "Consistency Errors"
        )

        for error in consistency_errors:
            st.markdown(
                f'<div class="finding">'
                f'{safe_text(error)}'
                f'</div>',
                unsafe_allow_html=True,
            )


# ============================================================
# REPORT
# ============================================================

def render_report(result):
    report = get_report(result)
    if not report:
        render_empty("No management report yet", "Choose Generate report on the Overview page.")
        return
    st.download_button("Download report (.md)", data=report,
                       file_name="ai_cfo_management_report.md", mime="text/markdown")
    with st.container(border=True):
        st.markdown(report)


# ============================================================
# QUESTION INPUT
# ============================================================

def render_question_box():
    render_section(
        "Need Something Specific?",
        "Ask a question about the financial data.",
    )

    return st.text_area(
        "Ask a specific question",
        key="analysis_question",
        placeholder=(
            "Example: Give me a complete financial analysis "
            "including performance, risk, forecast, and "
            "management recommendations."
        ),
        height=90,
        label_visibility="visible",
    )


# ============================================================
# ANALYSIS
# ============================================================

def run_analysis(question):
    with st.spinner(
        "Running AI CFO analysis..."
    ):
        return run_cfo(
            question
        )


def reset_analysis():
    st.session_state.analysis_result = None
    st.session_state.analysis_question = ""
    st.session_state.active_view = "Overview"
    st.session_state.last_error = None


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:
    st.markdown('<div class="cfo-brand">AI CFO</div>'
                '<div class="cfo-subtitle">Financial management system</div>',
                unsafe_allow_html=True)
    for view, icon in [("Overview", "dashboard"), ("Analytics", "bar_chart"), ("Risk", "shield"),
                       ("Forecast", "trending_up"), ("Reports", "description"), ("System", "settings")]:
        st.button(view, key=f"nav_{view}", use_container_width=True, icon=f":material/{icon}:",
                  type="primary" if st.session_state.active_view == view else "secondary",
                  on_click=go_to, args=(view,))
    st.markdown("---")
    st.button("New analysis", key="new_analysis", use_container_width=True,
              on_click=reset_analysis)

# ============================================================
# OVERVIEW
# ============================================================

if (
    st.session_state.active_view
    == "Overview"
):
    st.markdown(
        '<div class="page-title">Financial overview</div>'
        '<div class="page-description">Check performance, transaction risk and '
        'forecasts, or generate a full management report.</div>',
        unsafe_allow_html=True,
    )

    quick_question = None
    actions = [
        ("Performance", "Totals received, paid and averages.", "Analyze performance", "quick_performance",
         "Analyze the overall financial performance and summarize the key financial metrics."),
        ("Risk", "High-value and high-frequency signals.", "Analyze risk", "quick_risk",
         "Analyze transaction risk and identify the main risk indicators."),
        ("Forecast", "Next-day transaction volume.", "Run forecast", "quick_forecast",
         "Forecast the next transaction activity and evaluate the forecasting performance."),
        ("Full report", "Everything, validated, ready to download.", "Generate report", "quick_report",
         "Generate a complete executive financial report covering financial performance, "
         "transaction risk, forecast, key insights, management recommendations, and report validation."),
    ]
    with st.container(border=True):
        question = st.text_area(
            "What do you want to know?",
            key="analysis_question",
            placeholder="Example: Which risk signals should management look at first?",
            height=100,
        )
        analyze_clicked = st.button("Run analysis", key="run_analysis", type="primary")

    st.markdown('<div class="section-title">Or start with a ready analysis</div>',
                unsafe_allow_html=True)
    for column, (title, text, label, key, prompt) in zip(st.columns(4), actions):
        with column, st.container(border=True):
            st.markdown(f'<div class="action-title">{title}</div>'
                        f'<div class="action-text">{text}</div>', unsafe_allow_html=True)
            if st.button(label, key=key, use_container_width=True,
                         type="primary" if key == "quick_report" else "secondary"):
                quick_question = prompt

    selected_question = quick_question

    if (
        selected_question is None
        and analyze_clicked
    ):
        if not question.strip():
            st.warning(
                "Enter a question or choose one "
                "of the analysis areas above."
            )
        else:
            selected_question = (
                question.strip()
            )

    if selected_question:
        try:
            result = run_analysis(
                selected_question
            )

            st.session_state.analysis_result = (
                result
            )

            st.session_state.last_error = None
            st.session_state.active_view = (
                "Overview"
            )

            st.rerun()

        except Exception as error:
            st.session_state.last_error = (
                str(error)
            )

            st.error(
                f"Analysis failed: {error}"
            )

    result = (
        st.session_state.analysis_result
    )

    if result is None and not selected_question:
        render_empty(
            "No results yet",
            "Your analysis will appear here.",
        )

    elif result is not None:
        render_analysis_context(
            result
        )

        done = set(get_executed_agents(result))
        if "SQL" in done:
            render_financial_overview(result)

        tabs = [("Summary", "INSIGHT"), ("Risk", "RISK"),
                ("Forecast", "FORECAST"), ("Report", "REPORT")]
        names = [n for n, agent in tabs if agent in done or n == "Summary"]
        for name, tab in zip(names, st.tabs(names)):
            with tab:
                if name == "Summary":
                    render_key_findings(result)
                    render_insight(result)
                    render_process(result)
                elif name == "Risk":
                    render_risk_summary(result)
                elif name == "Forecast":
                    render_forecast(result)
                else:
                    if "VALIDATOR" in done:
                        render_validation(result)
                    render_report(result)


# ============================================================
# ANALYTICS
# ============================================================

elif (
    st.session_state.active_view
    == "Analytics"
):
    st.markdown(
        '<div class="page-title">'
        'Analytics'
        '</div>'
        '<div class="page-description">'
        'Financial activity returned by the SQL analysis workflow.'
        '</div>',
        unsafe_allow_html=True,
    )

    result = (
        st.session_state.analysis_result
    )

    if result is None:
        render_empty(
            "No analysis available",
            "Run an analysis from Overview first.",
        )

    elif not agent_executed(
        result,
        "SQL",
    ):
        render_empty(
            "SQL analysis was not executed",
            "Run a Performance, Risk, Forecast, or Report analysis first.",
        )

    else:
        render_analysis_context(
            result
        )

        render_financial_overview(
            result
        )

        sql_result = get_sql_result(
            result
        )

        rows = sql_result.get(
            "rows",
            [],
        )

        columns = sql_result.get(
            "columns",
            [],
        )

        if rows:
            render_section(
                "SQL Analysis Result",
                "Raw structured output returned by the SQL Agent.",
            )

            try:
                dataframe = (
                    pd.DataFrame(
                        rows,
                        columns=columns,
                    )
                    if columns
                    else pd.DataFrame(
                        rows
                    )
                )

                render_dataframe(
                    dataframe
                )

            except Exception:
                st.write(
                    rows
                )

        else:
            render_empty(
                "No SQL rows returned",
                "The SQL Agent did not return tabular rows for this analysis.",
            )

        render_process(
            result
        )


# ============================================================
# RISK
# ============================================================

elif (
    st.session_state.active_view
    == "Risk"
):
    st.markdown(
        '<div class="page-title">'
        'Risk Analysis'
        '</div>'
        '<div class="page-description">'
        'Transaction risk and anomaly indicators generated '
        'from the financial dataset.'
        '</div>',
        unsafe_allow_html=True,
    )

    result = (
        st.session_state.analysis_result
    )

    if result is None:
        render_empty(
            "No risk analysis available",
            "Run a Risk analysis from Overview first.",
        )

    elif not agent_executed(
        result,
        "RISK",
    ):
        render_empty(
            "Risk Agent was not executed",
            "Run a Risk analysis from Overview first.",
        )

    else:
        render_analysis_context(
            result
        )

        if agent_executed(
            result,
            "SQL",
        ):
            render_financial_overview(
                result
            )

        render_key_findings(
            result
        )

        render_risk_summary(
            result
        )

        render_process(
            result
        )


# ============================================================
# FORECAST
# ============================================================

elif (
    st.session_state.active_view
    == "Forecast"
):
    st.markdown(
        '<div class="page-title">'
        'Forecast'
        '</div>'
        '<div class="page-description">'
        'Historical transaction activity and next-observation '
        'transaction-count forecasting.'
        '</div>',
        unsafe_allow_html=True,
    )

    result = (
        st.session_state.analysis_result
    )

    if result is None:
        render_empty(
            "No forecast available",
            "Run a Forecast analysis from Overview first.",
        )

    elif not agent_executed(
        result,
        "FORECAST",
    ):
        render_empty(
            "Forecast Agent was not executed",
            "Run a Forecast analysis from Overview first.",
        )

    else:
        render_analysis_context(
            result
        )

        if agent_executed(
            result,
            "SQL",
        ):
            render_financial_overview(
                result
            )

        render_key_findings(
            result
        )

        render_forecast(
            result
        )

        render_process(
            result
        )


# ============================================================
# REPORTS
# ============================================================

elif (
    st.session_state.active_view
    == "Reports"
):
    st.markdown(
        '<div class="page-title">'
        'Management Reports'
        '</div>'
        '<div class="page-description">'
        'Consolidated financial intelligence generated by '
        'the AI CFO workflow.'
        '</div>',
        unsafe_allow_html=True,
    )

    result = (
        st.session_state.analysis_result
    )

    if result is None:
        render_empty(
            "No report available",
            "Generate a management report from Overview first.",
        )

    elif not agent_executed(
        result,
        "REPORT",
    ):
        render_empty(
            "Report Agent was not executed",
            "Use Generate Report or request a complete executive analysis.",
        )

    else:
        render_analysis_context(
            result
        )

        if agent_executed(
            result,
            "SQL",
        ):
            render_financial_overview(
                result
            )

        if agent_executed(
            result,
            "INSIGHT",
        ):
            render_insight(
                result
            )

        if agent_executed(
            result,
            "RISK",
        ):
            render_risk_summary(
                result
            )

        if agent_executed(
            result,
            "FORECAST",
        ):
            render_forecast(
                result
            )

        render_report(
            result
        )

        if agent_executed(
            result,
            "VALIDATOR",
        ):
            render_validation(
                result
            )

        render_process(
            result
        )


# ============================================================
# SYSTEM
# ============================================================

elif (
    st.session_state.active_view
    == "System"
):
    st.markdown(
        '<div class="page-title">'
        'System'
        '</div>'
        '<div class="page-description">'
        'AI CFO architecture and technology stack.'
        '</div>',
        unsafe_allow_html=True,
    )

    render_section(
        "Architecture"
    )

    architecture = [
        (
            "Supervisor",
            "Classifies the user request and selects the required agents.",
        ),
        (
            "SQL Agent",
            "Retrieves structured financial metrics from SQLite.",
        ),
        (
            "Risk Agent",
            "Identifies amount and account-frequency risk signals.",
        ),
        (
            "Forecast Agent",
            "Compares forecasting methods using historical activity.",
        ),
        (
            "Insight Agent",
            "Transforms analytical outputs into business observations.",
        ),
        (
            "Report Agent",
            "Creates the consolidated management report.",
        ),
        (
            "Report Validator",
            "Checks report consistency against analytical outputs.",
        ),
    ]

    cols = st.columns(3)

    for index, (
        name,
        description,
    ) in enumerate(
        architecture
    ):
        with cols[
            index % 3
        ]:
            st.markdown(
                '<div class="system-card">'
                f'<div class="system-name">'
                f'{safe_text(name)}'
                f'</div>'
                f'<div class="system-text">'
                f'{safe_text(description)}'
                f'</div>'
                '</div>',
                unsafe_allow_html=True,
            )

    render_section(
        "Technology"
    )

    st.markdown(
        '<span class="badge badge-purple">LangGraph</span>'
        '<span class="badge badge-blue">LangChain</span>'
        '<span class="badge badge-green">SQLite</span>'
        '<span class="badge badge-orange">Ollama</span>'
        '<span class="badge badge-purple">Qwen</span>'
        '<span class="badge badge-blue">Streamlit</span>',
        unsafe_allow_html=True,
    )

    render_section(
        "Execution Model"
    )

    st.markdown(
        '<div class="card">'
        '<span class="badge badge-blue">'
        'User Question'
        '</span>'
        ' → '
        '<span class="badge badge-purple">'
        'Supervisor'
        '</span>'
        ' → '
        '<span class="badge badge-green">'
        'SQL'
        '</span>'
        ' → '
        '<span class="badge badge-orange">'
        'Risk'
        '</span>'
        ' → '
        '<span class="badge badge-purple">'
        'Forecast'
        '</span>'
        ' → '
        '<span class="badge badge-blue">'
        'Insight'
        '</span>'
        ' → '
        '<span class="badge badge-green">'
        'Report'
        '</span>'
        ' → '
        '<span class="badge badge-orange">'
        'Validator'
        '</span>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.caption(
        "Agents are selected according to the user request; "
        "not every agent runs for every analysis."
    )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    '<div class="footer">'
    'AI CFO · Financial Management System'
    '</div>',
    unsafe_allow_html=True,
)
