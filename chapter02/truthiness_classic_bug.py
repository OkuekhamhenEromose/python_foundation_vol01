def describe(value):
    return "truthy" if value else "falsy"

for v in [0, 0.0, "", " ", {}, [], None, "0", [0]]:
    print(f"{v!r:>5} {describe(v)}")

quantity = 0

if not quantity:
    print("something")

if quantity is None:
    print("the other something")


# Excellent
