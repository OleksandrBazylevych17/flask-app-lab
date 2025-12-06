import unittest
from app import create_app, db

class ProductsBlueprintTestCase(unittest.TestCase):

    def setUp(self):
        self.app = create_app('test')
        self.client = self.app.test_client()
        
        with self.app.app_context():
            db.create_all()
    
    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()

    def test_products_page(self):
        """Тест маршруту /products/."""
        response = self.client.get("/products/")
        self.assertEqual(response.status_code, 200)

        self.assertIn(b"Laptop", response.data)
        self.assertIn(b"Phone", response.data)
        self.assertIn(b"Camera", response.data)

if __name__ == "__main__":
    unittest.main()
