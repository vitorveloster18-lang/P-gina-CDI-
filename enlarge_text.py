import re

with open("src/App.tsx", "r") as f:
    content = f.read()

# Replace sizes
content = content.replace("text-sm sm:text-base", "text-base sm:text-lg")
content = content.replace("text-xs sm:text-sm", "text-sm sm:text-base")
content = content.replace("text-[11px] sm:text-xs", "text-xs sm:text-sm")
content = content.replace("text-[10px] sm:text-xs", "text-xs sm:text-sm")
content = content.replace("text-2xl sm:text-3xl", "text-3xl sm:text-4xl")

with open("src/App.tsx", "w") as f:
    f.write(content)
print("Typography updated.")
