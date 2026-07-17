import re

with open("src/App.tsx", "r") as f:
    content = f.read()

# I will replace the `<div` with `<motion.div` and add variants.
# Since it's inside `src/App.tsx` and we know the exact lines, let's just do a string replace, but we must also replace the closing tags.
# It's safer to use Python to find the div and its matching closing tag, or just replace both if they are simple.

# Because the items in 004 and 010 use this class, let's replace them carefully.

pattern = r'<div className="bg-\[#03060c\] border border-cyber-border p-5 rounded hover:border-cyber-accent/50 transition-all duration-300 hover:shadow-\[0_0_20px_rgba\(0,240,255,0\.2\)\] hover:-translate-y-2 scanline-effect backdrop-blur-sm group">'
replacement = r'<motion.div variants={{ hidden: { opacity: 0, y: 20 }, visible: { opacity: 1, y: 0 } }} className="bg-[#03060c] border border-cyber-border p-5 rounded hover:border-cyber-accent/50 transition-all duration-300 hover:shadow-[0_0_20px_rgba(0,240,255,0.2)] hover:-translate-y-2 scanline-effect backdrop-blur-sm group">'

content = re.sub(pattern, replacement, content)

# I have to replace exactly 10 closing `</div>` tags.
# In the original file, each of these 10 blocks has a specific structure.
# Let's just do it manually with sed since we know the line numbers roughly, wait line numbers change.

with open("src/App.tsx", "w") as f:
    f.write(content)

print("Opening tags replaced.")
