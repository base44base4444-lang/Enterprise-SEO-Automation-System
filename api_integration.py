import requests
import json
from typing import List, Dict, Optional

def fetch_products_from_store(api_url: str, api_key: str) -> List[Dict]:
    """
    Fetches products from the store API.
    """
    try:
        # This is a generic implementation. 
        # Real implementation depends on the specific platform (Salla, Zed, WooCommerce)
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        print(f"    [API] Fetching products from {api_url}...")
        
        # Mocking response for demonstration if URL contains 'mock' or 'dev'
        if "mock" in api_url or "dev" in api_url:
            return [] # Return empty list or mock data if needed, but pipeline handles dummy creation
            
        response = requests.get(api_url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            return response.json()
        else:
            print(f"    [API Error] Fetch failed: {response.status_code} - {response.text}")
            return []
            
    except Exception as e:
        print(f"    [API Error] Exception during fetch: {e}")
        return []

def push_product_update(api_url: str, api_key: str, product_id: str, update_data: Dict) -> bool:
    """
    Pushes updated SEO data to the store API.
    """
    try:
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        update_endpoint = f"{api_url}/{product_id}"
        
        print(f"    [API] Updating product {product_id}...")
        
        # Mocking
        if "mock" in api_url or "dev" in api_url:
            print(f"    [API Mock] Update sent successfully.")
            return True

        response = requests.put(update_endpoint, headers=headers, json=update_data, timeout=10)
        
        if response.status_code == 200:
            print(f"    [API] Update successful.")
            return True
        else:
            print(f"    [API Error] Update failed: {response.status_code} - {response.text}")
            return False
            
    except Exception as e:
        print(f"    [API Error] Exception during update: {e}")
        return False
