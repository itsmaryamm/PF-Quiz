# Bike Sharing System Program

n = int(input("Enter no of rides: "))

total_revenue = 0

for i in range (1, n +1):
    duration = int(input(f"Enter duration in (minutes) for ride {i}: "))

    if duration > 120:
        print("Long Ride")

    if duration <= 20:
        cost = 0
    else:
        extra_minutes = duration - 20
        cost = extra_minutes * 4

    print(f"Cost for ride {i}: {cost}")

    total_revenue += cost

print("Total Revenue:", total_revenue)