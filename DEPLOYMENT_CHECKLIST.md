# Deployment Checklist

Before setting `ENABLE_REAL_API = True` in `pipeline_manager.py`, please review the following:

## 1. Configuration (`staff.json`)
- [ ] **API Keys**: Ensure all `api_key` fields are valid and have the necessary permissions (Read Products, Write Products).
- [ ] **API URLs**: Verify the `api_url` endpoints are correct for each platform (e.g., `https://api.salla.dev/...`).
- [ ] **Store IDs**: Ensure `id`s are unique and descriptive (used for file naming).

## 2. API Logic (`api_integration.py`)
- [ ] **Platform Specifics**: The current code is generic. You may need to customize `fetch_products_from_store` to handle pagination or specific response structures for Salla/Zed/WooCommerce.
- [ ] **Field Mapping**: Ensure the JSON returned by the API maps correctly to `ProductInput` (e.g., does the API return `name` or `title`? `price` as string or number?).

## 3. Content Quality (`optimizer.py`)
- [ ] **Templates**: Review `generate_title` and `generate_description`. Do they match your brand voice?
- [ ] **Language**: Ensure the logic handles Arabic/English as expected for your specific products.

## 4. Safety
- [ ] **Backup**: Always backup your product data before running the automation for the first time.
- [ ] **Dry Run**: Run the pipeline with `ENABLE_REAL_API = False` first to generate `stores_output/` files and review the `_seo.json` files to see exactly what *would* be sent to the API.

## 5. Monitoring
- [ ] **Logs**: Watch the console output for `[API Error]` messages.
- [ ] **Dashboard**: Check `dashboard_data/` after the run to ensure stats look correct.
