from paddle_billing import Client, Options, Environment
from settings import settings
from paddle_billing.Resources.Transactions.Operations import CreateTransaction
from paddle_billing.Resources.Transactions.Operations.Create import TransactionCreateItem
from paddle_billing.Entities.Shared.CustomData import CustomData

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
import uvicorn

paddle = Client(
    settings.PADDLE_API_SECRET_KEY, 
    options=Options(Environment.SANDBOX)
)
class CSPMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        response = await call_next(request)
        response.headers["Content-Security-Policy"] = (
            "default-src 'self' https:; "
            "script-src 'self' 'unsafe-inline' https:; "
            "frame-src 'self' https:; "
            "frame-ancestors 'self' http: https:; "
            "connect-src 'self' https:; "
            "style-src 'self' 'unsafe-inline' https:"
        )
        return response

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
    ],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

app.add_middleware(CSPMiddleware)

def create_transaction(user_id: str = "1"):
    """
    Создаёт транзакцию через Paddle API
    Возвращает: transaction_id и checkout.url
    """
    items = [
        TransactionCreateItem(
            price_id=settings.PRICE_ID,
            quantity=1,
        )
    ]
    
    operation = CreateTransaction(
        items=items,
        custom_data=CustomData({'user_id': user_id})
    )
    
    transaction = paddle.transactions.create(operation)
    
    return {
        'transaction_id': transaction.id,
        'checkout_url': transaction.checkout.url
    }


@app.get("/")
async def health():
    """Проверка здоровья сервера"""
    return {"status": "ok", "message": "Paddle server running"}

@app.get("/pay")
async def payment():
    """
    Создаёт транзакцию и возвращает transaction_id
    Frontend использует этот ID для открытия Paddle Checkout
    """
    try:
        # Создаём транзакцию
        result = create_transaction(user_id="1")
        
        return {
            "transaction_id": result['transaction_id'],
            "checkout_url": result['checkout_url'] 
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Error creating transaction: {str(e)}"
        )

@app.get("/debug")
async def debug():
    """Для отладки - показывает текущие настройки"""
    return {
        "paddle_api_key": "***hidden***",
        "price_id": settings.PRICE_ID,
        "environment": "SANDBOX"
    }

if __name__ == "__main__":
    uvicorn.run(
        app="main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )    