import json
import os
from typing import List, Dict, Optional

STAFF_FILE = "staff.json"

class StoreManager:
    def __init__(self, config_file: str = STAFF_FILE):
        self.config_file = config_file
        self.data = self._load_config()

    def _load_config(self) -> Dict:
        if not os.path.exists(self.config_file):
            print(f"Warning: Config file '{self.config_file}' not found.")
            return {"employees": []}
        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading config: {e}")
            return {"employees": []}

    def get_all_employees(self) -> List[Dict]:
        return self.data.get("employees", [])

    def get_employee_by_id(self, emp_id: str) -> Optional[Dict]:
        for emp in self.get_all_employees():
            if emp["id"] == emp_id:
                return emp
        return None

    def get_stores_for_employee(self, emp_id: str) -> List[Dict]:
        emp = self.get_employee_by_id(emp_id)
        if emp:
            return emp.get("stores", [])
        return []

    def get_store_by_id(self, store_id: str) -> Optional[Dict]:
        for emp in self.get_all_employees():
            for store in emp.get("stores", []):
                if store["id"] == store_id:
                    return store
        return None

if __name__ == "__main__":
    # Test the manager
    manager = StoreManager()
    employees = manager.get_all_employees()
    print(f"Found {len(employees)} employees.")
    if employees:
        emp = employees[0]
        print(f"Employee: {emp['name']}")
        stores = manager.get_stores_for_employee(emp['id'])
        print(f"Stores: {len(stores)}")
        for s in stores:
            print(f" - {s['name']} ({s['platform']})")
