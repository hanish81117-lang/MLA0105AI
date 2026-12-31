# Q1: Intelligent Agent for a Smart Home

def perceive(env):
    print("\nRoom:", env["room"])
    print(" Temp:", env["temp"], "C  Light:", env["light"], "lux")
    print(" Motion:", env["motion"], " Smoke:", env["smoke"])
    return env

def decide(p):
    actions = []
    if p["smoke"]:
        actions.append("Sound alarm")
    if p["temp"] > 28 and p["motion"]:
        actions.append("Turn ON AC")
    elif p["temp"] < 18 and p["motion"]:
        actions.append("Turn ON heater")
    if p["motion"] and p["light"] < 200:
        actions.append("Turn ON lights")
    if not p["motion"]:
        actions.append("Turn OFF lights and AC")
    return actions or ["No action needed"]

def act(actions):
    for a in actions:
        print(" Action:", a)

rooms = [
    {"room": "Living Room", "temp": 32,
     "light": 120, "motion": True, "smoke": False},
    {"room": "Bedroom", "temp": 24,
     "light": 300, "motion": False, "smoke": False},
    {"room": "Kitchen", "temp": 30,
     "light": 250, "motion": True, "smoke": True},
    {"room": "Study Room", "temp": 16,
     "light": 90, "motion": True, "smoke": False},
]

for r in rooms:
    act(decide(perceive(r)))
