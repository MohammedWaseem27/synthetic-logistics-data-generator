import random
import math
from datetime import date, timedelta

START_DATE = date(2026, 1, 1)
AS_OF_DATE = date(2026, 12, 15)

CITIES = {
    "Hyderabad": (17.3850, 78.4867),
    "Mumbai": (19.0760, 72.8777),
    "Delhi": (28.6139, 77.2090),
    "Bengaluru": (12.9716, 77.5946),
    "Chennai": (13.0827, 80.2707),
    "Kolkata": (22.5726, 88.3639),
    "Pune": (18.5204, 73.8567),
    "Ahmedabad": (23.0225, 72.5714),
    "Jaipur": (26.9124, 75.7873),
    "Lucknow": (26.8467, 80.9462)
}
def generate_customer_id():
    return f"CUST{random.randint(1, 1500):04d}"
def generate_product_category():
    return random.choices(
        [
            "Electronics",
            "Clothing",
            "Furniture",
            "Groceries",
            "Books",
            "Beauty",
            "Sports",
            "Home Appliances"
        ],
        weights=[20, 25, 8, 15, 8, 10, 7, 7]
    )[0]
def generate_location():
    return random.sample(list(CITIES), 2)
def generate_distance(origin, destination):

    lat1, lon1 = map(
        math.radians, CITIES[origin]
    )

    lat2, lon2 = map(
        math.radians, CITIES[destination]
    )

    a = (
        math.sin((lat2 - lat1) / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin((lon2 - lon1) / 2) ** 2
    )

    straight_line = (
        6371 * 2 * math.asin(math.sqrt(min(1, a)))
    )

    return round(straight_line * 1.25)
def generate_weight(category):

    ranges = {
        "Electronics": (0.2, 8),
        "Clothing": (0.2, 3),
        "Furniture": (5, 50),
        "Groceries": (0.5, 15),
        "Books": (0.2, 5),
        "Beauty": (0.1, 3),
        "Sports": (0.5, 12),
        "Home Appliances": (2, 35)
    }

    return round(
        random.uniform(*ranges[category]), 2
    )
def generate_shipping_type():

    return random.choices(
        ["Standard", "Express", "Economy"],
        weights=[55, 25, 20]
    )[0]
def generate_courier():

    couriers = [
        "SwiftRoute",
        "ParcelWave",
        "MetroShip",
        "CargoLink",
        "RapidParcel"
    ]

    return random.choice(couriers)
def generate_transport_mode(distance, shipping_type):

    if distance < 500:
        return "Road"

    if shipping_type == "Express":

        return random.choices(
            ["Road", "Air"],
            weights=[35, 65]
        )[0]

    return random.choices(
        ["Road", "Rail"],
        weights=[70, 30]
    )[0]
def generate_dates(distance, shipping_type, transport_mode):

    order_date = START_DATE + timedelta(
        days=random.randint(
            0, (AS_OF_DATE - START_DATE).days
        )
    )

    planned_dispatch = order_date + timedelta(
        days=random.randint(0, 2)
    )

    daily_distance = {
        "Road": 500,
        "Rail": 700,
        "Air": 2500
    }

    extra_days = {
        "Express": 0,
        "Standard": 1,
        "Economy": 2
    }

    delivery_days = max(
        1,
        math.ceil(
            distance / daily_distance[transport_mode]
        )
    )

    delivery_days += extra_days[shipping_type]

    expected_date = planned_dispatch + timedelta(
        days=delivery_days
    )

    # Cancelled shipments
    if random.random() < 0.03:

        return (
            order_date, None, expected_date,
            None, "Cancelled", None
        )

    # Pending shipments
    if planned_dispatch > AS_OF_DATE:

        return (
            order_date, None, expected_date,
            None, "Pending", None
        )

    # Simulate early, on-time or delayed deliveries
    adjustment = random.choices(
        [-1, 0, 1, 2, 3, 4, 5],
        weights=[10, 72, 8, 5, 3, 1, 1]
    )[0]

    simulated_delivery = max(
        planned_dispatch + timedelta(days=1),
        expected_date + timedelta(days=adjustment)
    )

    # In-transit shipments
    if simulated_delivery > AS_OF_DATE:

        delay = max(
            0, (AS_OF_DATE - expected_date).days
        )

        return (
            order_date, planned_dispatch,
            expected_date, None,
            "In Transit", delay
        )

    # Delivered shipments
    delay = max(
        0, (simulated_delivery - expected_date).days
    )

    return (
        order_date,
        planned_dispatch,
        expected_date,
        simulated_delivery,
        "Delivered",
        delay
    )
def generate_shipping_charge(
    distance, weight, shipping_type, transport_mode
):

    mode_factor = {
        "Road": 1,
        "Rail": 0.85,
        "Air": 1.8
    }

    service_factor = {
        "Standard": 1,
        "Express": 1.4,
        "Economy": 0.85
    }

    base = 60 + distance * 0.22 + weight * 28

    charge = (
        base
        * mode_factor[transport_mode]
        * service_factor[shipping_type]
    )

    return round(charge, 2)
def generate_transportation_cost(
    distance, weight, transport_mode, delay, status
):

    if status in ["Pending", "Cancelled"]:
        return 0.0

    mode_factor = {
        "Road": 1,
        "Rail": 0.8,
        "Air": 1.65
    }

    base = (
        45 + distance * 0.16 + weight * 19
    ) * mode_factor[transport_mode]

    cost = (
        base * random.uniform(0.85, 1.15)
        + (delay or 0) * 35
    )

    return round(cost, 2)
def calculate_profit(charge, cost, status):

    if status == "Delivered":
        return round(charge - cost, 2)

    return None
def generate_payment_method():

    return random.choices(
        [
            "UPI",
            "Credit Card",
            "Debit Card",
            "Cash on Delivery",
            "Net Banking"
        ],
        weights=[40, 20, 10, 25, 5]
    )[0]
def generate_customer_rating(status, delay):

    if status != "Delivered" or random.random() < 0.10:
        return None

    if delay == 0:

        return random.choices(
            [3, 4, 5],
            weights=[10, 35, 55]
        )[0]

    elif delay <= 2:

        return random.choices(
            [2, 3, 4, 5],
            weights=[15, 40, 35, 10]
        )[0]

    else:

        return random.choices(
            [1, 2, 3],
            weights=[45, 40, 15]
        )[0]
    