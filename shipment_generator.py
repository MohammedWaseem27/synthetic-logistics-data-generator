from utilities import (
    generate_customer_id,
    generate_product_category,
    generate_location,
    generate_distance,
    generate_weight,
    generate_shipping_type,
    generate_courier,
    generate_transport_mode,
    generate_dates,
    generate_shipping_charge,
    generate_transportation_cost,
    calculate_profit,
    generate_payment_method,
    generate_customer_rating
)


def generate_shipment(shipment_id):

    customer_id = generate_customer_id()

    category = generate_product_category()

    origin, destination = generate_location()

    distance = generate_distance(
        origin, destination
    )

    weight = generate_weight(category)

    shipping_type = generate_shipping_type()

    courier = generate_courier()

    mode = generate_transport_mode(
        distance, shipping_type
    )

    (
        order_date,
        dispatch_date,
        expected_date,
        actual_date,
        status,
        delay
    ) = generate_dates(
        distance, shipping_type, mode
    )

    charge = generate_shipping_charge(
        distance, weight, shipping_type, mode
    )

    cost = generate_transportation_cost(
        distance, weight, mode, delay, status
    )

    profit = calculate_profit(
        charge, cost, status
    )

    payment = generate_payment_method()

    rating = generate_customer_rating(
        status, delay
    )

    return {
        "Shipment_ID": f"SHP{shipment_id:05d}",
        "Customer_ID": customer_id,
        "Product_Category": category,
        "Origin_City": origin,
        "Destination_City": destination,
        "Distance_KM": distance,
        "Package_Weight_KG": weight,
        "Shipping_Type": shipping_type,
        "Courier_Partner": courier,
        "Transport_Mode": mode,
        "Order_Date": order_date,
        "Dispatch_Date": dispatch_date,
        "Expected_Delivery_Date": expected_date,
        "Actual_Delivery_Date": actual_date,
        "Delivery_Status": status,
        "Delay_Days": delay,
        "Shipping_Charge": charge,
        "Transportation_Cost": cost,
        "Profit": profit,
        "Payment_Method": payment,
        "Customer_Rating": rating
    }