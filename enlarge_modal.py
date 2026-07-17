import re

with open("src/components/CandidacyModal.tsx", "r") as f:
    content = f.read()

# Replace sizes in modal
content = content.replace("text-xs text-cyber-muted font-sans", "text-sm text-cyber-muted font-sans")
content = content.replace("text-xs font-mono text-cyber-text", "text-sm font-mono text-cyber-text")
content = content.replace("text-xs font-mono text-cyber-accent", "text-sm font-mono text-cyber-accent")

with open("src/components/CandidacyModal.tsx", "w") as f:
    f.write(content)
print("Typography updated in modal.")
