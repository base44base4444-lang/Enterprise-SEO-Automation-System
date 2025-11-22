# seo_automation/report_generator.py
import json
import csv
from collections import Counter
from datetime import datetime
from typing import List
from seo_automation.models import ProductOutput

def generate_report(products: List[ProductOutput], output_file="seo_report.json"):
    total_products = len(products)
    # Assuming a product is 'optimized' if it has a title and description populated
    optimized_products = [p for p in products if p.optimized_title and p.seo_description]
    
    products_needing_review = [
        {
            "id": getattr(p, "id", None),
            "name": p.optimized_title or "N/A",
            "issue": "Missing title or description" if not p.optimized_title or not p.seo_description else ""
        }
        for p in products if not p.optimized_title or not p.seo_description
    ]

    # Add warnings from the product object itself if any
    for p in products:
        if p.warnings:
            products_needing_review.append({
                "id": getattr(p, "id", None),
                "name": p.optimized_title,
                "issue": "; ".join(p.warnings)
            })

    # Deduplicate products needing review based on ID or Name
    seen = set()
    unique_review_products = []
    for item in products_needing_review:
        key = item["id"] if item["id"] else item["name"]
        if key not in seen:
            seen.add(key)
            unique_review_products.append(item)

    # Collect all keywords
    all_keywords = []
    for p in optimized_products:
        all_keywords.extend(p.keywords)
    top_keywords = [kw for kw, _ in Counter(all_keywords).most_common(10)]

    seo_recommendations = [
        "زيادة طول وصف بعض المنتجات",
        "إضافة alt text للصور المفقودة",
        "تحسين Meta Description للمنتجات الجديدة"
    ]

    report = {
        "report_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_products": total_products,
        "optimized_products": len(optimized_products),
        "products_needing_review": unique_review_products,
        "top_keywords": top_keywords,
        "seo_recommendations": seo_recommendations
    }

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    print(f"SEO report generated: {output_file}")

def export_report_csv(products: List[ProductOutput], filename: str = "seo_products_export.csv"):
    """
    Exports product data to CSV for Sheets/Excel.
    """
    if not products:
        return

    fieldnames = [
        "id", "optimized_title", "seo_description", "short_description", 
        "meta_title", "meta_description", "keywords", "suggested_tags", "buyer_intent"
    ]
    
    try:
        with open(filename, 'w', newline='', encoding='utf-8-sig') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for p in products:
                row = p.model_dump(include=set(fieldnames))
                # Flatten lists for CSV
                row["keywords"] = ", ".join(row["keywords"])
                row["suggested_tags"] = ", ".join(row["suggested_tags"])
                writer.writerow(row)
        print(f"Report exported to {filename}")
    except Exception as e:
        print(f"Error exporting CSV: {e}")
