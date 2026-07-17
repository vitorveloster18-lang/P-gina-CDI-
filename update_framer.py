import re

with open("src/App.tsx", "r") as f:
    content = f.read()

# Make the grid elements inside 'principios' stagger
content = content.replace('<div className="grid grid-cols-1 md:grid-cols-2 gap-6 mt-8">', '<motion.div className="grid grid-cols-1 md:grid-cols-2 gap-6 mt-8" initial="hidden" whileInView="visible" viewport={{ once: true, margin: "-50px" }} variants={{ hidden: { opacity: 0 }, visible: { opacity: 1, transition: { staggerChildren: 0.15 } } }}>')

# Now add variants to the items inside that grid.
# The items currently start with: <div className="bg-[#03060c] border border-cyber-border p-5 rounded hover:border-cyber-accent/50 transition-all duration-300 hover:shadow-[0_0_20px_rgba(0,240,255,0.2)] hover:-translate-y-2 group hover:-translate-y-1 scanline-effect">
pattern = r'<div className="bg-\[#03060c\] border border-cyber-border p-5 rounded hover:border-cyber-accent/50 transition-all duration-300 hover:shadow-\[0_0_20px_rgba\(0,240,255,0\.2\)\] hover:-translate-y-2 group hover:-translate-y-1 scanline-effect">'
replacement = r'<motion.div variants={{ hidden: { opacity: 0, y: 20 }, visible: { opacity: 1, y: 0 } }} className="bg-[#03060c] border border-cyber-border p-5 rounded hover:border-cyber-accent/50 transition-all duration-300 hover:shadow-[0_0_20px_rgba(0,240,255,0.2)] hover:-translate-y-2 group scanline-effect">'

content = re.sub(pattern, replacement, content)

# And close the motion.div for the grid
content = content.replace('</div>\n        </motion.section>', '</motion.div>\n        </motion.section>', 1) 
# I need to be careful with replace

with open("src/App.tsx", "w") as f:
    f.write(content)

print("Stagger added.")
