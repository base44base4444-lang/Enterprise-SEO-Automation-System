import json
import sys
import os
from typing import List, Union
from seo_automation.models import ProductInput, ProductOutput
from seo_automation.analyzer import analyze_intent, extract_keywords
from seo_automation.optimizer import optimize_product
from seo_automation.report_generator import generate_report, export_report_csv

def process_product(data: dict) -> dict:
    try:
        # Validate input
        # Ensure price is present
        if "price" not in data:
            data["price"] = 0.0
            
        product = ProductInput(**data)
        
        # Analyze
        intent = analyze_intent(product)
        keywords = extract_keywords(product)
        
        # Optimize
        optimized_product = optimize_product(product, intent, keywords)
        
        # Return as dict (json-compatible)
        return optimized_product.model_dump(mode='json')
    except Exception as e:
        print(f"Error processing product {data.get('name', 'Unknown')}: {e}")
        return {"error": str(e), "input_data": data}

def process_store_products(input_file: str, output_file: str):
    """
    Processes products from an input file and saves optimized results to an output file.
    Also generates reports.
    """
    if not os.path.exists(input_file):
        print(f"Error: Input file '{input_file}' not found.")
        return

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            raw_data = json.load(f)
            
        if isinstance(raw_data, list):
            output_data = [process_product(item) for item in raw_data]
        elif isinstance(raw_data, dict):
            output_data = process_product(raw_data)
        else:
            print("Error: Input JSON must be a list or an object.")
            return

        # Filter out errors
        valid_output = [item for item in output_data if "error" not in item] if isinstance(output_data, list) else (output_data if "error" not in output_data else [])

        # Ensure directory exists
        os.makedirs(os.path.dirname(output_file), exist_ok=True)

        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(valid_output, f, indent=2, ensure_ascii=False)
            
        print(f"Successfully processed {input_file} -> {output_file}")

        # --- Reporting ---
        # Convert dicts back to objects for reporting
        product_objects = []
        data_list = valid_output if isinstance(valid_output, list) else [valid_output]
        
        for item in data_list:
            product_objects.append(ProductOutput(**item))
            
        # Generate report file name based on output file
        report_file = output_file.replace(".json", "_report.json")
        csv_file = output_file.replace(".json", "_export.csv")
        
        generate_report(product_objects, report_file)
        export_report_csv(product_objects, csv_file)
        
    except Exception as e:
        print(f"An error occurred processing {input_file}: {e}")
        import traceback
        traceback.print_exc()

def main():
    input_file = "input.json"
    output_file = "output.json"
    
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    if len(sys.argv) > 2:
        output_file = sys.argv[2]
        
    process_store_products(input_file, output_file)

if __name__ == "__main__":
    main()
