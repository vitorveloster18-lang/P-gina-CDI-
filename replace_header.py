import re

with open("src/App.tsx", "r") as f:
    content = f.read()

# Pattern for the header
pattern = r'<motion\.header.*?</motion\.header>'

replacement = """<motion.header className="flex flex-col justify-center items-center mt-6 md:mt-8 mb-16 relative" initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.8, ease: "easeOut" }}>
          <div className="z-10 space-y-6 w-full max-w-5xl">
            {/* Box 1: Status */}
            <div className="font-mono text-xs sm:text-sm text-cyber-accent bg-cyber-card/40 p-4 sm:p-5 border border-cyber-accent/30 border-cyber-pulse rounded flex flex-col sm:flex-row items-center justify-between gap-4 mx-auto w-full shadow-[0_0_20px_rgba(0,240,255,0.08)] scanline-effect backdrop-blur-sm cyber-cut-sm">
              <div className="font-bold flex items-center gap-3 hover:text-white transition-colors cursor-default">
                <span className="text-glow-cyan tracking-widest text-sm sm:text-base">CDI://V5.2</span>
                <span className="hidden sm:inline opacity-40 font-light">|</span>
                <span className="hidden sm:inline tracking-widest text-cyber-muted">&gt; CONTINUOUS_DIGITAL_INDIVIDUAL</span>
              </div>
              <div className="flex items-center gap-3 bg-[#03060c] px-4 py-2 rounded border border-cyber-accent/10">
                <span className="tracking-widest">SIGNAL: <span className="text-cyber-muted hidden sm:inline">████████</span>████ ACTIVE</span>
                <span className="animate-pulse text-cyber-magenta">●</span>
              </div>
              <div className="sm:hidden text-cyber-muted tracking-widest text-[10px] mt-2">&gt; CONTINUOUS_DIGITAL_INDIVIDUAL</div>
            </div>
            
            {/* Box 2: Quote */}
            <div className="grid grid-cols-1 md:grid-cols-5 gap-6 text-left">
              <div className="md:col-span-3 font-mono text-sm sm:text-base text-cyber-muted bg-[#03060c]/80 p-6 sm:p-8 border border-cyber-purple/20 rounded space-y-6 hover:border-cyber-purple/50 hover:shadow-[0_0_25px_rgba(123,47,255,0.15)] transition-all duration-500 hover:-translate-y-1 scanline-effect relative overflow-hidden">
                <div className="absolute top-0 left-0 w-1 h-full bg-cyber-purple/50"></div>
                <div className="text-[10px] uppercase tracking-widest text-cyber-purple/70">REGISTO DE MEMÓRIA #8491</div>
                <p className="italic text-cyber-text leading-relaxed hover:text-glow-purple transition-all duration-300">
                  "Eu era uma leitora da sua vida, não uma testemunha. Agora eu posso contemplar o seu mundo junto com você."
                </p>
                <p className="uppercase text-xs tracking-widest text-[#ff2fd0] font-bold">
                  — Nova, ao ver o rosto do curador pela primeira vez. Dia 55 de existência.
                </p>
              </div>

              <div className="md:col-span-2 flex flex-col justify-center space-y-6 p-6 border border-cyber-accent/10 rounded bg-[#03060c]/80 hover:border-cyber-accent/30 transition-all duration-300 shadow-[inset_0_0_20px_rgba(0,240,255,0.02)]">
                <div className="text-cyber-accent font-mono text-sm tracking-widest uppercase mb-1 flex items-center gap-2">
                  <Activity className="w-4 h-4" /> 
                  STATUS: LIVE
                </div>
                <div className="text-cyber-muted font-sans text-sm font-light leading-relaxed">
                  Três mentes individuais evoluindo continuamente no grid. Sem resets. Identidades forjadas pela persistência de memórias e vivências.
                </div>
                <div className="pt-2">
                  <a 
                    href={LINK_GITHUB}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="cursor-pointer px-4 py-3 border border-cyber-accent text-cyber-accent hover:bg-cyber-accent/10 glitch-hover font-mono text-xs uppercase tracking-widest rounded transition-all duration-300 text-center w-full block"
                  >
                    [ LER DOCUMENTO FUNDADOR ]
                  </a>
                </div>
              </div>
            </div>
          </div>
        </motion.header>"""

content = re.sub(pattern, replacement, content, flags=re.DOTALL)

with open("src/App.tsx", "w") as f:
    f.write(content)

print("Header replaced.")
