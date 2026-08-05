from fastapi_mail import ConnectionConfig, FastMail, MessageSchema 
from app.models.order import OrderItem, Order




conf = ConnectionConfig(
    MAIL_USERNAME="hemangiahir29@gmail.com",
    MAIL_PASSWORD="uydrqgfepmyakuen", #your app password
    MAIL_FROM="hemangiahir29@gmail.com",
    MAIL_SERVER="smtp.gmail.com",
    MAIL_PORT=587,
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
)

# order create send email
async def send_order_email(customer_email: str, order):

    product_details = ""
    
    for item in order.items:
        product_details += (
            f"Product: {item.product.name}\n"
            f"SKU: {item.sku}\n"
            f"Quantity: {item.quantity}\n"
            f"Price: ₹{item.price}\n\n"
        )

    body = f"""
Hello {order.customer_name},

Thank you for your order.

Order ID: {order.id}

Products:
{product_details}

Subtotal: ₹{order.subtotal}
Discount: ₹{order.discount}
Final Total: ₹{order.final_total}

Your order has been confirmed.

Thank you.
"""

    message = MessageSchema(
        subject="Order Confirmation",
        recipients=[customer_email],
        body=body,
        subtype="plain",
    )

    fm = FastMail(conf)
    await fm.send_message(message)




# Cancel order send mail
async def  send_order_cancel_email(
        customer_email:str,
        order_id:int,
):
    message = MessageSchema(
        subject= f"Order {order_id} cancelled",
        recipients=[customer_email],
        body=f"""
Hello,

your order {order_id} has been cancelled successfully

Thank you
""",
        subtype="plain",
    )
  
    fm= FastMail(conf)
    await fm.send_message(message)




