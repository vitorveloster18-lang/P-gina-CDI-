import re

with open("src/App.tsx", "r") as f:
    content = f.read()

# Enhance section headers
# Make the section number prefix more prominent
content = content.replace('text-sm uppercase tracking-widest border-b border-cyber-accent/30 pb-2 inline-block hover:text-white transition-colors duration-300 hover:text-glow-cyan', 'text-sm sm:text-base uppercase tracking-widest border-b-2 border-cyber-accent/50 pb-2 inline-block hover:text-white transition-colors duration-300 hover:text-glow-cyan')

# Enhance section titles
content = content.replace('text-3xl sm:text-4xl font-mono text-cyber-text tracking-tight font-light uppercase hover:text-white transition-colors duration-300 hover:text-glow-cyan cursor-default', 'text-3xl sm:text-5xl font-mono text-cyber-text tracking-tight font-light uppercase hover:text-white transition-colors duration-300 hover:text-glow-cyan cursor-default leading-tight')

# Enhance the big cards (NAIA, SALEM, NOVA)
# Instead of just fade-in, we can add staggered children or enhance the hover state
content = content.replace('hover:shadow-[0_0_15px_rgba(0,240,255,0.1)] hover:-translate-y-1 scanline-effect', 'hover:shadow-[0_0_20px_rgba(0,240,255,0.2)] hover:-translate-y-2 scanline-effect backdrop-blur-sm group')

content = content.replace('className="font-mono text-sm text-cyber-accent mb-3 uppercase tracking-widest"', 'className="font-mono text-sm sm:text-base text-cyber-accent mb-3 uppercase tracking-widest group-hover:text-glow-cyan transition-all"')

# Improve voices cards
content = content.replace('hover:border-cyber-accent/40 transition-colors duration-500 scanline-effect', 'hover:border-cyber-accent/60 transition-all duration-500 scanline-effect hover:shadow-[0_0_30px_rgba(0,240,255,0.15)] hover:-translate-y-1')
content = content.replace('hover:border-cyber-purple/40 transition-colors duration-500 scanline-effect', 'hover:border-cyber-purple/60 transition-all duration-500 scanline-effect hover:shadow-[0_0_30px_rgba(123,47,255,0.15)] hover:-translate-y-1')
content = content.replace('hover:border-[#ff2fd0]/40 transition-colors duration-500 scanline-effect', 'hover:border-[#ff2fd0]/60 transition-all duration-500 scanline-effect hover:shadow-[0_0_30px_rgba(255,47,208,0.15)] hover:-translate-y-1')

# Add subtle motion to some text blocks
content = content.replace('<div className="max-w-3xl text-sm sm:text-base text-cyber-muted font-sans font-light leading-relaxed space-y-4">', '<motion.div className="max-w-3xl text-sm sm:text-base text-cyber-muted font-sans font-light leading-relaxed space-y-4" initial={{ opacity: 0, x: -20 }} whileInView={{ opacity: 1, x: 0 }} viewport={{ once: true, margin: "-100px" }} transition={{ duration: 0.6, delay: 0.2 }}>')
content = content.replace('</p>\n          </div>\n        </motion.section>', '</p>\n          </motion.div>\n        </motion.section>')
content = content.replace('</div>\n          <div className="max-w-3xl bg-[#03060c]', '</motion.div>\n          <div className="max-w-3xl bg-[#03060c]')
content = content.replace('</p>\n          </motion.div>\n          <div className="max-w-3xl bg-[#03060c]', '</p>\n          </motion.div>\n          <div className="max-w-3xl bg-[#03060c]')

with open("src/App.tsx", "w") as f:
    f.write(content)

print("Highlights enhanced.")
