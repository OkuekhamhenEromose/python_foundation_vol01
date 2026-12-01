meaning = 450
message = "right on" if meaning > 10 else "not today"

print(meaning)

if meaning > 10:
    print("right on")
else:
    print("not today")

def verdict(value: int, threshold: int = 10) -> str:
    return "right on" if value > threshold else "not today"

print(verdict(43), verdict(3))
