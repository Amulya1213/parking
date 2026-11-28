def calculate_fee(vehicle, hours):
    if vehicle == "two":
        return hours * 20
    elif vehicle == "four":
        return hours * 50
    elif vehicle == "heavy":
        return hours * 100

def test_two():
    assert calculate_fee("two", 5) == 100

def test_four():
    assert calculate_fee("four", 2) == 100

def test_heavy():
    assert calculate_fee("heavy", 3) == 300
