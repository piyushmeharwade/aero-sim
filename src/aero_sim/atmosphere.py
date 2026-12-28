import math



G0 = 9.80665  # m/s^2
R_AIR = 287.0528  # J/(kg·K)
GAMMA = 1.4
T0 = 288.15  # K
P0 = 101325.0  # Pa
LAPSE = 0.0065  # K/m


def isa_atmosphere(altitude_m: float) -> tuple[float, float, float, float]:

    if 0 <= altitude_m < 11000:
        T_K = T0 - LAPSE * altitude_m
        P_Pa = P0 * (T_K / T0) ** (G0 / (R_AIR * LAPSE))

    elif 11000 <= altitude_m <= 20000:
        T_11 = T0 - LAPSE * 11000
        P_11 = P0 * (T_11 / T0) ** (G0 / (R_AIR * LAPSE))
        T_K = T_11
        P_Pa = P_11 * math.exp(-G0 * (altitude_m - 11000) / (R_AIR * T_K))

    else:
        raise ValueError("Altitude is out of range for the ISA model (0-20,000 m).")
    
    rho_kg_m3 = P_Pa / (R_AIR * T_K)
    a_mps = math.sqrt(GAMMA * R_AIR * T_K)
    return (T_K, P_Pa, rho_kg_m3, a_mps)


if __name__ == "__main__":
    try:
        altitude = float(input("Enter altitude in meters (0-20000): "))
        T_K, P_Pa, rho_kg_m3, a_mps = isa_atmosphere(altitude)
        print(
            f"At {altitude} m: Temperature = {T_K:.2f} K, "
            f"Pressure = {P_Pa:.2f} Pa, Density = {rho_kg_m3:.4f} kg/m^3, "
            f"Speed of Sound = {a_mps:.2f} m/s"
        )
    except ValueError as e:
        print(f"Error: {e}")


# def check_water(temp_c: float) -> tuple[str, float]:

#     if temp_c < -273.15:
#         raise ValueError("Temperature cannot be below -273.15 C.")

#     temp_k = temp_c + 273.15

#     if temp_c < 0.0:
#         return ("ice", temp_k)
#     elif temp_c < 100.0:
#         return ("liquid", temp_k)
#     else:
#         return ("steam", temp_k)


# if __name__ == "__main__":
#     try:
#         x = float(input("Enter a temperature in Celsius: "))
#         state, kelvin = check_water(x)
#         print(f"Water is in {state} state at {kelvin:.2f} K.")
#     except ValueError as e:
#         print(f"Error: {e}")