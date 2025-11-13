from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings
from django.utils.html import strip_tags


def send_stock_alert_email(product):
    """
    Send email alert when product stock is low
    """
    subject = f'Alerta de Stock Bajo - {product.name}'
    html_message = render_to_string('emails/stock_alert.html', {
        'product': product,
        'site_name': 'Minimarket México'
    })
    plain_message = strip_tags(html_message)

    try:
        send_mail(
            subject,
            plain_message,
            settings.DEFAULT_FROM_EMAIL,
            [settings.ADMIN_EMAIL],  # Configure this in settings
            html_message=html_message,
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Error sending stock alert email: {e}")
        return False


def send_order_confirmation_email(order):
    """
    Send order confirmation email to customer
    """
    subject = f'Confirmación de Pedido #{order.id} - Minimarket México'
    html_message = render_to_string('emails/order_confirmation.html', {
        'order': order,
        'site_name': 'Minimarket México'
    })
    plain_message = strip_tags(html_message)

    try:
        send_mail(
            subject,
            plain_message,
            settings.DEFAULT_FROM_EMAIL,
            [order.customer.email],
            html_message=html_message,
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Error sending order confirmation email: {e}")
        return False


def send_order_status_update_email(order):
    """
    Send email when order status is updated
    """
    subject = f'Actualización de Pedido #{order.id} - {order.get_status_display()}'
    html_message = render_to_string('emails/order_status_update.html', {
        'order': order,
        'site_name': 'Minimarket México'
    })
    plain_message = strip_tags(html_message)

    try:
        send_mail(
            subject,
            plain_message,
            settings.DEFAULT_FROM_EMAIL,
            [order.customer.email],
            html_message=html_message,
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Error sending order status update email: {e}")
        return False
