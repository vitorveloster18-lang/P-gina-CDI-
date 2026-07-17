import re

with open("src/App.tsx", "r") as f:
    lines = f.readlines()

grid_lines = []
for i, line in enumerate(lines):
    if "variants={containerVariants}" in line:
        grid_lines.append(i)

for grid_idx in grid_lines:
    # Find matching closing tag
    indent = len(lines[grid_idx]) - len(lines[grid_idx].lstrip())
    
    for j in range(grid_idx + 1, len(lines)):
        if lines[j].startswith(" " * indent + "</div>"):
            lines[j] = " " * indent + "</motion.div>\n"
            break

with open("src/App.tsx", "w") as f:
    f.writelines(lines)

print("Parent tags fixed.")
