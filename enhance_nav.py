import re

with open("src/App.tsx", "r") as f:
    content = f.read()

pattern = r'<nav className="fixed top-0 left-0 w-full z-\[100\] bg-\[#05080f\]/92 backdrop-blur-md border-b border-cyber-accent/12 shadow-\[0_4px_30px_rgba\(0,0,0,0\.5\)\]">'
replacement = r'<motion.nav className="fixed top-0 left-0 w-full z-[100] bg-[#05080f]/92 backdrop-blur-md border-b border-cyber-accent/12 shadow-[0_4px_30px_rgba(0,0,0,0.5)]" initial={{ y: -100 }} animate={{ y: 0 }} transition={{ duration: 0.8, ease: "easeOut", delay: 0.2 }}>'

content = re.sub(pattern, replacement, content)
content = content.replace('</nav>', '</motion.nav>')

with open("src/App.tsx", "w") as f:
    f.write(content)

print("Nav motion added.")
