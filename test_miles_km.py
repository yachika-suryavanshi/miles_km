def km_to_miles(km):
    return km * 0.621371

def test_km_to_miles():
    assert round(km_to_miles(10), 2) == 6.21
