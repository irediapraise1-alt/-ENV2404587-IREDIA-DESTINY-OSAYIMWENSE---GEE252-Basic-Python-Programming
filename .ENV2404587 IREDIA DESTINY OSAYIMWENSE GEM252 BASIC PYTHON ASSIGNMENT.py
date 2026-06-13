market_name = ("Balongun Market")
num_traders = (5000)
location_coords = (6.4541, 3.3947)
is_open_sunday = False

print (f"Market: {market_name}, Type: <class 'str'> ")
print (f"Trader: {num_traders}, Type: <class 'int'> ")
print (f"Coordinates: {location_coords}, Type: <class 'tuple'> ")
print (f"Open Sundays: {is_open_sunday}, Type: <class 'bool'> ")

total_revenue = 25000000
average_revenue = total_revenue/num_traders
print (f"Average Daily Revenue per Trader: {average_revenue} Naira  ")





host_countries = ["Ghana", "Egypt", "Nigeria", "Senegal", "Cameroon"]
print (host_countries)

host_countries.append ("Ivory coast")
print (host_countries)

host_countries.insert (1, "Morocco")
print (host_countries)

host_countries.remove ("Senegal")
print (host_countries)

print (len (host_countries))
print (sorted(host_countries))
print ( host_countries[::2])






river_data = {
    "Nile": {"length_km": 6650, "countries": 11},
    "Congo": {"length_km": 4700, "countries": 9},
    "Niger": {"length_km": 4180, "countries": 5}
}

print (river_data)

river_data["Zambezi"] = {"length": 2574, "countries": 6}
print (river_data)

river_data["Niger"]["countries"]
print (river_data)

for river in river_data: 
    print(river)

    print (river_data["Congo"]["countries"])

    total_lenght = 6650 + 4700 + 4180 + 2574 
print (total_lenght)






for i in range(1, 11):
    print(f"7 x {i} = {7*i}")

for letter in "AFRICA":
    print (letter)

even_sum = 0

for num in range(2, 51, 2):
    even_sum += num
print (even_sum)

count = 20
while count >= 1:
    print(count)
    count -= 1

    number = 501
while True:
    if number % 3 == 0 and number % 7 == 0:
        print(number)
        break
    number += 1






    def classify_rainfall(mm):
        if mm > 300:
            return "Flood Risk"
        elif 200 <= mm <=300:
            return "Heavy Rain"
        elif 100 <= mm <=199:
            return "Moderate Rain"
        elif 1 <= mm <= 99:
            return "Light Rain"
        elif mm == 0:
            return "Dry"
        
        tests = [350, 250, 150, 50, 0]
for rain in tests: # type: ignore
    print (f"{rain}mm: {classify_rainfall(rain)}")






    def calculate_exchange(amount, rate):
        return amount * rate
amount = 100
rate = 1580
print (calculate_exchange(amount, rate))

def format_price(amount, currency="NGN"):
    return f"{currency} {amount}"

print (format_price (5000))
print (format_price(200, "GHS"))

def analyze_scores(scores):
    lowest = min(scores)
    highest = max(scores)
    average= sum(scores)/ len(scores)

    return lowest, highest, average

scores = [55, 72, 88, 61, 94, 47, 79]
lowest, highest, average = analyze_scores(scores)
print (lowest)
print (highest)
print (average)