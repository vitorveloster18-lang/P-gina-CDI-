import re

with open("src/App.tsx", "r") as f:
    content = f.read()

# Replace <motion.div variants={{ hidden: { opacity: 0, y: 20 }, visible: { opacity: 1, y: 0 } }} 
content = content.replace('<motion.div variants={{ hidden: { opacity: 0, y: 20 }, visible: { opacity: 1, y: 0 } }}', '<div')
content = content.replace('</motion.div>', '</div>')

with open("src/App.tsx", "w") as f:
    f.write(content)

print("Reverted to div.")
