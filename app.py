import streamlit as st
import streamlit.components.v1 as components

# Page setup
st.set_page_config(page_title="Kenya Waterfront Resorts", page_icon="🌊", layout="wide")

# Colours: navy = background, teal = highlights, sand = the beach and small details
st.markdown("""
<style>
    .stApp { background-color: #071526; color: #FFFFFF; }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stMainBlockContainer"] { padding-top: 3rem; max-width: 1200px; }
    h1, h2, h3, h4 { color: #FFFFFF; font-weight: 800; }
    p, li { color: #C9D6E3; font-size: 1.1rem; line-height: 1.6; }

    /* Left menu */
    [data-testid="stSidebar"] { background-color: #000000; }
    [data-testid="stSidebar"] { border-right: 1px solid #1C3A57; }
    [data-testid="stSidebar"] * { color: #C9D6E3; }
    [data-testid="stNavSectionHeader"], [data-testid="stNavSectionHeader"] * { font-size: 1.05rem; font-weight: 800; color: #FFFFFF; }
    [data-testid="stSidebarNavLink"] { padding: 10px 14px; border-radius: 8px; margin: 3px 0; }
    [data-testid="stSidebarNavLink"]:hover { background-color: #10304D; }
    [data-testid="stSidebarNavLink"][aria-current="page"] { background-color: #2EC4B6; }
    [data-testid="stSidebarNavLink"][aria-current="page"] * { color: #071526; font-weight: 700; }

    /* Top banner with waves */
    .hero { position: relative; overflow: hidden; border-radius: 16px; padding: 44px 44px 96px 44px;
            background-color: #0D3B52; margin-bottom: 24px; }
    .hero .title { font-size: 2.9rem; font-weight: 800; color: #FFFFFF; line-height: 1.1; max-width: 700px; }
    .hero .sub { font-size: 1.25rem; color: #D8F3F0; margin-top: 12px; }
    .hero svg { position: absolute; left: 0; bottom: -1px; width: 100%; height: 84px; }

    /* Boxes */
    .kpi { background-color: #10304D; border: 1px solid #1F4D73; border-radius: 12px; padding: 18px 20px; margin-bottom: 16px; }
    .kpi .num { font-size: 2.2rem; font-weight: 800; color: #FFFFFF; line-height: 1.1; }
    .kpi .lab { color: #C9D6E3; font-size: 1rem; margin-top: 4px; }
    .problem { font-size: 1.45rem; line-height: 1.5; color: #FFFFFF; max-width: 900px; margin-bottom: 12px; }
    .card { background-color: #10304D; border: 1px solid #1F4D73; border-radius: 12px; padding: 22px; margin-bottom: 16px; min-height: 110px; }
    .card h4 { margin: 0 0 6px 0; padding: 0; font-size: 1.25rem; color: #2EC4B6; }
    .card p { margin: 0; }
    .card code { background-color: #071526; color: #5BE3A4; padding: 2px 7px; border-radius: 5px; font-size: 1rem; }
    .step { color: #D9AE6B; font-size: 1.5rem; font-weight: 800; line-height: 1; margin-bottom: 10px; }
    .limit { border-left: 4px solid #D9AE6B; min-height: 0; }
    .limit h4 { color: #FFFFFF; }
    .tall { min-height: 245px; }
    a { color: #2EC4B6 !important; }
    .main { background-color: #10304D; border: 1px solid #1F4D73; border-radius: 16px; padding: 32px; margin-bottom: 16px; }
    .main .head { font-size: 2.1rem; font-weight: 800; color: #FFFFFF; line-height: 1.2; margin-bottom: 26px; }
    .bar { display: grid; grid-template-columns: 190px 1fr; align-items: center; margin-bottom: 14px; color: #C9D6E3; font-size: 1.05rem; }
    .bar div { display: flex; align-items: center; gap: 12px; }
    .bar i { height: 40px; border-radius: 6px; }
    .bar b { color: #FFFFFF; font-size: 1.15rem; white-space: nowrap; }
    .unit { color: #9FB6CC; font-size: 0.95rem; margin: -10px 0 14px 0; }
    .bar small { color: #9FB6CC; font-size: 0.9rem; }
    .bar { line-height: 1.25; }
    .tip { color: #FFFFFF; font-size: 1.1rem; border-top: 1px solid #1F4D73; margin-top: 22px; padding-top: 18px; }
    .tip b { color: #2EC4B6; }
    .small .head { font-size: 1.45rem; margin-bottom: 18px; } .small { min-height: 385px; }
    .small .bar { grid-template-columns: 120px 1fr; } .small .bar i { height: 32px; } .small .bar b { font-size: 1.05rem; }
    .note { color: #9FB6CC; font-size: 0.95rem; margin-top: 12px; }
</style>
""", unsafe_allow_html=True)


