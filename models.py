# seo_automation/models.py
from typing import List, Dict, Optional
from pydantic import BaseModel, Field, HttpUrl


class ProductInput(BaseModel):
    """
    النموذج الداخل (كما يُستلم من input.json أو من API).
    خلي الحقول الأساسية مطلوبة لأنهم مهمين للـ SEO processing.
    """
    id: Optional[str] = Field(None, description="Product unique identifier (optional)")
    name: str = Field(..., description="Product name/title")
    description: Optional[str] = Field("", description="Full product description (can be empty)")
    price: Optional[float] = Field(0.0, ge=0.0, description="Price (0.0 if unknown)")
    category: Optional[str] = Field(None, description="Product category")
    images: List[HttpUrl] = Field(default_factory=list, description="List of image URLs")
    specifications: Dict[str, str] = Field(default_factory=dict, description="Key-value specs (e.g. color, size)")

    class Config:
        str_strip_whitespace = True
        json_schema_extra = {
            "example": {
                "id": "p001",
                "name": "آيفون 15 برو ماكس 256 جيجا أزرق تيتانيوم",
                "description": "وصف المنتج...",
                "price": 5199.0,
                "category": "جوالات",
                "images": ["https://example.com/img1.jpg"],
                "specifications": {"الشاشة": "6.7 بوصة", "التخزين": "256 جيجابايت"}
            }
        }


class OptimizedImage(BaseModel):
    """
    تمثيل للصورة بعد تحسين الـ alt text أو أي بيانات مضافة.
    """
    url: HttpUrl
    alt_text: str = Field(..., description="SEO-friendly alt text for the image")


class ProductOutput(BaseModel):
    """
    النموذج الذي يُخرج بعد معالجة المنتج — جاهز للإرسال عبر API أو الحفظ في output.json
    """
    id: Optional[str] = Field(None, description="Product id (copied from input if available)")
    optimized_title: str = Field(..., description="SEO optimized title (<= 60 chars recommended)")
    seo_description: str = Field(..., description="Long SEO-friendly description")
    short_description: str = Field(..., description="Compact short description for listings")
    bullet_points: List[str] = Field(default_factory=list, description="Key selling points (up to 5)")
    keywords: List[str] = Field(default_factory=list, description="Extracted/target keywords")
    meta_title: str = Field(..., description="Meta title (<= 60 chars recommended)")
    meta_description: str = Field(..., description="Meta description (<= 160 chars recommended)")
    suggested_category: Optional[str] = Field(None, description="Mapped/suggested category")
    suggested_tags: List[str] = Field(default_factory=list, description="Suggested tags")
    optimized_images: List[OptimizedImage] = Field(default_factory=list, description="Images with alt text")
    buyer_intent: Optional[str] = Field(None, description="Detected buyer intent (Transactional/Informational/...)")
    warnings: List[str] = Field(default_factory=list, description="Optional warnings (e.g. missing specs)")

    class Config:
        str_strip_whitespace = True
