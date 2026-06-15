"""notification-service — consumes OrderCreated events (toy)."""


def on_order_created(event):
    return event["order_id"]
