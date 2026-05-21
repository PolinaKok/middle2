from django.test import TestCase
from .models import Category, Recipe

class RecipeAppTests(TestCase):
    def setUp(self):
        # Готуємо тестові дані
        self.category = Category.objects.create(name="Desserts")
        self.recipe = Recipe.objects.create(
            title="Apple Pie",
            description="Classic American pie",
            instructions="Bake it well.",
            ingredients="Apples, Flour, Sugar",
            category=self.category
        )

    def test_category_creation(self):
        self.assertEqual(self.category.name, "Desserts")
        self.assertEqual(str(self.category), "Desserts")