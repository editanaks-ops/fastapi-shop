import json

from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from .. import models, database

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


def get_cart(request: Request) -> dict:
    cart = request.cookies.get("cart", "{}")
    try:
        return json.loads(cart)
    except json.JSONDecodeError:
        return {}


def get_cart_count(request: Request) -> int:
    cart = get_cart(request)
    return sum(cart.values())


@router.get("/", response_class=HTMLResponse)
async def read_home(request: Request, db: Session = Depends(database.get_db)):
    products = db.query(models.Product).all()
    cart_count = get_cart_count(request)

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"products": products, "cart_count": cart_count}
    )


@router.get("/catalog", response_class=HTMLResponse)
async def read_catalog(request: Request, db: Session = Depends(database.get_db)):
    products = db.query(models.Product).all()
    cart_count = get_cart_count(request)

    return templates.TemplateResponse(
        request=request,
        name="catalog.html",
        context={"products": products, "cart_count": cart_count}
    )


@router.get("/cart", response_class=HTMLResponse)
async def read_cart(request: Request, db: Session = Depends(database.get_db)):
    cart = get_cart(request)

    if cart:
        ids = [int(product_id) for product_id in cart.keys()]
        products = db.query(models.Product).filter(models.Product.id.in_(ids)).all()

        cart_items = []
        for product in products:
            quantity = cart.get(str(product.id), 0)
            cart_items.append({
                "product": product,
                "quantity": quantity,
                "total": product.price * quantity
            })
    else:
        cart_items = []

    total_sum = sum(item["total"] for item in cart_items)

    return templates.TemplateResponse(
        request=request,
        name="cart.html",
        context={
            "cart_items": cart_items,
            "total_sum": total_sum
        }
    )


@router.post("/cart/add/{product_id}")
async def add_to_cart(product_id: int, request: Request):
    cart = get_cart(request)
    product_id_str = str(product_id)

    if product_id_str in cart:
        cart[product_id_str] += 1
    else:
        cart[product_id_str] = 1

    response = JSONResponse(content={"message": "Product added to cart"})
    response.set_cookie(key="cart", value=json.dumps(cart))
    return response
@router.get("/cart/clear")
async def clear_cart():
    response = JSONResponse(content={"message": "Cart cleared"})
    response.delete_cookie("cart")
    return response