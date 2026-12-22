# 🌊 Kenya Waterfront Resorts

A dashboard and app that help **travellers and travel agents** find the right waterfront resort in Kenya, by **region**, **price** and **rating**. Built with Python, Tableau and Streamlit.

🔗 **Live app:** https://kenya-waterfront-resorts.streamlit.app/

📊 **Dashboard:** [Kenya Waterfront Resorts on Tableau](https://public.tableau.com/app/profile/james.mutunga/viz/Kenya_Waterfront_Resorts_Dashboard/Dashboard)

> **What I found: famous resorts cost double, but aren't rated higher.**

## Why it exists

It's hard to know which waterfront resort fits your budget and the region you want. So people often book a popular one, and may pay more than they need to.

I used to watch a lot of travel vlogs, and the water always caught my eye. That's how I picked this topic.

## What I found

| Price for one night | Famous | Less famous |
|---|---|---|
| **All resorts** | KES 23,175, rated 4.4 | KES 11,400, rated 4.4 |
| **Diani** | KES 24,900, rated 4.3 | KES 10,950, rated 4.6 |

- **Look past the famous names.** Start with resorts that have 50 to 999 reviews
- **On a tight budget?** Kisumu and Nakuru have the lowest prices

*Prices are the typical (middle) price. Famous means 1,000+ Google reviews, less famous means 50 to 999. Based on the 83 resorts with a price and at least 50 reviews.*

## Screenshots

**Intro:** the problem, my objectives and who it's for.

![Intro page](screenshots/intro.png)

**Live Dashboard:** click a county to filter everything.

![Tableau dashboard](screenshots/dashboard.png)

**What I Found:** the findings, and what to do about them.

![What I Found page](screenshots/what-i-found.png)

## The dashboard

Four charts, one question each:

- **Destination:** where are the resorts?
- **Reputation:** which are rated highest?
- **Pricing:** what does a night cost?
- **Popularity:** hidden gem or tourist giant?

## Tech stack

- **googlemaps** (Google Places API): found the resorts, ratings and reviews
- **pandas**: cleaned the data
- **GeoPandas**: matched each resort to its county
- **Apify**: got prices from Google Hotels
- **Tableau**: the dashboard
- **Streamlit**: the app

## What's in this repo

| File | What it is |
|---|---|
| `app.py` | The Streamlit app |
| `resort_analysis.ipynb` | Collecting and cleaning the data |
| `Data/` | The resorts, and the county map |
| `project_template.md` | The project story |

## Getting started

1. Clone the repo
   ```bash
   git clone https://github.com/james-mutunga/GenData-Capstone-Project.git
   cd GenData-Capstone-Project
   ```
2. Create a virtual environment and install dependencies
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   pip install -r requirements.txt
   ```
3. Run the app
   ```bash
   streamlit run app.py
   ```

## How it was built

This started as my GenData project at Zindua School (October 2026). My first idea was whether **noise** near a resort affects its rating. My teacher said it was too narrow, so I changed it to helping people choose where to book.

In December 2026 I rebuilt it: a clearer problem, a new look, a tidier dashboard, and a page for what I found.

## Limitations

- **72 resorts have no price**
- **Prices don't update.** They're from one search, for 1 December 2026
- **Some resorts are near the water, not on it**
- It shows **what** is happening, not **why**

## What's next

- **A budget filter**
- **More prices**
- **All Kenyan resorts,** not just waterfront ones
- **Show the top resorts on the map**
