import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update style tag
style_addition = """
        .glass-effect { backdrop-filter: blur(20px); background: rgba(53, 53, 52, 0.4); border: 1px solid rgba(233, 195, 73, 0.15); }
        .hero-glow { background: radial-gradient(circle at center, rgba(233, 195, 73, 0.08) 0%, transparent 70%); }
        
        /* New Animations */
        .animate-slide-up {
            animation: slideUp 0.8s cubic-bezier(0.16, 1, 0.3, 1) both;
        }
        @keyframes slideUp {
            0% { transform: translateY(40px); opacity: 0; }
            100% { transform: translateY(0); opacity: 1; }
        }
        @keyframes shimmer {
            100% { transform: translateX(100%); }
        }
        
        .steam {
            position: absolute;
            width: 40px;
            height: 40px;
            background: #fff;
            border-radius: 50%;
            filter: blur(14px);
            opacity: 0;
            pointer-events: none;
        }
        @keyframes rise {
            0% { transform: translateY(0) scale(1) translateX(0); opacity: 0; filter: blur(10px); }
            10% { opacity: 0.35; }
            50% { opacity: 0.2; filter: blur(20px); transform: translateY(-80px) scale(2.5) translateX(-15px); }
            100% { transform: translateY(-180px) scale(4) translateX(25px); opacity: 0; filter: blur(30px); }
        }
        
        .floating-bean {
            animation: float-bean 6s ease-in-out infinite;
            transform-origin: center;
        }
        @keyframes float-bean {
            0% { transform: translateY(0) rotate(0deg); }
            50% { transform: translateY(-30px) rotate(15deg); }
            100% { transform: translateY(0) rotate(0deg); }
        }
        
        img.coffee-cup-container {
            transform-style: preserve-3d;
            will-change: transform;
        }
        
        nav.nav-scrolled {
            background-color: rgba(12, 10, 9, 0.95);
            box-shadow: 0 4px 30px rgba(233, 195, 73, 0.05);
            backdrop-filter: blur(25px);
        }
        
        .reveal {
            opacity: 0;
            transform: translateY(30px);
            transition: all 0.8s cubic-bezier(0.16, 1, 0.3, 1);
        }
        .reveal.active {
            opacity: 1;
            transform: translateY(0);
        }
        
        /* Smooth section transitions */
        section {
            transition: background-color 0.5s ease;
        }
        
        /* Product Cards */
        .product-card {
            transition: all 0.5s cubic-bezier(0.25, 0.8, 0.25, 1);
        }
        .product-card:hover {
            transform: translateY(-12px);
            box-shadow: 0 25px 50px -12px rgba(233, 195, 73, 0.15);
        }
    </style>
"""

html = html.replace('.hero-glow { background: radial-gradient(circle at center, rgba(233, 195, 73, 0.08) 0%, transparent 70%); }\n    </style>', style_addition.strip())

# 2. Hero Replacement
old_hero = """<h1 class="text-6xl md:text-8xl font-serif text-on-surface mb-6 tracking-tight leading-none">
                Experience Coffee <br/>
<span class="text-primary italic">Like Never Before</span>
</h1>
<p class="font-body text-xl text-on-surface-variant max-w-2xl mx-auto mb-10 tracking-wide">
                Crafted for the Nocturnal Alchemist. A sensory journey through the deepest roasts and the finest precision.
            </p>
<div class="flex flex-col md:flex-row items-center justify-center gap-6">
<button class="bg-primary text-on-primary px-10 py-4 rounded-full font-bold text-lg tracking-wider hover:brightness-125 transition-all shadow-[0_0_40px_rgba(233,195,73,0.3)]">
                    Order Now
                </button>
<button class="border border-outline-variant text-on-surface px-10 py-4 rounded-full font-bold text-lg tracking-wider hover:bg-surface-container-highest transition-all">
                    Explore Blends
                </button>
</div>"""

new_hero = """<h1 class="text-6xl md:text-8xl font-serif text-on-surface mb-6 tracking-tight leading-none animate-slide-up" style="animation-delay: 0.1s;">
                Your Morning is Broken <br/>
<span class="text-primary italic drop-shadow-[0_0_20px_rgba(233,195,73,0.2)]">Without This Coffee</span>
</h1>
<p class="font-body text-xl text-on-surface-variant max-w-2xl mx-auto mb-10 tracking-wide animate-slide-up" style="animation-delay: 0.3s;">
                Freshly Roasted. Delivered Fast. No Bitter Taste.
            </p>
<div class="flex flex-col items-center gap-6 animate-slide-up" style="animation-delay: 0.5s;">
    <div class="flex flex-col md:flex-row items-center justify-center gap-6">
        <button class="group relative overflow-hidden bg-primary text-on-primary px-10 py-4 rounded-full font-bold text-lg tracking-wider transition-all duration-300 hover:scale-105 hover:shadow-[0_0_40px_rgba(233,195,73,0.5)]">
            <span class="relative z-10 flex items-center gap-2">Take Your First Sip ☕</span>
            <div class="absolute inset-0 h-full w-full bg-gradient-to-r from-transparent via-white/40 to-transparent -translate-x-[150%] group-hover:animate-[shimmer_1.5s_infinite]"></div>
        </button>
        <button class="border border-outline-variant text-on-surface px-10 py-4 rounded-full font-bold text-lg tracking-wider transition-all duration-300 hover:border-primary hover:text-primary hover:shadow-[0_0_20px_rgba(233,195,73,0.15)] hover:bg-surface-container-highest">
            Find Your Flavor
        </button>
    </div>
    <div class="text-sm font-semibold tracking-wide text-on-surface-variant flex items-center gap-2 mt-4 opacity-80">
        <span class="text-primary">⭐ 4.8/5</span> from 12,000+ coffee lovers &bull; 100% Arabica &bull; Fresh Roast
    </div>
</div>"""

