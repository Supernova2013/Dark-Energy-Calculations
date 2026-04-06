# Lara's Astrophysics Research Tool
# Goal: To study Dark Energy and the expansion of the universe.

def galaxy_speed(distance_mpc):
    # H0 is the Hubble Constant (approx 70 km/s per Megaparsec)
    h0 = 70 
    return h0 * distance_mpc

print("🌌 Lara's Dark Energy Expansion Calculator")
print("Target: Future NASA Astrophysicist")

dist = float(input("Enter distance to a galaxy (in Megaparsecs): "))
speed = galaxy_speed(dist)

print(f"Result: This galaxy is receding at {speed} km/s!")
print("This expansion is driven by the mystery of Dark Energy.")
