"""gateway — calls order-service. Depends on OrderRequest fields and REST 'total'."""


def place_order(customer_id, item_id, qty):
    # gRPC OrderRequest: customer_id, item_id, quantity
    request = {"customer_id": customer_id, "item_id": item_id, "quantity": qty}
    return request


def show_order_total(order_json):
    # REST GET /orders/{id} response field 'total'
    return order_json["total"]
