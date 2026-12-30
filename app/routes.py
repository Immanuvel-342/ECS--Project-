from fastapi import APIRouter

from app.models import Product

router = APIRouter()
products = [Product(id=1, name="Rice", price=60.0)]


@router.get("/products")
def list_products():
    return products
