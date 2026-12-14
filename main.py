import os
parts = []
parts.append("You set five alarms ")
parts.append("and put none of us in charge; ")
parts.append("at 6:40 I assumed ")
parts.append("the 6:45 one had the meeting, ")
parts.append("and it assumed I did.")
entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(entry)
print(entry)