# One box with a title and text
# step = an optional number on top, style = an optional extra look
def card(title, text, step="", style=""):
    number = f"<div class='step'>{step}</div>" if step else ""
    st.markdown(f"<div class='card {style}'>{number}<h4>{title}</h4><p>{text}</p></div>", unsafe_allow_html=True)


# --- PAGE 1: INTRO ---
def intro():
    st.markdown("""
    <div class='hero'>
        <div class='title'>Find the right waterfront resort in Kenya</div>
        <div class='sub'>Compare 168 resorts by region, price and rating.</div>
        <svg viewBox="0 0 1200 84" preserveAspectRatio="none"><path d="M0 34 Q150 6 300 34 T600 34 T900 34 T1200 34 V84 H0Z" fill="#11566A"/><path d="M0 52 Q150 26 300 52 T600 52 T900 52 T1200 52 V84 H0Z" fill="#17757E"/><path d="M0 72 Q150 52 300 72 T600 72 T900 72 T1200 72 V84 H0Z" fill="#D9AE6B"/></svg>
    </div>
    """, unsafe_allow_html=True)

    kpis = {"Resorts analyzed": "168", "Counties covered": "9", "Average rating": "4.39", "Resorts with a price": "96 (57%)"}
    for col, (label, number) in zip(st.columns(4), kpis.items()):
        col.markdown(f"<div class='kpi'><div class='num'>{number}</div><div class='lab'>{label}</div></div>", unsafe_allow_html=True)

    st.markdown("## The Problem")
    st.markdown("""<div class='problem'>It's hard to know which waterfront resort fits your budget and the region you want.
    So people often book a popular one, and may pay more than they need to.</div>""", unsafe_allow_html=True)

    st.markdown("## My Objectives")
    c1, c2, c3 = st.columns(3)
    with c1:
        card("Map", "the resorts by county")
    with c2:
        card("Compare", "their prices, ratings and popularity")
    with c3:
        card("Recommend", "where to look")

    st.markdown("## Who It's For")
    c1, c2 = st.columns(2)
    with c1:
        card("Travellers", "Find a place that fits your budget, in the region you want.")
    with c2:
        card("Travel agents", "Shortlist good options for a client in minutes.")

    st.markdown("## Who Made It")
    st.markdown(
        "Built by **James Mutunga** as a Zindua School project. "
        "[Code on GitHub](https://github.com/james-mutunga/kenya-waterfront-resorts) · "
        "[Dashboard on Tableau](https://public.tableau.com/app/profile/james.mutunga/viz/Kenya_Waterfront_Resorts_Dashboard/Dashboard)"
    )

# --- PAGE 2: PROCESS & DATA ---
def process():
    st.markdown("## How I Built the Dataset")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        card("Collect", "Found resorts with <code>googlemaps</code>. Removed duplicates and any with no rating.", "01", "tall")
    with c2:
        card("Map", "Matched each one to its county with <code>GeoPandas</code>. 31 missed, so I used the nearest county.", "02", "tall")
    with c3:
        card("Price", "Got 96 prices from Google Hotels with <code>Apify</code>, for 1 December 2026. Removed guessed ones.", "03", "tall")
    with c4:
        card("Build", "Made the dashboard in <code>Tableau</code> and this app in <code>Streamlit</code>.", "04", "tall")

    st.markdown("## Limitations")
    c1, c2 = st.columns(2)
    with c1:
        card("72 resorts have no price", "Google Hotels didn't return one.", style="limit")
        card("Not all are on the water", "Some are in towns nearby.", style="limit")
    with c2:
        card("Prices don't update", "They're from one search, so check before you book.", style="limit")
        card("It shows what, not why", "It can't explain why a resort costs more.", style="limit")