if old_hero in html:
    html = html.replace(old_hero, new_hero)
else:
    print("Warning: old hero not found")

# 3. Add classes to floating beans
html = html.replace('rotate-12 blur-[2px] opacity-40', 'rotate-12 blur-[2px] opacity-60 z-20 floating-bean')
html = html.replace('-rotate-45 blur-[4px] opacity-30', '-rotate-45 blur-[3px] opacity-50 z-20 floating-bean')

# Add two more beans for depth
bean_additions = """<div class="absolute top-1/4 left-1/4 w-12 h-12 rotate-12 blur-[2px] opacity-60 z-20 floating-bean">"""
new_beans = """
<!-- Parallax back beans -->
<div class="floating-bean absolute top-1/3 right-1/4 w-8 h-8 rotate-45 blur-[4px] opacity-30 z-0" style="animation-delay: -2s;">
<img alt="" class="w-full h-full object-contain" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBHaGrrE1MVeS9-ltHZ3S0L0UVw_zRzsYP_bsShLacl5cfqFJJC58k4wOXCavXIVD1XWE-eLaxlQfKb10zff3uuD4tTd8kzZxgDvGfbacMXRQYpqb5WQgKmtX4k7ARlrmuSyYHrfz0MAmMb8FYO7IDKu--d8jxcHLqH9CDk2emHNI-4cqhc-fKCY3igENo1rWYfvMGz96RMBR8VR_ztwHVoLjAcFU71NNPCJYPslatlJcveDlPEXgm7GLyCsjIDWRJmIc4Umm1F1wnk"/>
</div>
<div class="floating-bean absolute bottom-1/4 left-1/3 w-10 h-10 -rotate-12 blur-[5px] opacity-25 z-0" style="animation-delay: -4s;">
<img alt="" class="w-full h-full object-contain" src="https://lh3.googleusercontent.com/aida-public/AB6AXuDQZ1Nf_UDvG6liOKELvvVB7GWj22Y8FhdXRM934K7WxnWeiT8dRdVXl4hyGVYUZv-IqLtx_qD5aLmUpBA_ftj7raQS2be2TBGa6uBdC7Q2y6fnyrXwxGASFRmQcr1J9meDhkOyannRolnzV0JUd2DrNcW4HhcMbVnAViFVCBp6CRSz5T9PnolgaipdD0ctroknv2cOA75rY6LxZJHDIpoX-Uh1kHU0JJdH7vb_PN_vxWPecY62h_hHZY9lILsTihMZiw0ciXmEjYa_"/>
</div>
<div class="absolute top-1/4 left-1/4 w-12 h-12 rotate-12 blur-[2px] opacity-60 z-20 floating-bean">"""

html = html.replace(bean_additions, new_beans)

# 4. Update the cup asset div for z-index, steam, and glow
old_cup = """<!-- Main 3D Asset Mockup -->
<div class="absolute bottom-0 w-full max-w-4xl opacity-90 pointer-events-none">
<img alt="" class="w-full h-auto translate-y-1/4" data-alt="Ultra-high resolution 3D render of a premium ceramic coffee cup with steam rising, floating coffee beans, and cinematic warm lighting" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBCVW0wd0be7c1yTZBxSvvk3JuUkjLpFy6CD6QNB6yj2dUvJkmImB0kiHIrsiGRvp7_9xkbk9JEpaidk_7ZEsAJWCFI_h3KAe6e3K-UBrFKvhKvSDeGhVtYzWfnCHJ3McOPm_0Ib4dlxro3sE2LKB2X4ErwxZDCg5qJnu0r9HhPZtitI6uTuIlRoPfR15m2dBbNXf_fL-vn9GOtbUZxDhpKBsotk6D_OmDp6ZND8K17J1JuWW3vwu4CwbWNgeiZg5eEobRDKRzOVFN7"/>
</div>"""

