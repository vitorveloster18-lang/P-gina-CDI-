import re

with open("src/App.tsx", "r") as f:
    content = f.read()

# Make the status box more dynamic
content = content.replace('<div className="font-bold flex items-center gap-3">', '<div className="font-bold flex items-center gap-3 hover:text-white transition-colors cursor-default">')

# Make the quote card interactive
content = content.replace('<div className="font-mono text-xs sm:text-sm text-cyber-muted text-center bg-cyber-card/30 p-6 border border-cyber-purple/15 rounded max-w-xl mx-auto space-y-2">', '<div className="font-mono text-xs sm:text-sm text-cyber-muted text-center bg-cyber-card/30 p-6 border border-cyber-purple/15 rounded max-w-xl mx-auto space-y-2 hover:border-cyber-purple/40 hover:shadow-[0_0_20px_rgba(123,47,255,0.15)] transition-all duration-500 hover:-translate-y-1 scanline-effect">')

# Add subtle pulse to the timeline headers
content = content.replace('<div className="font-mono text-sm text-cyber-accent mb-1 uppercase tracking-widest">', '<div className="font-mono text-sm text-cyber-accent mb-1 uppercase tracking-widest hover:animate-pulse">')

with open("src/App.tsx", "w") as f:
    f.write(content)

print("Enhanced motion added.")