# --- PAGE 3: LIVE DASHBOARD ---
def dashboard():
    # Full width on this page only, so the dashboard fits
    st.markdown("""<style>[data-testid="stMainBlockContainer"] { max-width: none; padding-left: 2rem; padding-right: 2rem; }</style>""", unsafe_allow_html=True)

    st.markdown("<h2>How to Use This Dashboard</h2>", unsafe_allow_html=True)
    st.markdown("""
    This dashboard is designed to answer your specific travel questions. Here is how to navigate it:
    <br><br>
    <strong>1. Pick Your Location:</strong> Click on a county on the map (like Kwale or Nakuru) to filter the entire dashboard to that specific area.
    <br>
    <strong>2. Check the Rankings:</strong> Look at the bar chart to see the highest-rated resorts in your chosen area. Use the slider to see the Top 5, 10, or 20.
    <br>
    <strong>3. Compare Prices:</strong> Look at the price chart to see the average cost in that county. Hover over the bars to see the minimum price.
    <br>
    <strong>4. Spot the Gems:</strong> Look at the scatterplot to see if the top-rated resorts are crowded tourist hubs or quiet hidden gems.
    """, unsafe_allow_html=True)
    
    st.markdown("<h2>The Interactive Dashboard</h2>", unsafe_allow_html=True)

    # The four dimensions, one per chart
    dimensions = {
        "Destination": "Where are the resorts?",
        "Reputation": "Which are rated highest?",
        "Pricing": "What does a night cost?",
        "Popularity": "Hidden gem or tourist giant?",
    }
    for col, (name, question) in zip(st.columns(4), dimensions.items()):
        col.markdown(f"<div class='card'><h4>{name}</h4><p>{question}</p></div>", unsafe_allow_html=True)

    # Forcing desktop view and fit-to-width to prevent the squished mobile view
    tableau_url = "https://public.tableau.com/views/Kenya_Waterfront_Resorts_Dashboard/Dashboard?:showVizHome=no&:embed=true&:device=desktop&:fit=yes"
    tableau_html = f"""
    <iframe src="{tableau_url}" 
    width="100%" 
    height="950" 
    style="border: none;">
    </iframe>
    """
    components.html(tableau_html, height=970, scrolling=False)


# --- PAGE 4: WHAT I FOUND ---
# One finding: a headline, one bar per price, and a tip on what to do
# The longest bar takes 70% of the space, so its price fits next to it
def finding(headline, bars, tip, size=""):
    longest = max(price for _, price, _ in bars)
    rows = "".join(
        f"<div class='bar'><span>{label}</span><div><i style='width:{price / longest * 70:.0f}%; background-color:{colour}'></i><b>KES {price:,}</b></div></div>"
        for label, price, colour in bars
    )
    st.markdown(f"<div class='main {size}'><div class='head'>{headline}</div><div class='unit'>Price for one night</div>{rows}<div class='tip'><b>What to do:</b> {tip}</div></div>", unsafe_allow_html=True)


def found():
    st.markdown("## What I Found")
    grey, teal = "#3D5F7E", "#1C8C86"
    finding("Famous resorts cost double, but aren't rated higher",
            [("Famous<br><small>rated 4.4</small>", 23175, grey), ("Less famous<br><small>rated 4.4</small>", 11400, teal)],
            "look past the famous names. Start with resorts that have 50 to 999 reviews.")
    c1, c2 = st.columns(2)
    with c1:
        finding("In Diani, the less famous resorts are cheaper and rated higher",
                [("Famous<br><small>rated 4.3</small>", 24900, grey), ("Less famous<br><small>rated 4.6</small>", 10950, teal)],
                "try Pendo Villas or PrideInn Hotel Diani. Both are rated 4.6 and cost under KES 8,000 a night.", "small")
    with c2:
        finding("Kisumu and Nakuru have the lowest prices",
                [("Narok", 39525, grey), ("Nakuru", 11400, teal), ("Kisumu", 9675, teal)],
                "on a tight budget, start by the lakes.", "small")
    st.markdown("""<div class='note'>Prices are the typical (middle) price. Famous means 1,000+ Google reviews, less famous means 50 to 999.
    Based on the 83 resorts with a price and at least 50 reviews, so use it as a guide.</div>""", unsafe_allow_html=True)


# --- LEFT MENU ---
menu = st.navigation({"Kenya Waterfront Resorts": [
    st.Page(intro, title="Intro", icon="🌊", default=True),
    st.Page(process, title="Process & Data", icon="🛠️"),
    st.Page(dashboard, title="Live Dashboard", icon="📊"),
    st.Page(found, title="What I Found", icon="💡"),
]})
menu.run()
