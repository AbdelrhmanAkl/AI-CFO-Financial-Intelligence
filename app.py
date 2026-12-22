import ast, re, sys, pathlib
target = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "app.py")
s = target.read_text(encoding="utf-8")
original = s
if "def render_kpis" in s:
    sys.exit("Already redesigned.")

def between(start, end, new):
    global s
    a = s.index(start); b = s.index(end)
    s = s[:a] + new + "\n\n" + s[b:]

def func(name, new):
    global s
    n = next(n for n in ast.parse(s).body if isinstance(n, ast.FunctionDef) and n.name == name)
    L = s.split("\n")
    L[n.lineno-1:n.end_lineno] = new.strip("\n").split("\n")
    s = "\n".join(L)

css = r'''st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&display=swap');
:root{--ink:#10243e;--muted:#5d6b7e;--line:#dde3ea;--bg:#f5f7f9;--accent:#0f766e;--soft:#e8f4f2;}
.stApp{background:var(--bg);color:var(--ink);}
.stApp :is(h1,h2,h3,h4,p,li,label,button,input,textarea,table,div){font-family:'IBM Plex Sans',sans-serif;}
#MainMenu,footer,[data-testid="stDecoration"]{visibility:hidden;}
header[data-testid="stHeader"]{background:transparent;}
.block-container{max-width:1240px;padding-top:3.2rem;}
[data-testid="stSidebar"]{background:#0e2038;}
[data-testid="stSidebar"] .stButton>button{justify-content:flex-start;background:transparent;border:0;color:#c3cfdd;}
[data-testid="stSidebar"] .stButton>button:hover{background:#19314f;color:#fff;}
[data-testid="stSidebar"] .stButton>button[kind="primary"]{background:var(--accent);color:#fff;}
[data-testid="stSidebar"] hr{border-color:#24405f;}
.cfo-brand{font-size:22px;font-weight:700;color:#fff;}
.cfo-subtitle{font-size:12px;color:#93a5ba;margin-bottom:20px;}
.stButton>button,.stDownloadButton>button{border-radius:8px;font-weight:600;min-height:40px;}
.stMain .stButton>button[kind="primary"]{background:var(--accent);border-color:var(--accent);color:#fff;}
.stMain .stButton>button[kind="secondary"]{background:#fff;border:1px solid var(--line);color:var(--ink);}
.stMain .stButton>button[kind="secondary"]:hover{border-color:var(--accent);color:var(--accent);}
[data-testid="stVerticalBlockBorderWrapper"]{background:#fff;border-radius:10px;}
.stTextArea textarea{background:#fff;border:1px solid var(--line);color:var(--ink);}
.page-title{font-size:30px;font-weight:700;letter-spacing:-.4px;}
.page-description{color:var(--muted);font-size:14px;margin:2px 0 18px;}
.section-title{font-size:18px;font-weight:600;margin:22px 0 2px;}
.section-description{color:var(--muted);font-size:13px;margin-bottom:10px;}
.action-title{font-size:15px;font-weight:600;}
.action-text{color:var(--muted);font-size:13px;min-height:40px;}
.ledger{display:flex;flex-wrap:wrap;gap:1px;background:var(--line);border:1px solid var(--line);border-radius:10px;overflow:hidden;margin:6px 0 10px;}
.cell{flex:1 1 180px;background:#fff;padding:16px 18px;}
.kpi-label{color:var(--muted);font-size:12px;font-weight:500;}
.kpi-value{font-size:24px;font-weight:600;font-variant-numeric:tabular-nums;margin-top:4px;word-break:break-word;}
.kpi-sub{color:var(--muted);font-size:11px;}
.finding,.insight-card{background:#fff;border:1px solid var(--line);border-radius:8px;padding:12px 16px;margin-bottom:8px;font-size:14px;line-height:1.6;}
.badge{display:inline-block;border-radius:6px;padding:4px 10px;font-size:12px;font-weight:600;margin:0 6px 6px 0;background:#eef1f5;color:var(--muted);}
.badge-green,.badge-purple{background:var(--soft);color:var(--accent);}
.badge-orange{background:#fdf1de;color:#96590a;}
.badge-blue{background:#e9f0fa;color:#24538f;}
.card,.system-card,.workflow-card,.empty-card{background:#fff;border:1px solid var(--line);border-radius:10px;padding:16px;margin-bottom:10px;}
.system-name,.workflow-name,.empty-title{font-weight:600;margin-bottom:5px;}
.system-text{font-size:13px;color:var(--muted);min-height:40px;}
.empty-card{text-align:center;color:var(--muted);border-style:dashed;padding:30px;}
.context-question{font-size:13px;color:var(--muted);border-left:3px solid var(--accent);padding:4px 12px;margin:14px 0 10px;}
.cfo-table-wrapper{background:#fff;border:1px solid var(--line);border-radius:10px;overflow:auto;max-height:420px;margin-bottom:12px;}
.cfo-table{width:100%;border-collapse:collapse;font-size:13px;font-variant-numeric:tabular-nums;}
.cfo-table th{position:sticky;top:0;background:#eef2f6;text-align:left!important;padding:10px 14px;border:0;}
.cfo-table td{padding:9px 14px;border:0;border-top:1px solid #edf0f4;white-space:nowrap;}
.stTabs [data-baseweb="tab"]{font-weight:600;padding:8px 14px;}
.stTabs [aria-selected="true"]{color:var(--accent);}
.footer{text-align:center;color:var(--muted);font-size:11px;padding-top:24px;}
</style>
""", unsafe_allow_html=True)'''
s = s.replace('page_icon="◆"', 'page_icon="📊"')
a = s.index("st.markdown(\n    \"\"\"\n<style>"); b = s.index("</style>"); b = s.index("unsafe_allow_html=True,\n)", b) + len("unsafe_allow_html=True,\n)")
s = s[:a] + css + s[b:]

