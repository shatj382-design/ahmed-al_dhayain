// Dropdown Logic
document.addEventListener("DOMContentLoaded", function() {
  const toggles = document.querySelectorAll(".submenu-toggle");
  
  toggles.forEach(toggle => {
    toggle.addEventListener("click", function(e) {
      e.preventDefault();
      this.classList.toggle("active");
      
      // Toggle the parent class for styling
      const parent = this.closest('li');
      if (parent) {
          parent.classList.toggle("active-parent");
      }

      const submenu = this.nextElementSibling;
      if (submenu) {
        if (submenu.style.maxHeight) {
            submenu.style.maxHeight = null;
        } else {
            submenu.style.maxHeight = submenu.scrollHeight + "px";
        }
      }
    });
  });
});

// Canvas Background Effect
const canvas = document.getElementById('bg-canvas');
if (canvas) {
    const ctx = canvas.getContext('2d');
    let width, height;
    let particles = [];
    
    function resize() {
      width = canvas.width = window.innerWidth;
      height = canvas.height = window.innerHeight;
    }
    
    class Particle {
      constructor() {
        this.x = Math.random() * width;
        this.y = Math.random() * height;
        this.vx = (Math.random() - 0.5) * 1.5;
        this.vy = (Math.random() - 0.5) * 1.5;
        this.size = Math.random() * 3 + 1;
        this.color = 'rgba(99, 102, 241, ' + (Math.random() * 0.5) + ')'; // Indigo tint
      }
      
      update() {
        this.x += this.vx;
        this.y += this.vy;
        
        if (this.x < 0 || this.x > width) this.vx *= -1;
        if (this.y < 0 || this.y > height) this.vy *= -1;
      }
      
      draw() {
        ctx.beginPath();
        ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
        ctx.fillStyle = this.color;
        ctx.fill();
      }
    }
    
    function init() {
      particles = [];
      const count = Math.floor(width * height / 15000); // Responsive density
      for (let i = 0; i < count; i++) {
        particles.push(new Particle());
      }
    }
    
    // Mouse Interaction
    let mouse = { x: null, y: null };
    window.addEventListener('mousemove', (e) => {
      mouse.x = e.x;
      mouse.y = e.y;
    });
    
    function animate() {
      ctx.clearRect(0, 0, width, height);
      
      particles.forEach((p, index) => {
        p.update();
        p.draw();
        
        // Draw lines
        for (let j = index + 1; j < particles.length; j++) {
            const p2 = particles[j];
            const dx = p.x - p2.x;
            const dy = p.y - p2.y;
            const distance = Math.sqrt(dx*dx + dy*dy);
            
            if (distance < 120) {
                ctx.beginPath();
                ctx.strokeStyle = 'rgba(99, 102, 241, ' + (1 - distance/120) + ')';
                ctx.lineWidth = 0.5;
                ctx.moveTo(p.x, p.y);
                ctx.lineTo(p2.x, p2.y);
                ctx.stroke();
            }
        }

        // Mouse Repel/Attract
        if (mouse.x) {
            const dx = p.x - mouse.x;
            const dy = p.y - mouse.y;
            const distance = Math.sqrt(dx*dx + dy*dy);
            if (distance < 150) {
                 // Gentle push
                 const angle = Math.atan2(dy, dx);
                 p.vx += Math.cos(angle) * 0.05;
                 p.vy += Math.sin(angle) * 0.05;
            }
        }
      });
      
      requestAnimationFrame(animate);
    }
    
    window.addEventListener('resize', () => { resize(); init(); });
    resize();
    init();
    animate();
}
// End Canvas

// Sidebar Toggle Logic
document.addEventListener("DOMContentLoaded", function() {
    const menuToggle = document.querySelector(".menu-toggle");
    const sidebar = document.querySelector(".sidebar");
    
    if (menuToggle && sidebar) {
        menuToggle.addEventListener("click", function() {
            sidebar.classList.toggle("active");
        });
        
        document.addEventListener('click', function(event) {
            const isClickInside = sidebar.contains(event.target) || menuToggle.contains(event.target);
            if (!isClickInside && sidebar.classList.contains('active')) {
                sidebar.classList.remove('active');
            }
        });
    }
});
