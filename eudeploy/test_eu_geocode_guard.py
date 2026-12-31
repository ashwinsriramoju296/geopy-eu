import unittest
from eudeploy.eu_geocode_guard import haversine_km, in_eu_box, validate_geocode


class TestEuGeocodeGuard(unittest.TestCase):
    def test_haversine_paris_berlin(self):
        d = haversine_km(48.8566, 2.3522, 52.5200, 13.4050)
        self.assertAlmostEqual(d, 878.0, delta=10.0)

    def test_in_eu_box(self):
        self.assertTrue(in_eu_box(48.85, 2.35))
        self.assertFalse(in_eu_box(40.71, -74.0))

    def test_valid_record(self):
        rec = {"country_code": "FR", "lat": 48.8566, "lon": 2.3522, "coord": "48.8566, 2.3522"}
        self.assertEqual(validate_geocode(rec, {"lat": 48.85, "lon": 2.35}), [])

    def test_non_eu_country_and_box(self):
        rec = {"country_code": "US", "lat": 40.71, "lon": -74.0, "coord": "40.7128, -74.0060"}
        issues = validate_geocode(rec)
        self.assertIn("not_eu27", issues)
        self.assertIn("outside_eu_box", issues)

    def test_low_precision_and_far_city(self):
        rec = {"country_code": "DE", "lat": 52.5, "lon": 13.4, "coord": "52.5, 13.4"}
        issues = validate_geocode(rec, {"lat": 48.85, "lon": 2.35}, max_km=50.0)
        self.assertIn("low_precision", issues)
        self.assertIn("far_from_city", issues)

    def test_missing_coords(self):
        self.assertEqual(validate_geocode({"country_code": "FR"}), ["missing_coords"])


if __name__ == "__main__":
    unittest.main()
