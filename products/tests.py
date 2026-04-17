from django.test import TestCase

# Create your tests here.

class SmokeTest(TestCase):
    def test_ok(self):
        self.assertEqual(1, 1)