func("render_kpi", '''
def render_kpis(items):
    cells = "".join(
        '<div class="cell">'
        f'<div class="kpi-label">{safe_text(label)}</div>'
        f'<div class="kpi-value">{safe_text(value)}</div></div>'
        for label, value in items
    )
    st.markdown(f'<div class="ledger">{cells}</div>', unsafe_allow_html=True)
''')

# turn every st.columns + render_kpi group into one ledger strip
pat = re.compile(r'^([ \t]+)(\w*cols\w*) = st\.columns\(\d\)\n(?:\s*with \2\[\d\]:\n(?:(?!\s*with \2\[)(?:\1[ \t]+.*\n|[ \t]*\n))+)+', re.M)
def to_strip(m):
    ind, block = m.group(1), m.group(0)
    if "render_kpi(" not in block: return block
    body = block.split("\n", 1)[1]
    pre, calls = [], []
    tree = ast.parse("if 1:\n" + body)
    for w in tree.body[0].body:
        for st_ in w.body:
            if isinstance(st_, ast.Expr):
                a1, a2 = st_.value.args[:2]
                calls.append(f"({ast.unparse(a1)}, {ast.unparse(a2)})")
            else:
                pre.append(ast.unparse(st_))
    out = "".join(f"{ind}{p}\n" for p in pre)
    out += f"{ind}render_kpis([\n" + "".join(f"{ind}    {c},\n" for c in calls) + f"{ind}])\n\n"
    return out
s = pat.sub(to_strip, s)

func("render_report", '''
def render_report(result):
    report = get_report(result)
    if not report:
        render_empty("No management report yet", "Choose Generate report on the Overview page.")
        return
    st.download_button("Download report (.md)", data=report,
                       file_name="ai_cfo_management_report.md", mime="text/markdown")
    with st.container(border=True):
        st.markdown(report)
''')

# area chart
a = s.index("        st.line_chart(\n"); b = s.index("        render_section(\n", a)
s = s[:a] + '''        chart = (
            alt.Chart(historical_df)
            .mark_area(color="#0f766e", opacity=0.18,
                       line={"color": "#0f766e"}, point={"color": "#0f766e"})
            .encode(
                x=alt.X("Date:T", title=None),
                y=alt.Y("Transactions:Q", title="Transactions per day"),
                tooltip=["Date:T", alt.Tooltip("Transactions:Q", format=",")],
            )
            .properties(height=320)
        )
        st.altair_chart(chart, use_container_width=True)

''' + s[b:]
s = s.replace("import pandas as pd\n", "import altair as alt\nimport pandas as pd\n")

between("# ============================================================\n# SIDEBAR", "# ============================================================\n# OVERVIEW", '''# ============================================================
# SIDEBAR
# ============================================================

def go_to(view):
    st.session_state.active_view = view


with st.sidebar:
    st.markdown('<div class="cfo-brand">AI CFO</div>'
                '<div class="cfo-subtitle">Financial management system</div>',
                unsafe_allow_html=True)
    for view in ["Overview", "Analytics", "Risk", "Forecast", "Reports", "System"]:
        st.button(view, key=f"nav_{view}", use_container_width=True,
                  type="primary" if st.session_state.active_view == view else "secondary",
                  on_click=go_to, args=(view,))
    st.markdown("---")
    st.button("New analysis", key="new_analysis", use_container_width=True,
              on_click=reset_analysis)''')

# overview
a = s.index('    st.markdown(\n        \'<div class="hero">\''); b = s.index("    question = render_question_box()")
s = s[:a] + '''    st.markdown(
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
    for column, (title, text, label, key, prompt) in zip(st.columns(4), actions):
        with column, st.container(border=True):
            st.markdown(f'<div class="action-title">{title}</div>'
                        f'<div class="action-text">{text}</div>', unsafe_allow_html=True)
            if st.button(label, key=key, use_container_width=True,
                         type="primary" if key == "quick_report" else "secondary"):
                quick_question = prompt

''' + s[b:]
s = s.replace('        use_container_width=True,\n    )\n\n    selected_question', '    )\n\n    selected_question')
s = s.replace('"Run Analysis",', '"Run analysis",')

# tabbed results
a = s.index("        executed_agents = set(\n"); b = s.index("# ============================================================\n# ANALYTICS")
s = s[:a] + '''        done = set(get_executed_agents(result))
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


''' + s[b:]
s = re.sub(r"st\.markdown\(\n    '<div class=\"page-kicker\">'.*?\n\)\n", "", s, flags=re.S)
compile(s, str(target), "exec")
target.with_name("app_backup.py").write_text(original, encoding="utf-8")
target.write_text(s, encoding="utf-8")
cfg = target.parent / ".streamlit" / "config.toml"
if not cfg.exists():
    cfg.parent.mkdir(exist_ok=True)
    cfg.write_text('[theme]\nbase="light"\nprimaryColor="#0f766e"\n', encoding="utf-8")
print("Done. Old version saved as app_backup.py")
