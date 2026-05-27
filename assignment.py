# Python Assignment – Mystery Delivery System

import json
import math
import os
import random
import csv

# Function to calculate Euclidean distance

def calculate_distance(point1, point2):
    x1, y1 = point1
    x2, y2 = point2
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def run_delivery_system(input_file, output_file):

    # Read JSON file
    with open(input_file, "r") as file:
        data = json.load(file)

    warehouses = data["warehouses"]
    agents = data["agents"]
    packages = data["packages"]

    # Handle both formats:

    if isinstance(warehouses, list):
        warehouse_map = {w["id"]: w["location"] for w in warehouses}
    else:
        warehouse_map = warehouses

    if isinstance(agents, list):
        agent_map = {a["id"]: a["location"] for a in agents}
    else:
        agent_map = agents

    # Initialize report for all agents
    report = {}
    for agent_id in agent_map:
        report[agent_id] = {
            "packages_delivered": 0,
            "total_distance": 0
        }

    # Assign packages to nearest agent
    for package in packages:

        # Handle both warehouse key names
        warehouse_key = package.get("warehouse_id") or package.get("warehouse")
        warehouse_location = warehouse_map[warehouse_key]

        nearest_agent = None
        minimum_distance = float("inf")

        # Find nearest agent to warehouse
        for agent_id, agent_location in agent_map.items():
            distance = calculate_distance(agent_location, warehouse_location)
            if distance < minimum_distance:
                minimum_distance = distance
                nearest_agent = agent_id

        # Delivery distance: warehouse → destination
        destination = package["destination"]
        pickup_to_delivery = calculate_distance(warehouse_location, destination)

        # Total distance: agent→warehouse + warehouse→destination
        total_distance = minimum_distance + pickup_to_delivery
        
        # Random delivery delay
        delay = random.randint(1, 10)
        print(f"{nearest_agent} delivered package with delay of {delay} minutes")

        report[nearest_agent]["packages_delivered"] += 1
        report[nearest_agent]["total_distance"] += total_distance

    # Calculate avg distance per package
    for agent_id in report:
        delivered = report[agent_id]["packages_delivered"]
        distance = report[agent_id]["total_distance"]

        efficiency = distance / delivered if delivered > 0 else 0

        report[agent_id]["total_distance"] = round(distance, 2)
        report[agent_id]["avg_distance_per_package"] = round(efficiency, 2)

    # Find best agent (lowest avg distance per package)
    best_agent = None
    best_efficiency = float("inf")

    for agent_id in report:
        if report[agent_id]["packages_delivered"] > 0:
            if report[agent_id]["avg_distance_per_package"] < best_efficiency:
                best_efficiency = report[agent_id]["avg_distance_per_package"]
                best_agent = agent_id

    report["best_agent"] = best_agent

    # Save report
    with open(output_file, "w") as f:
        json.dump(report, f, indent=4)
        
    # Export top performer to CSV
    with open("top_performer.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Best Agent"])
        writer.writerow([best_agent])
    return report


#  Run on base_case 
print("\n========== base_case ==========")
report = run_delivery_system("base_case.json", "report.json")
for agent, details in report.items():
    print(agent, ":", details)

# Run on all test cases
test_folder = "Python Assignment(Delivery System Test Cases)"

for i in range(1, 11):
    input_file = os.path.join(test_folder, f"test_case_{i}.json")
    output_file = f"report_test_{i}.json"

    print(f"\n========== Test Case {i} ==========")
    report = run_delivery_system(input_file, output_file)
    for agent, details in report.items():
        print(agent, ":", details)
# ASCII Visualization

print("\nDelivery Visualization\n")

for agent in report:

    if agent != "best_agent":

        count = report[agent]["packages_delivered"]

        print(agent, ":" , "*" * count)