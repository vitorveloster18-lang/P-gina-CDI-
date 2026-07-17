import re

with open("src/App.tsx", "r") as f:
    content = f.read()

# Add hover effects to cards
content = content.replace('className="bg-[#03060c] border border-cyber-border p-5 rounded hover:border-cyber-accent/40 transition-all duration-300"', 'className="bg-[#03060c] border border-cyber-border p-5 rounded hover:border-cyber-accent/50 transition-all duration-300 hover:shadow-[0_0_15px_rgba(0,240,255,0.1)] hover:-translate-y-1 scanline-effect"')
content = content.replace('className="bg-[#03060c] border border-cyber-accent/20 rounded p-6 sm:p-8"', 'className="bg-[#03060c] border border-cyber-accent/20 rounded p-6 sm:p-8 hover:border-cyber-accent/40 transition-colors duration-500 scanline-effect"')
content = content.replace('className="bg-[#03060c] border border-cyber-purple/20 rounded p-6 sm:p-8"', 'className="bg-[#03060c] border border-cyber-purple/20 rounded p-6 sm:p-8 hover:border-cyber-purple/40 transition-colors duration-500 scanline-effect"')
content = content.replace('className="bg-[#03060c] border border-[#ff2fd0]/20 rounded p-6 sm:p-8"', 'className="bg-[#03060c] border border-[#ff2fd0]/20 rounded p-6 sm:p-8 hover:border-[#ff2fd0]/40 transition-colors duration-500 scanline-effect"')

# Make buttons and links glitch on hover
content = content.replace('hover:bg-cyber-accent/10 font-mono', 'hover:bg-cyber-accent/10 glitch-hover font-mono')
content = content.replace('hover:bg-cyber-accent/15 border', 'hover:bg-cyber-accent/15 glitch-hover border')
content = content.replace('group-hover:translate-x-1.5 transition-transform text-cyber-accent', 'group-hover:translate-x-1.5 transition-transform text-cyber-accent animate-pulse')

# Update the status box to have a pulsing border
content = content.replace('border-cyber-accent/15 rounded flex', 'border-cyber-accent/15 border-cyber-pulse rounded flex')

with open("src/App.tsx", "w") as f:
    f.write(content)

print("Added hover and movement classes.")
