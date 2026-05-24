# pylint: disable=missing-function-docstring

QUEUE_ALERT_LIMIT = 3

# =========================================================
# ALERT TRACKER
# =========================================================

alerts_triggered = 0

# =========================================================
# ALERT FUNCTION
# =========================================================


def check_queue_alert(env, station_name, station_resource):
    global alerts_triggered
    queue_length = len(station_resource.queue)

    if queue_length > QUEUE_ALERT_LIMIT:
        alerts_triggered += 1
        print(
            f"\nALERT: Queue at {station_name} "
            f"has {queue_length} cars waiting "
            f"at time {env.now:.1f}"
        )


def print_alerts():
    print(f"\nTotal queue alerts triggered: {alerts_triggered}")
    print("=== MONITORING COMPLETED ===")
