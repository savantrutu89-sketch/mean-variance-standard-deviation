import phonenumbers
from phonenumbers import geocoder
import time
import random

def start_phone_tracer(target):
    print("[+] PhoneTracer v2.1 OSINT")
    print(f"[*] Target: {target}")
    print("[*] Initiating trace ...")

    # Simulated delay
    time.sleep(random.uniform(1, 2))

    # Parse phone number
    p = phonenumbers.parse(target)

    # Get location
    r = geocoder.description_for_number(p, "en")

    print(f"[+] Location: {r}")
    print("[+] Trace complete")

# Function call
start_phone_tracer("+14155552671")