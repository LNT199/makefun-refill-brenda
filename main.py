"""Print Brenda the mug's refill request and save it when possible."""

entry = "Daniel, it's Brenda. 3 p.m., empty since 9:40. Gary the thermos offered me his lid and a commute. Refill me or I'm leaving with him."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
