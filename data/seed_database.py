""" script to populate MongoDB with initial data."""
import os
import sys
from datetime import datetime
from dotenv import load_dotenv

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
 
from database.connection import DatabaseManager

load_dotenv()


def seed_database():
    """Seed database with initial menu, inventory, and guest data."""
    db = DatabaseManager()
    
    print("Seeding database...")
    
    # Menu Items
    menu_items = [
        {
            "item_id": "MENU001",
            "name": "Breakfast",
            "description": "Vadapav,pav bhaji,Tea, coffee, Poha, and Toast",
            "price": 15.99,
            "meal_type": "breakfast",
            "category": "Breakfast",
            "dietary_tags": [],
            "preparation_time": 20,
            "available_hours": {"breakfast": ["06:00", "11:00"]}
        },
        {
            "item_id": "MENU002",
            "name": "Vegan Oatmeal Bowl",
            "description": "Warm oats with almond milk,honey,nuts,berries",
            "price": 15.99,
            "meal_type": "breakfast",
            "category": "Breakfast",
            "dietary_tags": ["vegetarian"],
            "preparation_time": 15,
            "available_hours": {"breakfast": ["06:00", "11:00"]}
        },
        {
            "item_id": "MENU003",
            "name": "Veg Club Sandwich",
            "description": "vegetables Sandwich,paneer,cheese,triple layer tikka grilled sandwich",
            "price": 35.99,
            "meal_type": "breakfast",
            "category": "Sandwich",
            "dietary_tags": [],
            "preparation_time": 10,
            "available_hours": {"lunch": ["06:00", "11:00"]}
        },
        {
            "item_id": "MENU004",
            "name": "Chicken Omelette & Egg",
            "description": "Fluffy omelette with, egg,fried egg",
            "price": 16.99,
            "meal_type": "Breakfast",
            "category": "Breakfast",
            "dietary_tags": [],
            "preparation_time": 15,
            "available_hours": {"lunch": ["06:00", "11:00"]}
        },
        {
            "item_id": "MENU005",
            "name": "Chicken Omelette & Egg ",
            "description": "Plant-based burger patty with lettuce, tomato, and special sauce",
            "price": 14.99,
            "meal_type": "lunch",
            "category": "Burgers",
            "dietary_tags": ["vegan", "vegetarian"],
            "allergens": [],
            "preparation_time": 12,
            "available_hours": {"lunch": ["11:00", "15:00"], "dinner": ["17:00", "22:00"]}
        },
        {
            "item_id": "MENU006",
            "name": "Veg Thali",
            "description": "Two chapatis, vegetable curry, dal, rice, pickle, and salad,dessert",
            "price": 45.99,
            "meal_type": "Lunch",
            "category": "Main Course",
            "dietary_tags": [],
            "preparation_time": 20,
            "available_hours": {"lunch": ["12:00", "15:00"]}
        },
        {
            "item_id": "MENU007",
            "name": "Deluxe Veg Thali",
            "description": "Chapati, mixed veg,paneer curry, dal tadka, jeera rice, papad, pickle, and dessert",
            "price": 75.99,
            "meal_type": "Lunch",
            "category": "Main Course",
            "dietary_tags": ["vegetarian"],
            "preparation_time": 18,
            "available_hours": {"lunch": ["12:00", "15:00"]}
        },
        {
            "item_id": "MENU008",
            "name": "Chicken Biryani",
            "description": "basmati rice cooked with spiced chicken and herbs",
            "price": 165.99,
            "meal_type": "dinner",
            "category": "Main Course",
            "dietary_tags": [],
            "preparation_time": 20,
            "available_hours": {"dinner": ["18:00", "22:30"]}
        },
        {
            "item_id": "MENU009",
            "name": "Paneer Tikka Masala",
            "description": "paneer tikka cooked in spicy tomato onion gravy",
            "price": 120,
            "meal_type": "dinner",
            "category": "Main Course",
            "dietary_tags": ["vegan", "vegetarian"],
            "preparation_time": 3,
            "available_hours": {"dinner": ["18:00", "22:30"]}
        },
        {
            "item_id": "MENU010",
            "name": "Fresh Juice",
            "description": "squeezed orange juice,mango juice,watermelon Juice",
            "price": 45.99,
            "meal_type": "beverage",
            "category": "Beverages",
            "dietary_tags": [],
            "preparation_time": 5,
            "available_hours": None
        }
    ]
    
    # Insert menu items
    print("Inserting menu items...")
    menu_collection = db.db.menu
    menu_collection.delete_many({})  # Clear existing
    menu_collection.insert_many(menu_items)
    print(f"✓ Inserted {len(menu_items)} menu items")
    
    # Inventory Items
    inventory_items = [
        {
            "item_id": f"INV{i:03d}",
            "menu_item_id": item["item_id"],
            "stock_quantity": 50 if i < 8 else 30,
            "min_threshold": 5,
            "last_updated": datetime.utcnow()
        }
        for i, item in enumerate(menu_items, 1)
    ]
    
    # Make some items low stock for testing
    inventory_items[0]["stock_quantity"] = 2  # Continental Breakfast - low stock
    inventory_items[5]["stock_quantity"] = 0  # Vegan Burger - out of stock
    
    print("Inserting inventory items...")
    inventory_collection = db.db.inventory
    inventory_collection.delete_many({})  # Clear existing
    inventory_collection.insert_many(inventory_items)
    print(f"✓ Inserted {len(inventory_items)} inventory items")
    
    # Sample Guest Profiles
    guest_profiles = [
        {
            "guest_id": "GUEST001",
            "name": "Vaibhavi",
            "room_number": "101",
            "dietary_preferences": [],
            "preferences": {"spice_level": "mild"},
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        },
        {
            "guest_id": "GUEST002",
            "name": "Guest2",
            "room_number": "205",
            "dietary_preferences": ["vegetarian"],
            "preferences": {},
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        },
        {
            "guest_id": "GUEST003",
            "name": "Guest3",
            "room_number": "312",
            "dietary_preferences": ["vegetarian"],
            "preferences": {},
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
    ]
    
    print("Inserting guest profiles...")
    guest_collection = db.db.guest_profile
    guest_collection.delete_many({})  # Clear existing
    guest_collection.insert_many(guest_profiles)
    print(f"✓ Inserted {len(guest_profiles)} guest profiles")
    
    print("\n✓ Database seeding completed successfully!")
    db.close()


if __name__ == "__main__":
    seed_database()