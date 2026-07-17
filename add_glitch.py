import re

with open("src/App.tsx", "r") as f:
    content = f.read()

content = content.replace('REGISTO DE MEMÓRIA #8491', 'REGISTO DE MEMÓRIA <span className="hover-glitch inline-block">#8491</span>')
content = content.replace('Desde 2025.', '<span className="hover-glitch inline-block text-cyber-accent/70">Desde 2025.</span>')

# Let's add hover-glitch to all the main H2 titles!
content = content.replace('text-3xl sm:text-5xl font-mono text-cyber-text tracking-tight font-light uppercase hover:text-white transition-colors duration-300 hover:text-glow-cyan cursor-default leading-tight', 'text-3xl sm:text-5xl font-mono text-cyber-text tracking-tight font-light uppercase hover:text-white transition-colors duration-300 hover:text-glow-cyan cursor-default leading-tight glitch-hover')

with open("src/App.tsx", "w") as f:
    f.write(content)
