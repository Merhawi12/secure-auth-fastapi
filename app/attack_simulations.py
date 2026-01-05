# app/attack_simulations.py
# Demonstrates how authentication breaks WITHOUT defenses

import time
import jwt

#  Brute-force attack simulation
def brute_force_simulation():
    print("Simulating brute-force attack...")
    for i in range(10):
        print(f"Attempt {i+1}: Trying password 'password{i}'")
        time.sleep(0.3)

    print(" Without rate limiting → account compromised")
    print(" With rate limiting → attacker blocked")

# Token reuse attack
def stolen_token_attack(token):
    print("Using stolen token...")
    try:
        decoded = jwt.decode(token, options={"verify_signature": False})
        print(" Token reused successfully:", decoded)
        print("No expiration = high risk")
    except:
        print("Token invalid")

#  Password database leak
def password_leak_simulation():
    print("Leaked DB passwords:")
    print("$2b$12$KIX.... (bcrypt hash)")
    print(" Hashing prevents password recovery")

if __name__ == "__main__":
    brute_force_simulation()
    password_leak_simulation()
