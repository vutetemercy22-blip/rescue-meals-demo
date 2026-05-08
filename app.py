from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime
from urllib.parse import quote
import random
import string

app = Flask(__name__)
app.secret_key = "change-this-secret-key"


deals = [
    {
        "id": 1,
        "outlet": "Mbare Eats",
        "category": "Meals",
        "product_type": "Cooked Meal",
        "item": "Sadza + Beef Stew",
        "description": "Freshly cooked lunch surplus. Pickup before closing.",
        "normal_price": 2.00,
        "deal_price": 1.00,
        "quantity": 10,
        "location": "Harare CBD",
        "pickup_from": "18:00",
        "pickup_to": "19:30",
        "safety_status": "Prepared Today",
        "best_before_date": "",
        "expiry_date": "",
        "storage_instruction": "Consume immediately after pickup.",
        "sealed_status": "Not Applicable",
        "urgency_level": "Today Only",
        "payment_methods": "Cash, EcoCash, USD Cash, Pay on Collection",
        "outlet_verified": True,
        "charity_option": "Sell at Discount",
        "whatsapp_number": "263771234567",
        "created_at": "2026-05-08 10:00",
    },
    {
        "id": 2,
        "outlet": "Sunrise Bakery",
        "category": "Bakery",
        "product_type": "Bakery Product",
        "item": "Bread & Buns Pack",
        "description": "End-of-day bakery pack. Good for same-day or next morning use.",
        "normal_price": 3.00,
        "deal_price": 1.50,
        "quantity": 8,
        "location": "Avondale",
        "pickup_from": "17:30",
        "pickup_to": "18:30",
        "safety_status": "Baked Today",
        "best_before_date": "2026-05-09",
        "expiry_date": "",
        "storage_instruction": "Store in a clean, dry place.",
        "sealed_status": "Packed",
        "urgency_level": "Today Only",
        "payment_methods": "Cash, EcoCash, Swipe, Pay on Collection",
        "outlet_verified": True,
        "charity_option": "Sell at Discount",
        "whatsapp_number": "263772345678",
        "created_at": "2026-05-08 10:05",
    },
    {
        "id": 3,
        "outlet": "Campus Kitchen",
        "category": "Student Deals",
        "product_type": "Cooked Meal",
        "item": "Sadza + Chicken + Veg",
        "description": "Student meal deal available after evening service.",
        "normal_price": 2.50,
        "deal_price": 1.25,
        "quantity": 15,
        "location": "Mount Pleasant",
        "pickup_from": "19:00",
        "pickup_to": "20:00",
        "safety_status": "Prepared Today",
        "best_before_date": "",
        "expiry_date": "",
        "storage_instruction": "Consume immediately after pickup.",
        "sealed_status": "Not Applicable",
        "urgency_level": "Student Deal",
        "payment_methods": "Cash, EcoCash, Pay on Collection",
        "outlet_verified": True,
        "charity_option": "Sell at Discount",
        "whatsapp_number": "263773456789",
        "created_at": "2026-05-08 10:10",
    },
    {
        "id": 4,
        "outlet": "FreshMart Supermarket",
        "category": "Supermarkets",
        "product_type": "Grocery Basket",
        "item": "Near-Expiry Grocery Basket",
        "description": "Mixed grocery basket with products close to best-before date.",
        "normal_price": 10.00,
        "deal_price": 5.00,
        "quantity": 12,
        "location": "Borrowdale",
        "pickup_from": "16:00",
        "pickup_to": "18:00",
        "safety_status": "Near Expiry",
        "best_before_date": "2026-05-12",
        "expiry_date": "2026-05-15",
        "storage_instruction": "Check labels and store according to product instructions.",
        "sealed_status": "Sealed Product",
        "urgency_level": "Normal Deal",
        "payment_methods": "Cash, EcoCash, Swipe, USD Cash, Pay on Collection",
        "outlet_verified": True,
        "charity_option": "Sell at Discount",
        "whatsapp_number": "263774567890",
        "created_at": "2026-05-08 10:15",
    },
    {
        "id": 5,
        "outlet": "Daily Cup Coffee Shop",
        "category": "Coffee Shops",
        "product_type": "Coffee Shop Combo",
        "item": "Coffee + Muffin Combo",
        "description": "End-of-day muffins sold with discounted coffee.",
        "normal_price": 4.00,
        "deal_price": 2.00,
        "quantity": 9,
        "location": "Eastlea",
        "pickup_from": "17:00",
        "pickup_to": "18:30",
        "safety_status": "Prepared Today",
        "best_before_date": "",
        "expiry_date": "",
        "storage_instruction": "Best consumed same day.",
        "sealed_status": "Packed",
        "urgency_level": "Today Only",
        "payment_methods": "Cash, EcoCash, Pay on Collection",
        "outlet_verified": False,
        "charity_option": "Sell at Discount",
        "whatsapp_number": "263775678901",
        "created_at": "2026-05-08 10:20",
    },
    {
        "id": 6,
        "outlet": "Cool Drinks Corner",
        "category": "Beverages",
        "product_type": "Beverage Pack",
        "item": "Assorted Juice & Soft Drink Pack",
        "description": "Discounted sealed beverages close to best-before date.",
        "normal_price": 6.00,
        "deal_price": 3.00,
        "quantity": 20,
        "location": "Highfield",
        "pickup_from": "15:00",
        "pickup_to": "19:00",
        "safety_status": "Sealed Product",
        "best_before_date": "2026-05-20",
        "expiry_date": "2026-05-30",
        "storage_instruction": "Keep sealed. Do not consume leaking or opened products.",
        "sealed_status": "Sealed Product",
        "urgency_level": "Normal Deal",
        "payment_methods": "Cash, EcoCash, USD Cash, Pay on Collection",
        "outlet_verified": True,
        "charity_option": "Sell at Discount",
        "whatsapp_number": "263776789012",
        "created_at": "2026-05-08 10:25",
    },
    {
        "id": 7,
        "outlet": "Community Kitchen Trust",
        "category": "Charity Donations",
        "product_type": "Donation Pack",
        "item": "Donated Meal Pack",
        "description": "Discounted or donated food pack for vulnerable people and students.",
        "normal_price": 2.00,
        "deal_price": 0.00,
        "quantity": 25,
        "location": "Mbare",
        "pickup_from": "16:30",
        "pickup_to": "18:00",
        "safety_status": "Prepared Today",
        "best_before_date": "",
        "expiry_date": "",
        "storage_instruction": "Consume immediately after pickup.",
        "sealed_status": "Packed",
        "urgency_level": "Charity",
        "payment_methods": "Free Donation",
        "outlet_verified": True,
        "charity_option": "Donate to Vulnerable People",
        "whatsapp_number": "263777890123",
        "created_at": "2026-05-08 10:30",
    },
]


