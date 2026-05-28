"""
Sample data seeder script.
Populates the database with test farmers, products, users, and orders
for development and testing purposes.
"""

from app import create_app
from models import db
from models.user import User
from models.farmer import Farmer
from models.product import Product
from models.order import Order
from models.message import Message


def seed_database():
    """Populate database with sample test data."""
    app = create_app()
    
    with app.app_context():
        # Create tables if they don't exist
        db.create_all()
        
        # Check if data already exists
        if User.query.first() or Farmer.query.first():
            print("⚠️  Database already contains data. Skipping seed.")
            print("   To reseed, delete farmfresh.db and run setup_db.py first.")
            return
        
        print("🌱 Seeding database with sample data...")
        
        # ==================== CREATE SAMPLE USERS ====================
        users_data = [
            {
                'username': 'john_doe',
                'email': 'john@example.com',
                'password': 'password123',
                'full_name': 'John Doe',
                'phone': '+91-9876543210',
                'location': 'Mumbai'
            },
            {
                'username': 'jane_smith',
                'email': 'jane@example.com',
                'password': 'password123',
                'full_name': 'Jane Smith',
                'phone': '+91-9876543211',
                'location': 'Pune'
            },
            {
                'username': 'raj_kumar',
                'email': 'raj@example.com',
                'password': 'password123',
                'full_name': 'Raj Kumar',
                'phone': '+91-9876543212',
                'location': 'Delhi'
            },
            {
                'username': 'priya_sharma',
                'email': 'priya@example.com',
                'password': 'password123',
                'full_name': 'Priya Sharma',
                'phone': '+91-9876543213',
                'location': 'Bangalore'
            }
        ]
        
        users = []
        for data in users_data:
            user = User(
                username=data['username'],
                email=data['email'],
                full_name=data['full_name'],
                phone=data['phone'],
                location=data['location']
            )
            user.set_password(data['password'])
            db.session.add(user)
            users.append(user)
        
        print(f"  ✅ Created {len(users)} sample users")
        
        # ==================== CREATE SAMPLE FARMERS ====================
        farmers_data = [
            {
                'username': 'farmer_ramu',
                'email': 'ramu@farm.com',
                'password': 'password123',
                'full_name': 'Ramu Patel',
                'phone': '+91-9988776655',
                'farm_name': 'Green Valley Farm',
                'location': 'Pune',
                'description': 'We grow organic vegetables and fruits using traditional farming methods. Fresh produce available daily.'
            },
            {
                'username': 'farmer_lakshmi',
                'email': 'lakshmi@farm.com',
                'password': 'password123',
                'full_name': 'Lakshmi Devi',
                'phone': '+91-9988776656',
                'farm_name': 'Sunrise Organic Farm',
                'location': 'Mumbai',
                'description': 'Certified organic farm specializing in seasonal vegetables, herbs, and leafy greens.'
            },
            {
                'username': 'farmer_singh',
                'email': 'singh@farm.com',
                'password': 'password123',
                'full_name': 'Harpreet Singh',
                'phone': '+91-9988776657',
                'farm_name': 'Golden Wheat Farm',
                'location': 'Delhi',
                'description': 'Growing premium quality grains, wheat, and seasonal fruits for over 20 years.'
            },
            {
                'username': 'farmer_meena',
                'email': 'meena@farm.com',
                'password': 'password123',
                'full_name': 'Meena Kumari',
                'phone': '+91-9988776658',
                'farm_name': 'Fresh Fields Farm',
                'location': 'Bangalore',
                'description': 'Small family farm growing fresh herbs, vegetables, and exotic fruits.'
            }
        ]
        
        farmers = []
        for data in farmers_data:
            farmer = Farmer(
                username=data['username'],
                email=data['email'],
                full_name=data['full_name'],
                phone=data['phone'],
                farm_name=data['farm_name'],
                location=data['location'],
                description=data['description'],
                is_verified=True
            )
            farmer.set_password(data['password'])
            db.session.add(farmer)
            farmers.append(farmer)
        
        # Commit users and farmers first to get IDs
        db.session.commit()
        
        print(f"  ✅ Created {len(farmers)} sample farmers")
        
        # ==================== CREATE SAMPLE PRODUCTS ====================
        products_data = [
            # Farmer 1 - Ramu Patel (Pune)
            {'farmer_idx': 0, 'name': 'Fresh Tomatoes', 'category': 'vegetable', 'price': 40, 'unit': 'kg', 'quantity': 100, 'description': 'Organic red tomatoes, freshly picked'},
            {'farmer_idx': 0, 'name': 'Green Spinach', 'category': 'vegetable', 'price': 30, 'unit': 'bundle', 'quantity': 50, 'description': 'Fresh palak/spinach leaves'},
            {'farmer_idx': 0, 'name': 'Organic Potatoes', 'category': 'vegetable', 'price': 35, 'unit': 'kg', 'quantity': 200, 'description': 'Freshly harvested organic potatoes'},
            {'farmer_idx': 0, 'name': 'Fresh Mangoes', 'category': 'fruit', 'price': 120, 'unit': 'dozen', 'quantity': 30, 'description': 'Alphonso mangoes from our orchard'},
            
            # Farmer 2 - Lakshmi Devi (Mumbai)
            {'farmer_idx': 1, 'name': 'Organic Onions', 'category': 'vegetable', 'price': 45, 'unit': 'kg', 'quantity': 150, 'description': 'Red onions, no chemicals used'},
            {'farmer_idx': 1, 'name': 'Fresh Coriander', 'category': 'vegetable', 'price': 15, 'unit': 'bundle', 'quantity': 80, 'description': 'Aromatic fresh coriander leaves'},
            {'farmer_idx': 1, 'name': 'Green Chillies', 'category': 'vegetable', 'price': 60, 'unit': 'kg', 'quantity': 40, 'description': 'Spicy green chillies'},
            {'farmer_idx': 1, 'name': 'Fresh Milk', 'category': 'dairy', 'price': 55, 'unit': 'liter', 'quantity': 50, 'description': 'Pure cow milk, delivered fresh'},
            
            # Farmer 3 - Harpreet Singh (Delhi)
            {'farmer_idx': 2, 'name': 'Premium Wheat', 'category': 'grain', 'price': 35, 'unit': 'kg', 'quantity': 500, 'description': 'High quality wheat grains'},
            {'farmer_idx': 2, 'name': 'Basmati Rice', 'category': 'grain', 'price': 80, 'unit': 'kg', 'quantity': 300, 'description': 'Long grain aromatic basmati rice'},
            {'farmer_idx': 2, 'name': 'Fresh Apples', 'category': 'fruit', 'price': 150, 'unit': 'kg', 'quantity': 60, 'description': 'Himachali red apples'},
            {'farmer_idx': 2, 'name': 'Turmeric Powder', 'category': 'spice', 'price': 200, 'unit': 'kg', 'quantity': 20, 'description': 'Pure organic turmeric'},
            
            # Farmer 4 - Meena Kumari (Bangalore)
            {'farmer_idx': 3, 'name': 'Fresh Bananas', 'category': 'fruit', 'price': 50, 'unit': 'dozen', 'quantity': 40, 'description': 'Sweet ripe bananas'},
            {'farmer_idx': 3, 'name': 'Organic Carrots', 'category': 'vegetable', 'price': 45, 'unit': 'kg', 'quantity': 70, 'description': 'Orange carrots, organic'},
            {'farmer_idx': 3, 'name': 'Fresh Curry Leaves', 'category': 'vegetable', 'price': 10, 'unit': 'bundle', 'quantity': 100, 'description': 'Aromatic curry leaves'},
            {'farmer_idx': 3, 'name': 'Coconut', 'category': 'other', 'price': 30, 'unit': 'piece', 'quantity': 80, 'description': 'Fresh tender coconuts'},
        ]
        
        products = []
        for data in products_data:
            farmer = farmers[data['farmer_idx']]
            product = Product(
                farmer_id=farmer.id,
                name=data['name'],
                category=data['category'],
                description=data['description'],
                price=data['price'],
                unit=data['unit'],
                quantity_available=data['quantity'],
                location=farmer.location
            )
            db.session.add(product)
            products.append(product)
        
        db.session.commit()
        print(f"  ✅ Created {len(products)} sample products")
        
        # ==================== CREATE SAMPLE ORDERS ====================
        orders_data = [
            {'user_idx': 0, 'farmer_idx': 0, 'product_idx': 0, 'quantity': 5, 'status': 'accepted', 'message': 'Need fresh tomatoes for my restaurant'},
            {'user_idx': 0, 'farmer_idx': 1, 'product_idx': 4, 'quantity': 10, 'status': 'pending', 'message': 'Can you deliver to my address?'},
            {'user_idx': 1, 'farmer_idx': 0, 'product_idx': 3, 'quantity': 2, 'status': 'completed', 'message': 'Want alphonso mangoes'},
            {'user_idx': 1, 'farmer_idx': 2, 'product_idx': 9, 'quantity': 5, 'status': 'pending', 'message': 'Looking for premium quality rice'},
            {'user_idx': 2, 'farmer_idx': 2, 'product_idx': 8, 'quantity': 20, 'status': 'accepted', 'message': 'Monthly wheat order'},
            {'user_idx': 3, 'farmer_idx': 3, 'product_idx': 12, 'quantity': 5, 'status': 'rejected', 'message': 'Need bananas for event'},
        ]
        
        for data in orders_data:
            product = products[data['product_idx']]
            order = Order(
                user_id=users[data['user_idx']].id,
                farmer_id=farmers[data['farmer_idx']].id,
                product_id=product.id,
                quantity=data['quantity'],
                total_price=data['quantity'] * product.price,
                status=data['status'],
                message=data['message'],
                farmer_response='Order confirmed!' if data['status'] in ['accepted', 'completed'] else 
                                ('Out of stock, sorry!' if data['status'] == 'rejected' else None)
            )
            db.session.add(order)
        
        db.session.commit()
        print(f"  ✅ Created {len(orders_data)} sample orders")
        
        # ==================== CREATE SAMPLE MESSAGES ====================
        msg1 = Message(
            sender_user_id=users[0].id,
            recipient_farmer_id=farmers[0].id,
            subject='Bulk order inquiry',
            body='Hi, I run a small restaurant and would like to place regular bulk orders for tomatoes and potatoes. Can we discuss pricing?'
        )
        
        msg2 = Message(
            sender_farmer_id=farmers[0].id,
            recipient_user_id=users[0].id,
            subject='Re: Bulk order inquiry',
            body='Hello! Thank you for your interest. For bulk orders above 50kg, I can offer a 10% discount. Please let me know your requirements.'
        )
        
        msg3 = Message(
            sender_user_id=users[1].id,
            recipient_farmer_id=farmers[1].id,
            subject='Delivery question',
            body='Do you deliver to Pune area? I am interested in your organic onions and fresh milk.'
        )
        
        db.session.add_all([msg1, msg2, msg3])
        db.session.commit()
        print("  ✅ Created 3 sample messages")
        
        # ==================== PRINT SUMMARY ====================
        print("\n" + "="*50)
        print("🎉 Database seeded successfully!")
        print("="*50)
        print("\n📋 Sample Login Credentials:")
        print("-"*40)
        print("\n👤 CUSTOMERS:")
        for data in users_data:
            print(f"   Username: {data['username']}")
            print(f"   Password: {data['password']}")
            print(f"   Location: {data['location']}")
            print()
        
        print("👨‍🌾 FARMERS:")
        for data in farmers_data:
            print(f"   Username: {data['username']}")
            print(f"   Password: {data['password']}")
            print(f"   Farm: {data['farm_name']} ({data['location']})")
            print()
        
        print("🔐 ADMIN:")
        print(f"   Username: admin")
        print(f"   Password: Admin@FarmFresh2024")
        print()


if __name__ == '__main__':
    seed_database()