# pylint: disable=missing-function-docstring

import simpy
import random

from config.settings import (
    SHIFT_DURATION,
    ARRIVAL_MIN,
    ARRIVAL_MAX,
    CLEANING_MIN,
    CLEANING_MAX,
    PRIMER_MIN,
    PRIMER_MAX,
    PAINTING_MIN,
    PAINTING_MAX,
)
from metrics import metrics, print_metrics
from monitor import check_queue_alert, print_alerts


def process_car(env, car_id, cleaning_station, primer_station, painting_station):
    system_entry_time = env.now
    print(f"\n[T={env.now:.1f}] Car {car_id} ARRIVED at system")

    # STATION 1 : CLEANING
    arrival_to_cleaning = env.now
    metrics["Cleaning"]["max_queue"] = max(
        metrics["Cleaning"]["max_queue"], len(cleaning_station.queue) + 1
    )

    print(
        f"[T={env.now:.1f}] Car {car_id} waiting for CLEANING (queue: {len(cleaning_station.queue)})"
    )
    check_queue_alert(env, "Cleaning", cleaning_station)

    with cleaning_station.request() as request:

        # Wait until machine becomes available
        yield request

        wait_time = env.now - arrival_to_cleaning
        metrics["Cleaning"]["wait_times"].append(wait_time)

        print(f"[T={env.now:.1f}] Car {car_id} started CLEANING")

        cleaning_time = random.uniform(CLEANING_MIN, CLEANING_MAX)
        metrics["Cleaning"]["busy_time"] += cleaning_time

        yield env.timeout(cleaning_time)

        print(f"[T={env.now:.1f}] Car {car_id} finished CLEANING → moving to PRIMER")

    # STATION 2 : PRIMER
    arrival_to_primer = env.now
    metrics["Primer"]["max_queue"] = max(
        metrics["Primer"]["max_queue"], len(primer_station.queue) + 1
    )

    print(
        f"[T={env.now:.1f}] Car {car_id} waiting for PRIMER (queue: {len(primer_station.queue)})"
    )
    check_queue_alert(env, "Primer", primer_station)

    with primer_station.request() as request:

        yield request

        wait_time = env.now - arrival_to_primer
        metrics["Primer"]["wait_times"].append(wait_time)

        print(f"[T={env.now:.1f}] Car {car_id} started PRIMER")

        primer_time = random.uniform(PRIMER_MIN, PRIMER_MAX)
        metrics["Primer"]["busy_time"] += primer_time

        yield env.timeout(primer_time)

        print(f"[T={env.now:.1f}] Car {car_id} finished PRIMER → moving to PAINTING")

    # STATION 3 : PAINTING
    arrival_to_painting = env.now
    metrics["Painting"]["max_queue"] = max(
        metrics["Painting"]["max_queue"], len(painting_station.queue) + 1
    )

    print(
        f"[T={env.now:.1f}] Car {car_id} waiting for PAINTING (queue: {len(painting_station.queue)})"
    )
    check_queue_alert(env, "Painting", painting_station)

    with painting_station.request() as request:

        yield request

        wait_time = env.now - arrival_to_painting
        metrics["Painting"]["wait_times"].append(wait_time)

        print(f"[T={env.now:.1f}] Car {car_id} started PAINTING")

        painting_time = random.uniform(PAINTING_MIN, PAINTING_MAX)
        metrics["Painting"]["busy_time"] += painting_time

        yield env.timeout(painting_time)

        print(f"[T={env.now:.1f}] Car {car_id} finished PAINTING")

    # CAR EXIT
    system_exit_time = env.now
    total_system_time = system_exit_time - system_entry_time
    metrics["system_times"].append(total_system_time)
    metrics["cars_completed"] += 1

    print(
        f"[T={env.now:.1f}] Car {car_id} EXITED system (total time: {total_system_time:.1f} min)"
    )


# CAR GENERATOR
def generate_cars(env, cleaning_station, primer_station, painting_station):
    car_id = 1
    # Generate cars only during shift time if, env.npw i.e time if it is more than 48- then it will stop.
    while env.now < SHIFT_DURATION:

        # Start a new car process , car enters into factpry or shop
        env.process(
            process_car(env, car_id, cleaning_station, primer_station, painting_station)
        )

        # Random inter-arrival time b/w two cars, first time cars arrives
        inter_arrival_time = random.uniform(ARRIVAL_MIN, ARRIVAL_MAX)

        # next car will genarte after 1 arrival time
        yield env.timeout(inter_arrival_time)

        car_id += 1


# RUN SIMULATION


def run_simulation():
    print("\n=== REAL-TIME MONITOR STARTED ===\n")
    # Create simulation environment
    env = simpy.Environment()

    # assign resources
    cleaning_station = simpy.Resource(env, capacity=1)
    primer_station = simpy.Resource(env, capacity=2)
    painting_station = simpy.Resource(env, capacity=1)

    # initilaizing process of simulation
    env.process(generate_cars(env, cleaning_station, primer_station, painting_station))
    env.run()

    print("\n[T=480+] All in-progress cars completing...")

    total_simulation_time = env.now
    print_metrics(total_simulation_time)
    print_alerts()
