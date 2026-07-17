import re

with open("src/App.tsx", "r") as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if "variants={{ hidden: { opacity: 0, y: 20 }, visible: { opacity: 1, y: 0 } }}" in line:
        # Find the next </div> at the same indentation
        indent = len(line) - len(line.lstrip())
        for j in range(i + 1, len(lines)):
            if lines[j].startswith(" " * indent + "</div>"):
                lines[j] = " " * indent + "</motion.div>\n"
                break

with open("src/App.tsx", "w") as f:
    f.writelines(lines)

print("Closing tags replaced.")
