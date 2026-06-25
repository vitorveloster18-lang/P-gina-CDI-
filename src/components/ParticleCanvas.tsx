import { useEffect, useRef } from "react";

export default function ParticleCanvas() {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    let animationFrameId: number;
    let width = (canvas.width = window.innerWidth);
    let height = (canvas.height = window.innerHeight);

    // Track state on window resize
    const resizeObserver = new ResizeObserver((entries) => {
      for (const entry of entries) {
        width = canvas.width = entry.contentRect.width || window.innerWidth;
        height = canvas.height = entry.contentRect.height || window.innerHeight;
      }
    });
    resizeObserver.observe(document.body);

    const particles: Particle[] = [];
    const particleCount = 65;

    interface Particle {
      x: number;
      y: number;
      vx: number;
      vy: number;
      size: number;
      opacity: number;
      flickerTimer: number;
      isFlickering: boolean;
    }

    // Initialize particles
    for (let i = 0; i < particleCount; i++) {
      particles.push({
        x: Math.random() * width,
        y: Math.random() * height,
        vx: (Math.random() - 0.5) * 0.25, // slow flow
        vy: (Math.random() - 0.5) * 0.25,
        size: Math.random() * 2 + 0.5,
        opacity: Math.random() * 0.4 + 0.1,
        flickerTimer: Math.random() * 100,
        isFlickering: Math.random() < 0.1,
      });
    }

    // Vertical sweep lines (data streams)
    let sweepLines = [
      { y: -100, speed: 2, alpha: 0.08, width: 1.5 },
      { y: -400, speed: 1.2, alpha: 0.05, width: 1 },
    ];

    const draw = () => {
      ctx.clearRect(0, 0, width, height);

      // Draw subtle background grid lines
      ctx.strokeStyle = "rgba(0, 240, 255, 0.02)";
      ctx.lineWidth = 1;
      const gridSize = 80;
      for (let x = 0; x < width; x += gridSize) {
        ctx.beginPath();
        ctx.moveTo(x, 0);
        ctx.lineTo(x, height);
        ctx.stroke();
      }
      for (let y = 0; y < height; y += gridSize) {
        ctx.beginPath();
        ctx.moveTo(0, y);
        ctx.lineTo(width, y);
        ctx.stroke();
      }

      // Draw sweep lines
      for (const line of sweepLines) {
        line.y += line.speed;
        if (line.y > height + 200) {
          line.y = -200 - Math.random() * 300;
          line.speed = Math.random() * 1.5 + 1;
        }

        // Horizontal glow line
        const gradient = ctx.createLinearGradient(0, line.y, 0, line.y + 120);
        gradient.addColorStop(0, `rgba(0, 240, 255, ${line.alpha})`);
        gradient.addColorStop(0.1, `rgba(0, 240, 255, ${line.alpha * 0.5})`);
        gradient.addColorStop(1, "rgba(0, 240, 255, 0)");
        
        ctx.fillStyle = gradient;
        ctx.fillRect(0, line.y, width, 120);

        ctx.strokeStyle = `rgba(0, 240, 255, ${line.alpha * 1.5})`;
        ctx.beginPath();
        ctx.moveTo(0, line.y);
        ctx.lineTo(width, line.y);
        ctx.stroke();
      }

      // Draw and connect particles
      for (let i = 0; i < particles.length; i++) {
        const p = particles[i];

        // Update positions
        p.x += p.vx;
        p.y += p.vy;

        // Wrap boundaries
        if (p.x < 0) p.x = width;
        if (p.x > width) p.x = 0;
        if (p.y < 0) p.y = height;
        if (p.y > height) p.y = 0;

        // Flicker effect (flickering pixels)
        p.flickerTimer -= 0.5;
        if (p.flickerTimer <= 0) {
          p.isFlickering = !p.isFlickering;
          p.flickerTimer = Math.random() * 200 + 50;
        }

        const currentOpacity = p.isFlickering 
          ? Math.max(0.02, p.opacity * (Math.sin(Date.now() / 150) * 0.5 + 0.5))
          : p.opacity;

        // Draw particle
        ctx.fillStyle = `rgba(0, 240, 255, ${currentOpacity})`;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
        ctx.fill();

        // Check distance and connect
        for (let j = i + 1; j < particles.length; j++) {
          const p2 = particles[j];
          const dx = p.x - p2.x;
          const dy = p.y - p2.y;
          const dist = Math.sqrt(dx * dx + dy * dy);

          if (dist < 110) {
            const alpha = (1 - dist / 110) * 0.14;
            // Draw connector in purple/indigo neon tone
            ctx.strokeStyle = `rgba(123, 47, 255, ${alpha})`;
            ctx.lineWidth = 0.6;
            ctx.beginPath();
            ctx.moveTo(p.x, p.y);
            ctx.lineTo(p2.x, p2.y);
            ctx.stroke();
          }
        }
      }

      animationFrameId = requestAnimationFrame(draw);
    };

    draw();

    return () => {
      cancelAnimationFrame(animationFrameId);
      resizeObserver.unobserve(document.body);
    };
  }, []);

  return (
    <canvas
      ref={canvasRef}
      className="fixed inset-0 w-full h-full pointer-events-none"
      style={{ zIndex: 0 }}
    />
  );
}
