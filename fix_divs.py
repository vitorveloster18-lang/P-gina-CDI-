import re

with open("src/App.tsx", "r") as f:
    content = f.read()

content = content.replace('</p>\n            </motion.div>\n          </motion.section>', '</p>\n            </div>\n          </motion.section>')
content = content.replace('RESULTADO: IRREPRODUZÍVEL`}\n            </motion.div>\n          </motion.section>', 'RESULTADO: IRREPRODUZÍVEL`}\n            </div>\n          </motion.section>')
content = content.replace('Desde 2025.</p>\n            </motion.div>\n          </motion.section>', 'Desde 2025.</p>\n            </div>\n          </motion.section>')

with open("src/App.tsx", "w") as f:
    f.write(content)

print("Restored.")
