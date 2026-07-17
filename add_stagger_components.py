import re

with open("src/App.tsx", "r") as f:
    content = f.read()

stagger_components = """
const containerVariants = {
  hidden: { opacity: 0 },
  visible: {
    opacity: 1,
    transition: {
      staggerChildren: 0.15,
      delayChildren: 0.2
    }
  }
};

const itemVariants = {
  hidden: { opacity: 0, y: 20 },
  visible: { 
    opacity: 1, 
    y: 0,
    transition: { type: "spring", stiffness: 100, damping: 20 }
  }
};
"""

# Add it after imports and before the App component
content = content.replace('function App() {', stagger_components + '\n\nexport default function App() {')
content = content.replace('export default export default', 'export default')

with open("src/App.tsx", "w") as f:
    f.write(content)

print("Stagger variants added.")
