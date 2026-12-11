runs = [
    {"name": "baseline", "trials": 6, "successes": 4},
    {"name": "open_chat", "trials": 6, "successes": 6},
    {"name": "time_gated", "trials": 4, "successes": 2},
]

perfect = any(ex["trials"] == ex["successes"] for ex in runs)
print("Does any setup have a 100% success rate?")
print("Yes" if perfect else "No")

trial5 = all(ex["trials"] >= 5 for ex in runs)
print("Did every setup run at least 5 trials?")
print("Yes" if trial5 else "No")

max_sr = max(ex["successes"]/ex["trials"] for ex in runs)
print(f"Best Success Rate: {max_sr:.2f}")
