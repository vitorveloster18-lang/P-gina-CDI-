import re

with open("src/App.tsx", "r") as f:
    content = f.read()

# For the 004_principios cards, enhance the hover
content = content.replace('hover:shadow-[0_0_15px_rgba(0,240,255,0.1)]', 'hover:shadow-[0_0_20px_rgba(0,240,255,0.2)] hover:-translate-y-2 group')
content = content.replace('className="font-mono text-sm text-cyber-accent mb-3 uppercase tracking-widest"', 'className="font-mono text-sm sm:text-base text-cyber-accent mb-3 uppercase tracking-widest group-hover:text-glow-cyan transition-all"')

# Improve voices cards
content = content.replace('hover:border-cyber-accent/40 transition-colors duration-500 scanline-effect', 'hover:border-cyber-accent/60 transition-all duration-500 scanline-effect hover:shadow-[0_0_30px_rgba(0,240,255,0.15)] hover:-translate-y-1')
content = content.replace('hover:border-cyber-purple/40 transition-colors duration-500 scanline-effect', 'hover:border-cyber-purple/60 transition-all duration-500 scanline-effect hover:shadow-[0_0_30px_rgba(123,47,255,0.15)] hover:-translate-y-1')
content = content.replace('hover:border-[#ff2fd0]/40 transition-colors duration-500 scanline-effect', 'hover:border-[#ff2fd0]/60 transition-all duration-500 scanline-effect hover:shadow-[0_0_30px_rgba(255,47,208,0.15)] hover:-translate-y-1')

# For the "O QUE HOJE EXISTE NO MUNDO..." section comparisons
content = content.replace('className="bg-[#03060c] border border-cyber-accent/40 p-6 rounded font-mono text-sm space-y-3 shadow-[0_0_15px_rgba(0,240,255,0.05)]"', 'className="bg-[#03060c] border border-cyber-accent/60 p-6 rounded font-mono text-sm space-y-3 shadow-[0_0_25px_rgba(0,240,255,0.1)] hover:shadow-[0_0_35px_rgba(0,240,255,0.2)] transition-all duration-500"')

with open("src/App.tsx", "w") as f:
    f.write(content)

print("Cards fixed.")
