import sys

vehicle = sys.argv[1]
hours = int(sys.argv[2])

if vehicle == "two":
    fee = hours * 20
elif vehicle == "four":
    fee = hours * 50
elif vehicle == "heavy":
    fee = hours * 100

print("Vehicle Type:", vehicle)
print("Hours:", hours)
print("Parking Fee:", fee)