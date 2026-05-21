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
    
    def test_category_iter_method(self):
        category_dict = dict(self.category)
        self.assertEqual(category_dict['name'], "Desserts")
        self.assertIn('id', category_dict)
    
    def test_recipe_creation(self):
        self.assertEqual(self.recipe.title, "Apple Pie")
        self.assertEqual(str(self.recipe), "Apple Pie")
        self.assertEqual(self.recipe.category, self.category)