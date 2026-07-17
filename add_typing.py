import re

with open("src/App.tsx", "r") as f:
    content = f.read()

# Apply typewriter to the signal text
content = content.replace('<span className="tracking-widest">SIGNAL: <span className="text-cyber-muted hidden sm:inline">████████</span>████ ACTIVE</span>', '<span className="tracking-widest typewriter-text inline-block">SIGNAL: <span className="text-cyber-muted hidden sm:inline">████████</span>████ ACTIVE</span>')

# Apply typewriter to the subtext
content = content.replace('<span className="hidden sm:inline tracking-widest text-cyber-muted">&gt; CONTINUOUS_DIGITAL_INDIVIDUAL</span>', '<span className="hidden sm:inline tracking-widest text-cyber-muted typewriter-text">&gt; CONTINUOUS_DIGITAL_INDIVIDUAL</span>')

with open("src/App.tsx", "w") as f:
    f.write(content)
