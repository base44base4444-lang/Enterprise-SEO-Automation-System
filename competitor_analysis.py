# seo_automation/competitor_analysis.py
import json
import os
from collections import Counter
from seo_automation.models import ProductInput, ProductOutput
from seo_automation.analyzer import analyze_intent, extract_keywords
from seo_automation.optimizer import optimize_product
import csv

COMPETITORS_DIR = "competitors/"
OUTPUT_JSON = "competitor_report.json"
OUTPUT_CSV = "competitor_report.csv"

def analyze_competitors():
    all_reports = []
    csv_rows = []

    if not os.path.exists(COMPETITORS_DIR):
        print(f"Directory '{COMPETITORS_DIR}' not found.")
        return

    for filename in os.listdir(COMPETITORS_DIR):
        if filename.endswith(".json"):
            path = os.path.join(COMPETITORS_DIR, filename)
            try:
                with open(path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                
                competitor_name = data.get("competitor_name", "Unknown")
                products = data.get("products", [])
                
                for item in products:
                    # Ensure price is present if missing, to avoid validation error if model requires it
                    if "price" not in item:
                        item["price"] = 0.0
                        
                    product = ProductInput(**item)
                    intent = analyze_intent(product)
                    keywords = extract_keywords(product)
                    optimized = optimize_product(product, intent, keywords)

                    report_entry = {
                        "competitor": competitor_name,
                        "product_name": product.name,
                        "buyer_intent": intent,
                        "keywords": keywords,
                        "optimized_title": optimized.optimized_title,
                        "seo_description": optimized.seo_description
                    }
                    all_reports.append(report_entry)

                    csv_rows.append([
                        competitor_name,
                        product.name,
                        intent,
                        ", ".join(keywords),
                        optimized.optimized_title,
                        optimized.seo_description
                    ])
            except Exception as e:
                print(f"Error processing {filename}: {e}")

    # حفظ JSON
    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(all_reports, f, ensure_ascii=False, indent=2)
    
    # حفظ CSV
    with open(OUTPUT_CSV, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Competitor", "Product Name", "Buyer Intent", "Keywords", "Optimized Title", "SEO Description"])
        writer.writerows(csv_rows)

    print(f"Competitor analysis reports generated: {OUTPUT_JSON}, {OUTPUT_CSV}")

if __name__ == "__main__":
    analyze_competitors()