reservations = []


def generate_pickup_code():
    letters = "".join(random.choices(string.ascii_uppercase, k=3))
    numbers = "".join(random.choices(string.digits, k=3))
    return f"RM-{letters}{numbers}"


def get_next_deal_id():
    if not deals:
        return 1
    return max(deal["id"] for deal in deals) + 1


def get_deal_by_id(deal_id):
    for deal in deals:
        if deal["id"] == deal_id:
            return deal
    return None


def build_whatsapp_link(phone_number, message):
    if not phone_number:
        return ""
    clean_number = phone_number.replace("+", "").replace(" ", "").replace("-", "")
    encoded_message = quote(message)
    return f"https://wa.me/{clean_number}?text={encoded_message}"


@app.route("/")
def home():
    search = request.args.get("search", "").strip().lower()
    category = request.args.get("category", "All")
    urgency = request.args.get("urgency", "All")

    categories = sorted(set(deal["category"] for deal in deals))
    urgency_levels = sorted(set(deal["urgency_level"] for deal in deals))

    filtered_deals = []

    for deal in deals:
        searchable_text = (
            f'{deal["outlet"]} {deal["item"]} {deal["location"]} '
            f'{deal["category"]} {deal["product_type"]} {deal["safety_status"]}'
        ).lower()

        matches_search = search in searchable_text
        matches_category = category == "All" or deal["category"] == category
        matches_urgency = urgency == "All" or deal["urgency_level"] == urgency
        has_stock = deal["quantity"] > 0

        if matches_search and matches_category and matches_urgency and has_stock:
            filtered_deals.append(deal)

    return render_template(
        "index.html",
        deals=filtered_deals,
        categories=categories,
        urgency_levels=urgency_levels,
        selected_category=category,
        selected_urgency=urgency,
        search=search,
    )


