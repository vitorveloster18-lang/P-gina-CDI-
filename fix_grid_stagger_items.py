import re

with open("src/App.tsx", "r") as f:
    content = f.read()

pattern = r'<div className="bg-\[#03060c\] border border-cyber-border p-5 rounded hover:border-cyber-accent/50 transition-all duration-300 hover:shadow-\[0_0_20px_rgba\(0,240,255,0\.2\)\] hover:-translate-y-2 scanline-effect backdrop-blur-sm group">'
replacement = r'<motion.div variants={itemVariants} className="bg-[#03060c] border border-cyber-border p-5 rounded hover:border-cyber-accent/50 transition-all duration-300 hover:shadow-[0_0_20px_rgba(0,240,255,0.2)] hover:-translate-y-2 scanline-effect backdrop-blur-sm group">'
content = re.sub(pattern, replacement, content)

with open("src/App.tsx", "w") as f:
    f.write(content)
