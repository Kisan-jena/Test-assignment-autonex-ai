# pylint: disable=missing-function-docstring

from config.settings import SHIFT_DURATION

metrics = {
    "cars_completed": 0,
    "system_times": [],
    "Cleaning": {"busy_time": 0, "wait_times": [], "max_queue": 0},
    "Primer": {"busy_time": 0, "wait_times": [], "max_queue": 0},
    "Painting": {"busy_time": 0, "wait_times": [], "max_queue": 0},
}


# METRICS REPORT
def print_metrics(total_simulation_time):
    print("\n" + "=" * 50)
    print("PAINT SHOP SIMULATION RESULTS")
    print("=" * 50)

    # ---------------------------------------------
    # THROUGHPUT
    # ---------------------------------------------
    print(f"\nTotal cars completed: {metrics['cars_completed']}")

    # ---------------------------------------------
    # AVG SYSTEM TIME
    # ---------------------------------------------
    if metrics["system_times"]:
        avg_system_time = sum(metrics["system_times"]) / len(metrics["system_times"])
    else:
        avg_system_time = 0
    print(f"Average system time per car: {avg_system_time:.2f} minutes")

    # =====================================================
    # STATION METRICS
    # =====================================================
    for station in ["Cleaning", "Primer", "Painting"]:
        busy_time = metrics[station]["busy_time"]
        if station == "Primer":
            utilization = (busy_time / (2 * total_simulation_time)) * 100
        else:
            utilization = (busy_time / total_simulation_time) * 100

        wait_times = metrics[station]["wait_times"]
        avg_wait_time = sum(wait_times) / len(wait_times) if wait_times else 0

        max_queue = metrics[station]["max_queue"]

        print(f"\nStation ({station}):")
        print(f"- Utilization: {utilization:.2f}%")
        print(f"- Max queue: {max_queue} cars")
        print(f"- Avg wait time: {avg_wait_time:.2f} minutes")