@app.route("/outlet")
def outlet():
    return render_template("outlet.html")


@app.route("/add-deal", methods=["POST"])
def add_deal():
    outlet_name = request.form.get("outlet", "").strip()
    item_name = request.form.get("item", "").strip()
    category = request.form.get("category", "").strip()
    product_type = request.form.get("product_type", "").strip()
    description = request.form.get("description", "").strip()
    location = request.form.get("location", "").strip()
    safety_status = request.form.get("safety_status", "").strip()
    best_before_date = request.form.get("best_before_date", "").strip()
    expiry_date = request.form.get("expiry_date", "").strip()
    storage_instruction = request.form.get("storage_instruction", "").strip()
    sealed_status = request.form.get("sealed_status", "").strip()
    urgency_level = request.form.get("urgency_level", "").strip()
    payment_methods = ", ".join(request.form.getlist("payment_methods"))
    charity_option = request.form.get("charity_option", "Sell at Discount").strip()
    whatsapp_number = request.form.get("whatsapp_number", "").strip()
    outlet_verified = request.form.get("outlet_verified") == "yes"

    try:
        normal_price = float(request.form.get("normal_price", 0))
        deal_price = float(request.form.get("deal_price", 0))
        quantity = int(request.form.get("quantity", 0))
    except ValueError:
        flash("Please enter valid prices and quantity.", "error")
        return redirect(url_for("outlet"))

    pickup_from = request.form.get("pickup_from", "18:00")
    pickup_to = request.form.get("pickup_to", "19:00")

    if not outlet_name or not item_name or not category or not location:
        flash("Please complete all required fields.", "error")
        return redirect(url_for("outlet"))

    if normal_price < 0 or deal_price < 0:
        flash("Prices cannot be negative.", "error")
        return redirect(url_for("outlet"))

    if charity_option == "Sell at Discount" and deal_price >= normal_price:
        flash("Deal price must be lower than normal price.", "error")
        return redirect(url_for("outlet"))

    if quantity <= 0:
        flash("Quantity must be greater than zero.", "error")
        return redirect(url_for("outlet"))

    if not payment_methods:
        payment_methods = "Pay on Collection"

    new_deal = {
        "id": get_next_deal_id(),
        "outlet": outlet_name,
        "category": category,
        "product_type": product_type or "General Product",
        "item": item_name,
        "description": description or "Surplus or near-expiry discounted deal.",
        "normal_price": normal_price,
        "deal_price": deal_price,
        "quantity": quantity,
        "location": location,
        "pickup_from": pickup_from,
        "pickup_to": pickup_to,
        "safety_status": safety_status or "Prepared Today",
        "best_before_date": best_before_date,
        "expiry_date": expiry_date,
        "storage_instruction": storage_instruction or "Follow outlet safety instructions.",
        "sealed_status": sealed_status or "Not Applicable",
        "urgency_level": urgency_level or "Normal Deal",
        "payment_methods": payment_methods,
        "outlet_verified": outlet_verified,
        "charity_option": charity_option,
        "whatsapp_number": whatsapp_number,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }

    deals.insert(0, new_deal)
    flash("Deal posted successfully.", "success")
    return redirect(url_for("home"))


