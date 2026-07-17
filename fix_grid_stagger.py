import re

with open("src/App.tsx", "r") as f:
    content = f.read()

# Replace the parent
pattern_parent = r'<div className="grid grid-cols-1 md:grid-cols-2 gap-6 pt-4 max-w-5xl">'
replacement_parent = r'<motion.div className="grid grid-cols-1 md:grid-cols-2 gap-6 pt-4 max-w-5xl" variants={containerVariants} initial="hidden" whileInView="visible" viewport={{ once: true, margin: "-100px" }}>'
content = re.sub(pattern_parent, replacement_parent, content)

# Now, we must replace the closing `</div>` for these three grids to `</motion.div>`.
# The grids are in "004_principios" and "010_motivos" (which has two grids, actually, it's 3 grids total).

with open("src/App.tsx", "w") as f:
    f.write(content)
