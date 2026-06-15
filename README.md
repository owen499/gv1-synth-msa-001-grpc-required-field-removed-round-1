# toy-msa monorepo

Services: gateway, order-service, payment-service, notification-service.
gateway calls order-service (gRPC + REST). payment-service charges orders.
notification-service consumes OrderCreated events.