@app.route("/reserve/<int:deal_id>", methods=["POST"])
def reserve(deal_id):
    deal = get_deal_by_id(deal_id)

    if deal is None:
        flash("Deal not found.", "error")
        return redirect(url_for("home"))

    if deal["quantity"] <= 0:
        flash("This deal is sold out.", "error")
        return redirect(url_for("home"))

    customer_name = request.form.get("customer_name", "Walk-in Customer").strip()
    customer_phone = request.form.get("customer_phone", "").strip()
    payment_method = request.form.get("payment_method", "Pay on Collection").strip()

    if not customer_name:
        customer_name = "Walk-in Customer"

    pickup_code = generate_pickup_code()

    whatsapp_message = (
        f"Hello {deal['outlet']}, I reserved {deal['item']} on Rescue Meals. "
        f"My pickup code is {pickup_code}. "
        f"Pickup time: {deal['pickup_from']} - {deal['pickup_to']}. "
        f"Payment method: {payment_method}."
    )

    whatsapp_link = build_whatsapp_link(deal.get("whatsapp_number", ""), whatsapp_message)

    reservation = {
        "id": len(reservations) + 1,
        "deal_id": deal["id"],
        "item": deal["item"],
        "category": deal["category"],
        "product_type": deal["product_type"],
        "outlet": deal["outlet"],
        "deal_price": deal["deal_price"],
        "normal_price": deal["normal_price"],
        "location": deal["location"],
        "pickup_from": deal["pickup_from"],
        "pickup_to": deal["pickup_to"],
        "customer_name": customer_name,
        "customer_phone": customer_phone,
        "payment_method": payment_method,
        "pickup_code": pickup_code,
        "whatsapp_link": whatsapp_link,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "status": "Reserved",
    }

    reservations.insert(0, reservation)
    deal["quantity"] -= 1

    flash(f"Reservation confirmed. Pickup code: {pickup_code}", "success")
    return redirect(url_for("reservations_page"))


@app.route("/reservations")
def reservations_page():
    total_payable = sum(item["deal_price"] for item in reservations)
    total_saved = sum(item["normal_price"] - item["deal_price"] for item in reservations)

    return render_template(
        "reservations.html",
        reservations=reservations,
        total_payable=total_payable,
        total_saved=total_saved,
    )


@app.route("/cancel-reservation/<int:reservation_id>", methods=["POST"])
def cancel_reservation(reservation_id):
    reservation = None

    for item in reservations:
        if item["id"] == reservation_id:
            reservation = item
            break

    if reservation is None:
        flash("Reservation not found.", "error")
        return redirect(url_for("reservations_page"))

    deal = get_deal_by_id(reservation["deal_id"])

    if deal:
        deal["quantity"] += 1

    reservations.remove(reservation)

    flash("Reservation cancelled.", "success")
    return redirect(url_for("reservations_page"))


@app.route("/admin")
def admin():
    total_deals = len(deals)
    active_deals = len([deal for deal in deals if deal["quantity"] > 0])
    sold_out_deals = len([deal for deal in deals if deal["quantity"] == 0])
    low_stock_deals = [deal for deal in deals if 0 < deal["quantity"] <= 5]

    total_reservations = len(reservations)
    total_sales_value = sum(item["deal_price"] for item in reservations)
    total_customer_savings = sum(
        item["normal_price"] - item["deal_price"] for item in reservations
    )

    verified_outlets = len([deal for deal in deals if deal["outlet_verified"]])
    charity_deals = len([deal for deal in deals if deal["category"] == "Charity Donations"])
    student_deals = len([deal for deal in deals if deal["category"] == "Student Deals"])
    urgent_deals = len([deal for deal in deals if deal["urgency_level"] in ["Last 30 Minutes", "Urgent Pickup"]])

    category_summary = {}
    for deal in deals:
        category = deal["category"]
        if category not in category_summary:
            category_summary[category] = 0
        category_summary[category] += 1

    recent_reservations = reservations[:5]

    return render_template(
        "admin.html",
        deals=deals,
        reservations=reservations,
        total_deals=total_deals,
        active_deals=active_deals,
        sold_out_deals=sold_out_deals,
        low_stock_deals=low_stock_deals,
        total_reservations=total_reservations,
        total_sales_value=total_sales_value,
        total_customer_savings=total_customer_savings,
        verified_outlets=verified_outlets,
        charity_deals=charity_deals,
        student_deals=student_deals,
        urgent_deals=urgent_deals,
        category_summary=category_summary,
        recent_reservations=recent_reservations,
    )


if __name__ == "__main__":
    app.run(debug=True)