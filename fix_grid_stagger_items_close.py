import re

with open("src/App.tsx", "r") as f:
    lines = f.readlines()

item_lines = []
for i, line in enumerate(lines):
    if "variants={itemVariants}" in line:
        item_lines.append(i)

for item_idx in item_lines:
    indent = len(lines[item_idx]) - len(lines[item_idx].lstrip())
    for j in range(item_idx + 1, len(lines)):
        if lines[j].startswith(" " * indent + "</div>"):
            lines[j] = " " * indent + "</motion.div>\n"
            break

with open("src/App.tsx", "w") as f:
    f.writelines(lines)