new_cup = """<!-- Main 3D Asset Mockup -->
<div id="coffeeCupWrapper" class="absolute bottom-0 w-full max-w-5xl opacity-100 pointer-events-none z-10 flex justify-center translate-y-[10%] drop-shadow-[0_20px_40px_rgba(0,0,0,0.5)]">
    <!-- Center Glow behind cup -->
    <div class="absolute top-[30%] left-1/2 -translate-x-1/2 w-[400px] h-[300px] bg-primary/20 blur-[100px] rounded-full z-[-1] transition-all duration-700"></div>
    <div id="steamContainer" class="absolute top-[20%] left-1/2 w-[200px] h-[250px] -translate-x-[45%] translate-y-[-50%] z-[5] opacity-80 mix-blend-screen overflow-visible"></div>
    <img alt="" class="coffee-cup-container w-full h-auto translate-y-[15%] transition-transform duration-500 ease-out z-10 object-contain scale-[1.15]" data-alt="Ultra-high resolution 3D render of a premium ceramic coffee cup with steam rising, floating coffee beans, and cinematic warm lighting" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBCVW0wd0be7c1yTZBxSvvk3JuUkjLpFy6CD6QNB6yj2dUvJkmImB0kiHIrsiGRvp7_9xkbk9JEpaidk_7ZEsAJWCFI_h3KAe6e3K-UBrFKvhKvSDeGhVtYzWfnCHJ3McOPm_0Ib4dlxro3sE2LKB2X4ErwxZDCg5qJnu0r9HhPZtitI6uTuIlRoPfR15m2dBbNXf_fL-vn9GOtbUZxDhpKBsotk6D_OmDp6ZND8K17J1JuWW3vwu4CwbWNgeiZg5eEobRDKRzOVFN7"/>
</div>"""

html = html.replace(old_cup, new_cup)

# Add reveal triggers to sections, adjust padding
html = html.replace('<section class="py-32 px-8 bg-surface">', '<section class="py-32 px-8 bg-surface reveal">')
html = html.replace('<section class="py-32 bg-surface-container-lowest relative overflow-hidden">', '<section class="py-32 bg-surface-container-lowest relative overflow-hidden reveal">')
html = html.replace('<section class="py-32 bg-surface">', '<section class="py-32 bg-surface reveal">')
html = html.replace('<section class="py-32 bg-surface-container-lowest">', '<section class="py-32 bg-surface-container-lowest reveal">')
html = html.replace('<section class="py-32 relative overflow-hidden">', '<section class="py-32 relative overflow-hidden reveal">')

# Enhance Product Cards
html = html.replace('group relative bg-surface-container-high rounded-xl p-8 transition-all duration-500 hover:bg-surface-container-highest hover:-translate-y-4', 'group relative bg-surface-container-high rounded-xl p-8 product-card')

# Add trailing script for parallax, steam, scroll functionality
js_script = """
<!-- Interactive Scripts -->
<script>
document.addEventListener('DOMContentLoaded', () => {
    // 1. Steam particle generator
    const steamContainer = document.getElementById('steamContainer');
    if(steamContainer) {
        setInterval(() => {
            const steam = document.createElement('div');
            steam.className = 'steam';
            steam.style.left = `${Math.random() * 60 + 20}%`;
            steam.style.animation = `rise ${Math.random() * 2 + 3}s ease-in-out forwards`;
            steamContainer.appendChild(steam);
            
            setTimeout(() => {
                steam.remove();
            }, 6000);
        }, 300);
    }
    
    // 2. Advanced Parallax and Mouse Tilt (Hero Section)
    const heroSection = document.querySelector('section.relative.h-screen');
    const coffeeCup = document.querySelector('.coffee-cup-container');
    const floatingBeans = document.querySelectorAll('.floating-bean');
    
    if(heroSection && coffeeCup) {
        heroSection.addEventListener('mousemove', (e) => {
            const x = (window.innerWidth / 2 - e.pageX) / 40;
            const y = (window.innerHeight / 2 - e.pageY) / 40;
            
            // Apply slight 3D tilt and translate to the cup
            coffeeCup.style.transform = `rotateY(${-x * 0.8}deg) rotateX(${y * 0.8}deg) translateY(15%) translateX(${x}px) scale(1.15)`;
            
            // Move beans at varying speeds for parallax
            floatingBeans.forEach((bean, index) => {
                const speed = (index + 2) * 8;
                bean.style.transform = `translateX(${-x * speed * 0.1}px) translateY(${y * speed * 0.1}px)`;
            });
        });
        
        heroSection.addEventListener('mouseleave', () => {
            coffeeCup.style.transform = `rotateY(0deg) rotateX(0deg) translateY(15%) translateX(0) scale(1.15)`;
            floatingBeans.forEach(bean => {
                bean.style.transform = `translateX(0) translateY(0)`;
            });
        });
    }

    // 3. Scroll Reveal via IntersectionObserver
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('active');
            }
        });
    }, { threshold: 0.15, rootMargin: "0px" });

    document.querySelectorAll('.reveal').forEach(el => observer.observe(el));
    
    // 4. Sticky Navbar Styling
    const nav = document.querySelector('nav');
    window.addEventListener('scroll', () => {
        if(window.scrollY > 80) {
            nav.classList.add('nav-scrolled');
            nav.classList.replace('bg-stone-950/80', 'bg-transparent'); // handled by nav-scrolled
        } else {
            nav.classList.remove('nav-scrolled');
            nav.classList.replace('bg-transparent', 'bg-stone-950/80');
        }
    });
});
</script>
</body></html>
"""

html = html.replace('</body></html>', js_script.strip())

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
