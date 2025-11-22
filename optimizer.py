# seo_automation/optimizer.py
from typing import List
from .models import ProductInput, ProductOutput, OptimizedImage

def generate_title(product: ProductInput, keywords: List[str]) -> str:
    """
    Generates an SEO-optimized title (<=60 chars recommended)
    Format: Name | Category - Main Keyword
    """
    main_keyword = keywords[0] if keywords else ""
    title = f"{product.name} | {product.category or ''}"
    if main_keyword and main_keyword.lower() not in title.lower():
        title += f" - {main_keyword}"
    return title[:60]

def generate_description(product: ProductInput, keywords: List[str]) -> str:
    """
    Generates an SEO-friendly long description
    """
    kw_str = ", ".join(keywords[:3])
    desc = f"Discover the best {product.name} in {product.category or 'products'}. "
    if product.specifications:
        specs = ", ".join(list(product.specifications.keys())[:3])
        desc += f"Features include: {specs}. "
    if kw_str:
        desc += f"Perfect for those looking for {kw_str}. "
    desc += product.description or ""
    return desc

def generate_short_description(product: ProductInput) -> str:
    """
    Generates a short description suitable for listings
    """
    return f"Buy {product.name} now. Top quality {product.category or 'products'} at {product.price}."

def generate_bullet_points(product: ProductInput) -> List[str]:
    """
    Generates key selling points from specifications
    """
    points = [f"High quality {product.name}"]
    for k, v in list(product.specifications.items())[:4]:
        points.append(f"{k}: {v}")
    return points

def optimize_images(product: ProductInput, keywords: List[str]) -> List[OptimizedImage]:
    """
    Adds SEO-friendly alt text to images
    """
    optimized = []
    main_kw = keywords[0] if keywords else product.name
    for i, img_url in enumerate(product.images):
        alt = f"{product.name} {main_kw} view {i+1}"
        optimized.append(OptimizedImage(url=img_url, alt_text=alt))
    return optimized

def optimize_product(product: ProductInput, intent: str, keywords: List[str]) -> ProductOutput:
    """
    Full product optimization pipeline
    """
    title = generate_title(product, keywords)
    desc = generate_description(product, keywords)
    short_desc = generate_short_description(product)
    bullets = generate_bullet_points(product)
    imgs = optimize_images(product, keywords)
    
    return ProductOutput(
        id=getattr(product, "id", None),
        optimized_title=title,
        seo_description=desc,
        short_description=short_desc,
        bullet_points=bullets,
        keywords=keywords,
        meta_title=title,
        meta_description=desc[:160],  # standard meta length
        suggested_category=product.category or "",
        suggested_tags=keywords,
        optimized_images=imgs,
        buyer_intent=intent,
        warnings=[]
    )
