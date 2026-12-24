"""Seed idempotent demo data so the live demo is never empty.

Run with:  python manage.py seed_demo

Safe to run repeatedly (get_or_create / update-in-place): Render's free
filesystem is ephemeral, so this runs on every startup and recreates the
same categories, products and demo accounts after each restart. The demo
accounts are for the public portfolio demo only -- never use them (or the
passwords below) for a real account, and do not enter real personal data
into the demo.
"""

from decimal import Decimal

from django.contrib.auth.hashers import make_password
from django.core.management.base import BaseCommand

from myapp1.models import Category, Product, User

# (category name, [(product name, price in INR, description), ...])
CATALOGUE = [
    ("Electronics", [
        ("Wireless Headphones", "1999.00",
         "Bluetooth over-ear headphones with up to 30 hours of battery life."),
        ("Smart Watch", "2999.00",
         "Fitness tracking, heart-rate monitor and call notifications."),
        ("Bluetooth Speaker", "1499.00",
         "Portable speaker with deep bass and 12 hours of playtime."),
    ]),
    ("Fashion", [
        ("Cotton T-Shirt", "599.00",
         "Breathable everyday cotton t-shirt in a regular fit."),
        ("Running Shoes", "1799.00",
         "Lightweight cushioned shoes for daily runs and walks."),
        ("Canvas Backpack", "1199.00",
         "Durable 25L backpack with a padded laptop sleeve."),
    ]),
    ("Home & Living", [
        ("Ceramic Mug Set", "499.00",
         "Set of four microwave-safe ceramic coffee mugs."),
        ("LED Table Lamp", "899.00",
         "Adjustable-brightness desk lamp with warm and cool modes."),
    ]),
    ("Books", [
        ("Python Programming Book", "699.00",
         "Beginner-friendly guide to Python with hands-on exercises."),
        ("Django Web Development", "849.00",
         "Build full-stack web applications with Django, step by step."),
    ]),
]

# Demo-only accounts shown in the README. ShopEase uses its own User model
# with session login (not django.contrib.auth users), so passwords are
# hashed with make_password exactly like the registration view does.
DEMO_USERS = [
    # (name, email, password, role)
    ("Demo Customer", "demo@shopease.example", "demo12345", "customer"),
    ("Demo Admin", "admin@shopease.example", "admin12345", "admin"),
]


class Command(BaseCommand):
    help = "Create/update demo categories, products and demo accounts (idempotent)."

    def handle(self, *args, **options):
        product_count = 0
        for category_name, products in CATALOGUE:
            category, _ = Category.objects.get_or_create(name=category_name)
            for name, price, description in products:
                Product.objects.update_or_create(
                    name=name,
                    defaults={
                        "price": Decimal(price),
                        "description": description,
                        "category": category,
                    },
                )
                product_count += 1

        for name, email, password, role in DEMO_USERS:
            user = User.objects.filter(email=email).first()
            if user is None:
                user = User(email=email)
            # Resetting the fields also repairs a demo account that a
            # visitor blocked or changed before the service restarted.
            user.name = name
            user.password = make_password(password)
            user.role = role
            user.is_blocked = False
            user.save()

        self.stdout.write(self.style.SUCCESS(
            f"Seeded {len(CATALOGUE)} categories, {product_count} products "
            f"and {len(DEMO_USERS)} demo accounts."
        ))
