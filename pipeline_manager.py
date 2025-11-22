import json
import os
from seo_automation.store_manager import StoreManager
from seo_automation.main import process_store_products
from seo_automation.api_integration import fetch_products_from_store, push_product_update

# Set to True to enable real API calls (requires valid keys in staff.json)
ENABLE_REAL_API = False 

class PipelineManager:
    def __init__(self, staff_file="staff.json"):
        self.store_manager = StoreManager(staff_file)
        self.staff_data = self.store_manager.get_all_employees()

    def run(self):
        os.makedirs("stores_input", exist_ok=True)
        os.makedirs("stores_output", exist_ok=True)
        os.makedirs("dashboard_data", exist_ok=True)

        for employee in self.staff_data:
            emp_name = employee["name"]
            emp_id = employee["id"]
            print(f"\nRunning operations for Employee: {emp_name} ({emp_id})")
            
            employee_stats = {
                "employee_id": emp_id,
                "employee_name": emp_name,
                "total_stores": len(employee.get("stores", [])),
                "total_products_managed": 0,
                "total_optimized": 0,
                "alerts": [],
                "stores_summary": []
            }

            for store in employee.get("stores", []):
                store_name = store["name"]
                store_id = store["id"]
                api_url = store.get("api_url")
                api_key = store.get("api_key")
                
                print(f"  - Processing Store: {store_name} ({store_id})")
                
                input_file = f"stores_input/{store_id}_products.json"
                output_file = f"stores_output/{store_id}_seo.json"
                report_file = f"stores_output/{store_id}_seo_report.json"

                # 1️⃣ Fetch Products (API or Local)
                products_data = []
                if ENABLE_REAL_API and api_url and api_key:
                    products_data = fetch_products_from_store(api_url, api_key)
                    if products_data:
                        with open(input_file, 'w', encoding='utf-8') as f:
                            json.dump(products_data, f, indent=2, ensure_ascii=False)
                
                # Fallback to local file if API didn't return data or is disabled
                if not products_data:
                    if os.path.exists(input_file):
                        pass # File exists, use it
                    else:
                        print(f"    Input file not found: {input_file}. Creating dummy data.")
                        self._create_dummy_input(input_file, store_name)

                # 2️⃣ Process & Optimize
                process_store_products(input_file, output_file)

                # 3️⃣ Collect Stats for Dashboard
                if os.path.exists(report_file):
                    with open(report_file, 'r', encoding='utf-8') as f:
                        report = json.load(f)
                        
                    store_stat = {
                        "store_id": store_id,
                        "store_name": store_name,
                        "total_products": report.get("total_products", 0),
                        "optimized": report.get("optimized_products", 0),
                        "needs_review": len(report.get("products_needing_review", []))
                    }
                    employee_stats["stores_summary"].append(store_stat)
                    employee_stats["total_products_managed"] += store_stat["total_products"]
                    employee_stats["total_optimized"] += store_stat["optimized"]
                    
                    if store_stat["needs_review"] > 0:
                        employee_stats["alerts"].append(f"Store {store_name} has {store_stat['needs_review']} products needing review.")

                # 4️⃣ API Upload (Optional / Configurable)
                if ENABLE_REAL_API and api_url and api_key:
                    # Load optimized data
                    if os.path.exists(output_file):
                        with open(output_file, 'r', encoding='utf-8') as f:
                            optimized_products = json.load(f)
                        
                        for prod in optimized_products:
                            # Prepare update payload (simplified)
                            update_payload = {
                                "title": prod.get("optimized_title"),
                                "description": prod.get("seo_description"),
                                "meta_title": prod.get("meta_title"),
                                "meta_description": prod.get("meta_description")
                            }
                            prod_id = prod.get("id")
                            if prod_id:
                                push_product_update(api_url, api_key, prod_id, update_payload)

            # Save Employee Dashboard Data
            dash_file = f"dashboard_data/employee_{emp_id}_dashboard.json"
            with open(dash_file, 'w', encoding='utf-8') as f:
                json.dump(employee_stats, f, indent=2, ensure_ascii=False)
            print(f"  -> Dashboard data generated: {dash_file}")

        print("\nAll operations completed for all employees and stores!")

    def _create_dummy_input(self, filepath, store_name):
        """Creates a sample input file for testing purposes."""
        data = [
            {
                "id": "prod_001",
                "name": f"Sample Product for {store_name}",
                "description": "This is a sample product description.",
                "price": 100.0,
                "category": "General",
                "images": ["https://example.com/sample.jpg"],
                "specifications": {"Color": "Red"}
            }
        ]
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)

if __name__ == "__main__":
    manager = PipelineManager()
    manager.run()
