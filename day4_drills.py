from aero_sim.atmosphere import isa_atmosphere

altitudes_m = [0.0, 5000.0, 11000.0]
altitudes_m.append(15000.0)

# print(f"first altitude: {altitudes_m[0]} m")
# print(f"last altitude: {altitudes_m[-1]} m")
# print(f"the count of altitudes: {len(altitudes_m)}")

# for i in range(len(altitudes_m)):
#     print(f"altitude {i}: {altitudes_m[i]} m")

# for altitude in altitudes_m:
#     print(f"altitude: {altitude} m")

# rocket = {"name" : "Sounder-1", "mass_kg" : 120.0, "stages" : 2}
# rocket.update({"mass_kg" : 135.0})
# print(f"Rocket name: {rocket['name']}")
# result = "thrust_N" in rocket
# print(result)

# # for key, value in rocket.items():
# #     print(f"{key} -> {value}")

# for field, value in rocket.items():
#     print(f"{field} -> {value}")


def layer_name(altitude_m: float) -> str:
    if altitude_m < 0.0 or altitude_m > 20000.0:
        raise ValueError("Altitude is out of valid range")
    elif altitude_m < 11000.0:
        return "troposphere"
    else:
        return "lower stratosphere"


print(layer_name(11000.0))
print(layer_name(20000.0))

try:
    print(layer_name(-500.0))
except ValueError as err:
    print(f"Error: {err}")


summary = {}
for altitude_m in altitudes_m:
    temp_k, pressure_pa, _, _ = isa_atmosphere(altitude_m)
    summary[altitude_m] = {
        "layer": layer_name(altitude_m),
        "temp_k": temp_k,
        "pressure_pa": pressure_pa,
    }
for altitude_m, card in summary.items():
    print(f"Altitude: {altitude_m} m")
    print(f" Layer: {card['layer']}")
    print(f" Temperature: {card['temp_k']:.2f} K")
    print(f" Pressure: {card['pressure_pa']:.2f} Pa")

# folders = {}

# for city in ["Bengaluru", "Hubballi"]:
#     first, _, _, _ = get_weather(city)
#     folders[city] = {
#         "temp_c": first,
#         "sky": "clear",
#     }
