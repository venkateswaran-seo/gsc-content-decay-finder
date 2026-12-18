"""
GSC Content Decay Finder
Finds pages losing clicks, impressions and CTR using Google Search Console API.
No API keys or client data included. Add your own OAuth credentials locally.
Author: Venkateswaran C
"""

import pandas as pd
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/webmasters.readonly"]

def get_gsc_service(client_secret_file="client_secret.json"):
    flow = InstalledAppFlow.from_client_secrets_file(client_secret_file, SCOPES)
    credentials = flow.run_local_server(port=0)
    return build("searchconsole", "v1", credentials=credentials)

def fetch_page_data(service, site_url, start_date, end_date, row_limit=25000):
    request = {
        "startDate": start_date,
        "endDate": end_date,
        "dimensions": ["page"],
        "rowLimit": row_limit,
    }
    response = service.searchanalytics().query(siteUrl=site_url, body=request).execute()
    rows = []
    for row in response.get("rows", []):
        rows.append({
            "page": row["keys"][0],
            "clicks": row.get("clicks", 0),
            "impressions": row.get("impressions", 0),
            "ctr": row.get("ctr", 0),
            "position": row.get("position", 0),
        })
    return pd.DataFrame(rows)

def recommend_action(row):
    if row["impressions_current"] > 500 and row["ctr_change"] < -0.01:
        return "Rewrite title/meta, add FAQ and answer block"
    if row["click_change_pct"] < -30 and row["position_current"] > row["position_previous"]:
        return "Refresh content, add internal links, update proof"
    if row["click_change_pct"] < -50:
        return "Check cannibalization, consider consolidation"
    return "Monitor"

def find_decay(current_df, previous_df):
    merged = pd.merge(
        current_df, previous_df, on="page", how="outer",
        suffixes=("_current", "_previous")
    ).fillna(0)

    merged["click_change"] = merged["clicks_current"] - merged["clicks_previous"]
    merged["click_change_pct"] = (
        merged["click_change"] / merged["clicks_previous"].replace(0, pd.NA) * 100
    ).fillna(0)
    merged["impression_change"] = merged["impressions_current"] - merged["impressions_previous"]
    merged["ctr_change"] = merged["ctr_current"] - merged["ctr_previous"]
    merged["recommended_action"] = merged.apply(recommend_action, axis=1)

    decaying = merged[merged["click_change"] < 0].sort_values("click_change")
    return decaying

if __name__ == "__main__":
    SITE_URL = "https://example.com/"  # Replace with your verified GSC property
    service = get_gsc_service()

    current = fetch_page_data(service, SITE_URL, "2026-11-18", "2026-12-17")
    previous = fetch_page_data(service, SITE_URL, "2026-10-19", "2026-11-17")

    result = find_decay(current, previous)
    result.to_csv("content_decay_report.csv", index=False)
    print(f"Decaying pages found: {len(result)}")
    print(result.head(20).to_string(index=False))
