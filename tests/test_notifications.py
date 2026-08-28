from notifications import demo_should_force_flake, send_notification_batch


def test_send_notification_batch_delivers_all():
    order_ids = [f"order-{i}" for i in range(50)]

    if demo_should_force_flake():
        # Recording-day override: collapse the stagger so every worker
        # thread races on the same window, making the real race condition
        # in notifications.py manifest reliably instead of intermittently.
        order_ids = order_ids * 4  # more contention on the shared list

    delivered = send_notification_batch(order_ids)
    assert len(delivered) == len(order_ids)
