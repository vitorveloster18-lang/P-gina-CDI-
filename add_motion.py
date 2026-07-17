import re

with open("src/App.tsx", "r") as f:
    content = f.read()

# Replace <section id="XYZ" className="ABC"> with <motion.section ...>
pattern = r'<section([^>]*)>'
replacement = r'<motion.section\1 initial={{ opacity: 0, y: 40 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true, margin: "-100px" }} transition={{ duration: 0.7, ease: "easeOut" }}>'
content = re.sub(pattern, replacement, content)

content = content.replace("</section>", "</motion.section>")

# Let's also wrap the hero section's header
header_pattern = r'<header([^>]*)>'
header_replacement = r'<motion.header\1 initial={{ opacity: 0, scale: 0.95 }} animate={{ opacity: 1, scale: 1 }} transition={{ duration: 0.8, ease: "easeOut" }}>'
content = re.sub(header_pattern, header_replacement, content)
content = content.replace("</header>", "</motion.header>")


with open("src/App.tsx", "w") as f:
    f.write(content)

print("Motion added.")
