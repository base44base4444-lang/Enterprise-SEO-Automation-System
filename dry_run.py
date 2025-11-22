import json
import os
from seo_automation.store_manager import StoreManager
from seo_automation.main import process_store_products

class DryRunManager:
    def __init__(self, staff_file="staff.json"):
        self.store_manager = StoreManager(staff_file)
        self.staff_data = self.store_manager.get_all_employees()

    def run(self):
        print("Starting SEO Automation DRY RUN (No API Calls)...")
        
        # Ensure directories exist
        os.makedirs("stores_input", exist_ok=True)
        os.makedirs("stores_output", exist_ok=True)
        os.makedirs("dashboard_data", exist_ok=True)

        for employee in self.staff_data:
            emp_name = employee["name"]
            emp_id = employee["id"]
            print(f"\nProcessing Employee: {emp_name} ({emp_id})")
            
            # Stats container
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
                print(f"  - Store: {store_name} ({store_id})")
                
                input_file = f"stores_input/{store_id}_products.json"
                output_file = f"stores_output/{store_id}_seo.json"
                report_file = f"stores_output/{store_id}_seo_report.json"

                # Check for input file
                if not os.path.exists(input_file):
                    print(f"    Input file not found: {input_file}")
                    print(f"    -> Creating dummy data for dry run...")
                    self._create_dummy_input(input_file, store_name)

                # Run Processing (SEO + Reports)
                print(f"    -> Running optimization...")
                process_store_products(input_file, output_file)

                # Collect Stats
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
                
                print(f"    -> Store processed. Output: {output_file}")

            # Save Dashboard Data
            dash_file = f"dashboard_data/employee_{emp_id}_dashboard.json"
            with open(dash_file, 'w', encoding='utf-8') as f:
                json.dump(employee_stats, f, indent=2, ensure_ascii=False)
            print(f"  -> Dashboard data saved: {dash_file}")

        print("\nDry Run Completed Successfully!")

    def _create_dummy_input(self, filepath, store_name):
        """Creates a sample input file for testing purposes."""
        data = [
            {
                "id": "prod_dry_001",
                "name": f"Dry Run Product for {store_name}",
                "description": "This is a test product for dry run verification.",
                "price": 99.99,
                "category": "Test",
                "images": ["https://example.com/dryrun.jpg"],
                "specifications": {"Status": "Test"}
            }
        ]
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)

if __name__ == "__main__":
    manager = DryRunManager()
    manager.run()
