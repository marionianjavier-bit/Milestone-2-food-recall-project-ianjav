import json
import datetime
import pandas as pd


DATA_FILEPATH = "food-enforcement-0001-of-0001 2.json"


def main(state):
    """
    Load the local JSON file, filter recalls by state,
    and return (updated_date, dataframe).
    """

    # 1. Load the JSON data from the local file
    with open(DATA_FILEPATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    # 2. Get last updated date from meta 
    meta = data.get("meta", {})
    updated_str = meta.get("last_updated")
    updated_date = None
    if updated_str:
        try:
            updated_date = datetime.datetime.strptime(updated_str, "%Y-%m-%d").date()
        except ValueError:
            updated_date = None

    # 3. Filter results for the given state
    results = data.get("results", [])
    rows = []

    for item in results:
        if item.get("state") != state:
            continue

        rows.append(
            {
                "Event ID": item.get("event_id", "N/A"),
                "Classification": item.get("classification", "Unknown"),
                "Status": item.get("status", "Unknown"),
                "Distribution Pattern": item.get("distribution_pattern", "N/A"),
                "Reason for Recall": item.get("reason_for_recall", "N/A"),
                "Product Description": item.get("product_description", "N/A"),
                "Recalling Firm": item.get("recalling_firm", "N/A"),
                "Voluntary/Mandated": item.get("voluntary_mandated", "N/A"),
                "State": item.get("state", "N/A"),
                "Report Date": item.get("report_date", "N/A"),
            }
        )

    # 4. Build a DataFrame
    if rows:
        df = pd.DataFrame(rows)
        df = df.set_index("Event ID")
    else:
        df = pd.DataFrame(
            columns=[
                "Event ID",
                "Classification",
                "Status",
                "Distribution Pattern",
                "Reason for Recall",
                "Product Description",
                "Recalling Firm",
                "Voluntary/Mandated",
                "State",
                "Report Date",
            ]
        )

    return updated_date, df
