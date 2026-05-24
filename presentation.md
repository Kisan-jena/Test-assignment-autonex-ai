# Paint Shop Simulation Presentation

## 1. Problem Introduction
The car paint shop is experiencing operational delays and bottlenecks. The goal of this project is to simulate the car flow through the shop to identify congestion points, analyze resource utilization, and understand the impact of arrival rates versus processing times.

## 2. Simulation Model
The model is built using Python's `simpy` framework and runs for a standard 8-hour shift (480 minutes). Cars continue to be processed after the shift ends if they are already in the system.
- **Arrival Rate**: 1 car every 8–12 minutes.
- **Stations**:
  - **Cleaning**: 1 machine (Takes 15–20 minutes)
  - **Primer**: 2 machines (Takes 25–35 minutes)
  - **Painting**: 1 machine (Takes 30–40 minutes)

## 3. Results
- **Throughput**: ~48 cars processed per shift.
- **Cleaning Station**: Utilization ~47%, wait times climb over time as arrivals (10 min avg) outpace processing (17.5 min avg).
- **Primer Station**: Utilization ~40%, wait times are negligible due to having 2 machines handling the load effectively.
- **Painting Station**: Utilization ~97%+. A massive bottleneck forms here because a single machine takes ~35 minutes per car, causing queue lengths of 20+ cars and skyrocketing average wait times (~400+ minutes).

## 4. Conclusion
The current line is severely unbalanced. While the Primer station has excess capacity, the system is fundamentally bottlenecked by the Painting station, and secondarily by the Cleaning station. The system cannot sustain the current arrival rate without unbounded queue growth.

## 5. Optimization Ideas
- **Add Painting Capacity**: Adding a second Painting machine would drastically reduce the bottleneck and align its throughput with the Primer station.
- **Add Cleaning Capacity**: A second Cleaning machine would prevent the initial queue buildup at the start of the line.
- **Process Optimization**: Investigate if the painting process duration can be reduced via newer technology.
- **Limit Intakes**: Throttle the inter-arrival times or limit shift intake to match the slowest bottleneck's capacity to prevent excessive queueing.