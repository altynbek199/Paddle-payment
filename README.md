# Payment Link Generator (Paddle)

Генерирует ссылку на оплату через Paddle Billing API.

## Установка

```bash
pip install -r requirements.txt
```

## Конфигурация

Создай `.env` файл в корне проекта:

```
PADDLE_API_SECRET_KEY=твой_секретный_ключ_paddle
PRICE_ID=твой_айди_цены_из_paddle
```

**Где взять:**
- `PADDLE_API_SECRET_KEY` - в Paddle Dashboard → Settings → API Keys (secret key)
- `PRICE_ID` - в Paddle Dashboard → Products → Prices → скопировать ID нужной цены

## Как это работает

1. Код подключается к Paddle API с твоим secret key
2. Создает транзакцию с указанной ценой
3. Возвращает checkout ссылку для оплаты

## Запуск

```bash
python main.py
```

Выведет ссылку для оплаты.
