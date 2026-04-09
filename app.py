"""
🎂 Happy Birthday Likhita! 💛
A premium, emotional birthday surprise website built with Streamlit.
"""

import streamlit as st
import base64
import datetime
import random
import math

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Happy Birthday Likhita 💛",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Load image data ───────────────────────────────────────────────────────────
try:
    from image_data import likhita1, likhita2, likhita3, likhita4, likhita5, bts, rama
    IMAGES_LOADED = True
except ImportError:
    IMAGES_LOADED = False
    likhita1 = likhita2 = likhita3 = likhita4 = likhita5 = bts = rama = ""

def img_tag(b64: str, cls: str = "", style: str = "") -> str:
    return f'<img src="data:image/jpeg;base64,{b64}" class="{cls}" style="{style}" />'


# ── Global CSS ────────────────────────────────────────────────────────────────
def inject_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Lato:wght@300;400;700&family=Dancing+Script:wght@600;700&display=swap');

    /* ── Reset & base ── */
    html, body, [data-testid="stAppViewContainer"] {
        margin: 0; padding: 0;
        background: #0d0a00;
        color: #fff5d6;
        font-family: 'Lato', sans-serif;
    }
    [data-testid="stAppViewContainer"] > .main { padding: 0 !important; }
    [data-testid="stHeader"], footer { display: none !important; }
    .block-container { padding: 0 !important; max-width: 100% !important; }
    section[data-testid="stVerticalBlock"] { gap: 0 !important; }
    div[data-testid="stVerticalBlock"] > div { padding: 0 !important; }

    /* ── Scrollbar ── */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: #0d0a00; }
    ::-webkit-scrollbar-thumb { background: #f5c842; border-radius: 3px; }

    /* ── Floating particles canvas layer ── */
    #particles-canvas {
        position: fixed; top: 0; left: 0; width: 100%; height: 100%;
        pointer-events: none; z-index: 0;
    }

    /* ── Section wrappers ── */
    .section {
        position: relative; z-index: 1;
        width: 100%; padding: 80px 5% 80px;
        box-sizing: border-box;
    }

    /* ── HERO ── */
    .hero {
        min-height: 100vh;
        background:
            radial-gradient(ellipse at 20% 60%, rgba(245,200,66,0.18) 0%, transparent 55%),
            radial-gradient(ellipse at 80% 30%, rgba(255,165,0,0.12) 0%, transparent 50%),
            linear-gradient(160deg, #0d0a00 0%, #1a1200 40%, #0f0c00 100%);
        display: flex; flex-direction: column;
        align-items: center; justify-content: center;
        text-align: center; overflow: hidden;
    }
    .hero-eyebrow {
        font-family: 'Dancing Script', cursive;
        font-size: clamp(1.2rem, 3vw, 1.8rem);
        color: #f5c842; letter-spacing: 2px;
        animation: fadeSlideDown 1s ease both;
    }
    .hero-title {
        font-family: 'Playfair Display', serif;
        font-size: clamp(3rem, 10vw, 7rem);
        font-weight: 700; line-height: 1.05;
        color: #fff8e1;
        text-shadow: 0 0 60px rgba(245,200,66,0.5), 0 0 120px rgba(245,200,66,0.2);
        animation: fadeSlideUp 1.1s ease both;
    }
    .hero-title span { color: #f5c842; }
    .hero-sub {
        font-family: 'Lato', sans-serif; font-weight: 300;
        font-size: clamp(1rem, 2.5vw, 1.4rem);
        color: #e8d48a; max-width: 600px;
        line-height: 1.8; margin-top: 1.2rem;
        animation: fadeSlideUp 1.3s ease both;
    }
    .hero-badge {
        margin-top: 2.5rem;
        display: inline-block; padding: 0.6rem 2rem;
        border: 1.5px solid rgba(245,200,66,0.5);
        border-radius: 50px; color: #f5c842;
        font-size: 1rem; letter-spacing: 1.5px;
        animation: pulse-border 3s ease-in-out infinite, fadeSlideUp 1.5s ease both;
    }

    /* ── BG PHOTO ── */
    .hero-bg-photo {
        position: absolute; bottom: 0; right: 3%;
        height: 90vh; opacity: 0.28;
        object-fit: cover; object-position: top;
        mask-image: linear-gradient(to top, transparent 0%, black 30%);
        -webkit-mask-image: linear-gradient(to top, transparent 0%, black 30%);
        animation: fadeIn 2s ease both;
        pointer-events: none;
    }

    /* ── COUNTDOWN ── */
    .countdown-section {
        background: linear-gradient(135deg, #1a1400 0%, #110e00 100%);
        border-top: 1px solid rgba(245,200,66,0.15);
        border-bottom: 1px solid rgba(245,200,66,0.15);
    }
    .countdown-grid {
        display: flex; justify-content: center; gap: 2rem; flex-wrap: wrap;
        margin-top: 2rem;
    }
    .countdown-box {
        background: rgba(245,200,66,0.07);
        border: 1px solid rgba(245,200,66,0.25);
        border-radius: 16px; padding: 1.5rem 2rem;
        text-align: center; min-width: 120px;
        backdrop-filter: blur(4px);
    }
    .countdown-num {
        font-family: 'Playfair Display', serif;
        font-size: 3.5rem; font-weight: 700;
        color: #f5c842; line-height: 1;
    }
    .countdown-label {
        font-size: 0.8rem; letter-spacing: 2px;
        color: #c9a84c; margin-top: 0.4rem;
    }

    /* ── SECTION HEADINGS ── */
    .sec-label {
        font-family: 'Dancing Script', cursive;
        font-size: 1.1rem; color: #f5c842;
        letter-spacing: 3px; margin-bottom: 0.4rem;
    }
    .sec-title {
        font-family: 'Playfair Display', serif;
        font-size: clamp(2rem, 5vw, 3.2rem);
        color: #fff8e1; line-height: 1.2;
        margin-bottom: 1.5rem;
    }
    .sec-divider {
        width: 60px; height: 3px;
        background: linear-gradient(90deg, #f5c842, transparent);
        margin-bottom: 2.5rem; border-radius: 2px;
    }

    /* ── MESSAGE SECTION ── */
    .message-section {
        background: linear-gradient(160deg, #0f0c00 0%, #1a1400 100%);
    }
    .message-card {
        max-width: 860px; margin: 0 auto;
        background: rgba(245,200,66,0.04);
        border: 1px solid rgba(245,200,66,0.2);
        border-radius: 24px; padding: 3rem 3.5rem;
        position: relative;
    }
    .message-card::before {
        content: '"';
        font-family: 'Playfair Display', serif;
        font-size: 8rem; color: rgba(245,200,66,0.12);
        position: absolute; top: -1rem; left: 1.5rem;
        line-height: 1;
    }
    .message-text {
        font-family: 'Lato', sans-serif; font-weight: 300;
        font-size: clamp(1rem, 1.8vw, 1.15rem);
        line-height: 2; color: #e8d48a;
    }
    .message-text p { margin-bottom: 1.4rem; }
    .message-sign {
        margin-top: 2rem; text-align: right;
        font-family: 'Dancing Script', cursive;
        font-size: 1.6rem; color: #f5c842;
    }

    /* ── GALLERY ── */
    .gallery-section {
        background: linear-gradient(180deg, #0a0800 0%, #100d00 100%);
    }
    .gallery-grid {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
        gap: 1.2rem; margin-top: 2rem;
    }
    .gallery-item {
        position: relative; overflow: hidden;
        border-radius: 16px; aspect-ratio: 3/4;
        cursor: pointer;
        border: 1px solid rgba(245,200,66,0.15);
        transition: transform 0.4s ease, box-shadow 0.4s ease;
    }
    .gallery-item:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow: 0 20px 60px rgba(245,200,66,0.25);
    }
    .gallery-item img {
        width: 100%; height: 100%;
        object-fit: cover; object-position: top;
        transition: transform 0.5s ease;
        display: block;
    }
    .gallery-item:hover img { transform: scale(1.08); }
    .gallery-item .gallery-overlay {
        position: absolute; inset: 0;
        background: linear-gradient(to top, rgba(13,10,0,0.8) 0%, transparent 50%);
        opacity: 0; transition: opacity 0.4s ease;
    }
    .gallery-item:hover .gallery-overlay { opacity: 1; }

    /* ── SLIDESHOW ── */
    .slideshow-section {
        background: #08060000;
        background: linear-gradient(160deg, #100d00 0%, #0a0800 100%);
    }
    .slideshow-container {
        position: relative; max-width: 600px; margin: 0 auto;
        border-radius: 24px; overflow: hidden;
        border: 2px solid rgba(245,200,66,0.3);
        box-shadow: 0 0 60px rgba(245,200,66,0.15);
    }
    .slideshow-img {
        width: 100%; display: block;
        transition: opacity 0.8s ease;
        max-height: 700px; object-fit: cover; object-position: top;
    }
    .slide-controls {
        display: flex; justify-content: center; gap: 1.5rem; margin-top: 1.5rem;
    }
    .slide-dot {
        width: 8px; height: 8px; border-radius: 50%;
        background: rgba(245,200,66,0.3); cursor: pointer;
        transition: all 0.3s ease; border: none;
    }
    .slide-dot.active { background: #f5c842; transform: scale(1.5); }

    /* ── SINGING SECTION ── */
    .singing-section {
        background: linear-gradient(135deg, #0d0a00 0%, #1a1000 100%);
    }
    .singing-inner {
        display: flex; align-items: center; gap: 4rem; flex-wrap: wrap;
    }
    .singing-text { flex: 1; min-width: 280px; }
    .singing-art {
        flex: 1; min-width: 260px;
        background: radial-gradient(ellipse at 50% 40%, rgba(245,200,66,0.12) 0%, transparent 70%),
                    rgba(245,200,66,0.05);
        border: 1px solid rgba(245,200,66,0.25);
        border-radius: 24px; padding: 3rem 2rem;
        text-align: center;
    }
    .music-note {
        font-size: 5rem; line-height: 1;
        animation: float 3s ease-in-out infinite;
    }
    .notes-row {
        display: flex; justify-content: center; gap: 1rem;
        margin-top: 1.5rem;
    }
    .note-badge {
        background: rgba(245,200,66,0.12);
        border: 1px solid rgba(245,200,66,0.3);
        border-radius: 30px; padding: 0.4rem 1rem;
        font-size: 0.85rem; color: #f5c842;
    }
    .singing-quote {
        font-family: 'Playfair Display', serif;
        font-style: italic; font-size: 1.3rem;
        color: #e8d48a; line-height: 1.7;
        border-left: 3px solid #f5c842;
        padding-left: 1.5rem; margin: 1.5rem 0;
    }

    /* ── RAMA SECTION ── */
    .rama-section {
        background: linear-gradient(160deg, #0a0800 0%, #150f00 100%);
    }
    .rama-inner {
        display: flex; align-items: center; gap: 4rem; flex-wrap: wrap;
    }
    .rama-image-wrap {
        flex: 0 0 auto; width: 300px;
        border-radius: 20px; overflow: hidden;
        border: 2px solid rgba(245,200,66,0.4);
        box-shadow: 0 0 40px rgba(245,200,66,0.2),
                    0 0 80px rgba(255,140,0,0.1);
    }
    .rama-image-wrap img { width: 100%; display: block; }
    .rama-text { flex: 1; min-width: 280px; }
    .rama-quote {
        font-family: 'Playfair Display', serif; font-style: italic;
        font-size: 1.4rem; color: #e8d48a; line-height: 1.7;
        background: rgba(245,200,66,0.05);
        border: 1px solid rgba(245,200,66,0.2);
        border-radius: 16px; padding: 2rem;
        margin-top: 1.5rem;
    }

    /* ── BTS SECTION ── */
    .bts-section {
        background: linear-gradient(135deg, #0a0600 0%, #120a00 100%);
    }
    .bts-inner {
        display: flex; align-items: center; gap: 4rem; flex-wrap: wrap;
    }
    .bts-image-wrap {
        flex: 1; min-width: 260px; max-width: 420px;
        border-radius: 20px; overflow: hidden;
        border: 2px solid rgba(186,85,211,0.35);
        box-shadow: 0 0 50px rgba(186,85,211,0.2);
    }
    .bts-image-wrap img { width: 100%; display: block; }
    .bts-text { flex: 1; min-width: 260px; }
    .bts-title {
        font-family: 'Playfair Display', serif;
        font-size: 2.5rem; color: #e8b4ff;
        margin-bottom: 1rem;
    }
    .bts-message {
        font-size: 1.1rem; line-height: 2; color: #d8c4f0;
    }
    .bts-badge {
        display: inline-block; margin-top: 1.5rem;
        padding: 0.6rem 2rem;
        background: linear-gradient(135deg, rgba(186,85,211,0.2), rgba(100,50,180,0.2));
        border: 1px solid rgba(186,85,211,0.4);
        border-radius: 30px; color: #e8b4ff;
        font-size: 1rem; letter-spacing: 1px;
    }

    /* ── ACHIEVEMENTS ── */
    .achieve-section {
        background: linear-gradient(160deg, #100d00 0%, #0a0800 100%);
    }
    .achieve-grid {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
        gap: 1.5rem; margin-top: 2.5rem;
    }
    .achieve-card {
        background: rgba(245,200,66,0.05);
        border: 1px solid rgba(245,200,66,0.2);
        border-radius: 20px; padding: 2.5rem 2rem;
        text-align: center;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        position: relative; overflow: hidden;
    }
    .achieve-card:hover {
        transform: translateY(-6px);
        box-shadow: 0 16px 48px rgba(245,200,66,0.2);
    }
    .achieve-card::after {
        content: '';
        position: absolute; bottom: 0; left: 0; right: 0;
        height: 3px;
        background: linear-gradient(90deg, transparent, #f5c842, transparent);
    }
    .achieve-icon { font-size: 3rem; margin-bottom: 1rem; }
    .achieve-title {
        font-family: 'Playfair Display', serif;
        font-size: 1.4rem; color: #fff8e1; margin-bottom: 0.5rem;
    }
    .achieve-desc { color: #c9a84c; font-size: 0.95rem; line-height: 1.6; }

    /* ── SURPRISE SECTION ── */
    .surprise-section {
        background: linear-gradient(135deg, #0a0800 0%, #180e00 100%);
        text-align: center;
    }
    .surprise-btn {
        display: inline-block; margin-top: 2rem;
        padding: 1.1rem 3rem;
        background: linear-gradient(135deg, #f5c842, #e6a800);
        color: #0d0a00; font-weight: 700;
        font-family: 'Lato', sans-serif; font-size: 1.1rem;
        border: none; border-radius: 50px; cursor: pointer;
        letter-spacing: 1px;
        box-shadow: 0 8px 32px rgba(245,200,66,0.4);
        transition: all 0.3s ease;
        animation: pulse-gold 2.5s ease-in-out infinite;
    }
    .surprise-btn:hover {
        transform: translateY(-3px) scale(1.04);
        box-shadow: 0 16px 48px rgba(245,200,66,0.6);
    }
    .surprise-reveal {
        margin-top: 3rem; max-width: 700px; margin-left: auto; margin-right: auto;
        background: rgba(245,200,66,0.06);
        border: 1px solid rgba(245,200,66,0.25);
        border-radius: 24px; padding: 3rem;
        animation: fadeSlideUp 0.8s ease both;
    }
    .surprise-emoji { font-size: 4rem; margin-bottom: 1rem; }
    .surprise-text {
        font-family: 'Playfair Display', serif; font-style: italic;
        font-size: 1.3rem; color: #e8d48a; line-height: 1.9;
    }

    /* ── FOOTER ── */
    .birthday-footer {
        background: #080600;
        border-top: 1px solid rgba(245,200,66,0.12);
        text-align: center; padding: 3rem 1rem;
        color: #8a6f20; font-size: 0.9rem;
    }
    .footer-hearts { font-size: 1.5rem; margin-bottom: 1rem; }

    /* ── ANIMATIONS ── */
    @keyframes fadeSlideDown {
        from { opacity: 0; transform: translateY(-20px); }
        to   { opacity: 1; transform: translateY(0); }
    }
    @keyframes fadeSlideUp {
        from { opacity: 0; transform: translateY(30px); }
        to   { opacity: 1; transform: translateY(0); }
    }
    @keyframes fadeIn {
        from { opacity: 0; } to { opacity: 0.28; }
    }
    @keyframes float {
        0%, 100% { transform: translateY(0); }
        50%       { transform: translateY(-14px); }
    }
    @keyframes pulse-border {
        0%, 100% { box-shadow: 0 0 0 0 rgba(245,200,66,0.3); }
        50%       { box-shadow: 0 0 0 10px rgba(245,200,66,0); }
    }
    @keyframes pulse-gold {
        0%, 100% { box-shadow: 0 8px 32px rgba(245,200,66,0.4); }
        50%       { box-shadow: 0 8px 48px rgba(245,200,66,0.7); }
    }
    @keyframes spin { to { transform: rotate(360deg); } }

    /* ── Streamlit button override ── */
    .stButton > button {
        background: linear-gradient(135deg, #f5c842, #e6a800) !important;
        color: #0d0a00 !important; border: none !important;
        border-radius: 50px !important; font-weight: 700 !important;
        font-size: 1.1rem !important; padding: 0.8rem 2.5rem !important;
        letter-spacing: 1px !important;
        box-shadow: 0 8px 32px rgba(245,200,66,0.4) !important;
        transition: all 0.3s ease !important;
        width: auto !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 14px 48px rgba(245,200,66,0.6) !important;
    }

    /* ── Responsive ── */
    @media (max-width: 700px) {
        .message-card { padding: 2rem 1.5rem; }
        .singing-inner, .rama-inner, .bts-inner { flex-direction: column; }
        .rama-image-wrap { width: 100%; }
    }
    </style>
    """, unsafe_allow_html=True)


# ── Particle / floating hearts JS ────────────────────────────────────────────
def inject_particles():
    st.markdown("""
    <canvas id="particles-canvas"></canvas>
    <script>
    (function(){
        const canvas = document.getElementById('particles-canvas');
        if(!canvas) return;
        const ctx = canvas.getContext('2d');
        let W, H, particles = [];

        function resize(){ W = canvas.width = window.innerWidth; H = canvas.height = window.innerHeight; }
        resize();
        window.addEventListener('resize', resize);

        const SYMBOLS = ['♥','✦','✧','⋆','˚','·','❋','✿'];
        const COLORS  = ['rgba(245,200,66,VAL)','rgba(255,165,0,VAL)','rgba(255,220,100,VAL)','rgba(255,240,180,VAL)'];

        function rand(a,b){ return Math.random()*(b-a)+a; }

        function Particle(){
            this.reset();
        }
        Particle.prototype.reset = function(){
            this.x = rand(0, W);
            this.y = rand(H, H*1.5);
            this.size = rand(8, 22);
            this.speed = rand(0.3, 1.1);
            this.opacity = rand(0.15, 0.6);
            this.symbol = SYMBOLS[Math.floor(rand(0, SYMBOLS.length))];
            this.color = COLORS[Math.floor(rand(0, COLORS.length))];
            this.drift = rand(-0.4, 0.4);
            this.wobble = rand(0, Math.PI*2);
            this.wobbleSpeed = rand(0.01, 0.03);
        };

        for(let i=0;i<55;i++){
            const p = new Particle();
            p.y = rand(0, H);
            particles.push(p);
        }

        function draw(){
            ctx.clearRect(0,0,W,H);
            particles.forEach(p => {
                p.wobble += p.wobbleSpeed;
                p.x += p.drift + Math.sin(p.wobble)*0.4;
                p.y -= p.speed;
                p.opacity -= 0.0008;
                if(p.y < -50 || p.opacity <= 0) p.reset();
                ctx.save();
                ctx.globalAlpha = Math.max(0, p.opacity);
                ctx.font = p.size+'px serif';
                ctx.fillStyle = p.color.replace('VAL', p.opacity.toFixed(2));
                ctx.fillText(p.symbol, p.x, p.y);
                ctx.restore();
            });
            requestAnimationFrame(draw);
        }
        draw();
    })();
    </script>
    """, unsafe_allow_html=True)


# ── Slideshow JS ──────────────────────────────────────────────────────────────
def inject_slideshow_js(images_b64: list):
    imgs_js = ",".join([f'"{b}"' for b in images_b64])
    st.markdown(f"""
    <script>
    (function(){{
        const imgs = [{imgs_js}];
        let current = 0;
        const imgEl = document.getElementById('slide-img');
        const dots   = document.querySelectorAll('.slide-dot');

        function goTo(n){{
            current = (n + imgs.length) % imgs.length;
            if(imgEl) imgEl.src = 'data:image/jpeg;base64,' + imgs[current];
            dots.forEach((d,i) => d.classList.toggle('active', i===current));
        }}
        goTo(0);
        setInterval(()=> goTo(current+1), 3500);
        dots.forEach((d,i)=> d.addEventListener('click', ()=> goTo(i)));
    }})();
    </script>
    """, unsafe_allow_html=True)


# ── Countdown JS ──────────────────────────────────────────────────────────────
def inject_countdown_js():
    st.markdown("""
    <script>
    (function(){
        function update(){
            const now   = new Date();
            const bday  = new Date(now.getFullYear(), 3, 11); // April 11 (month 0-indexed)
            if(now > bday) bday.setFullYear(bday.getFullYear()+1);
            const diff  = bday - now;
            if(diff <= 0){
                document.getElementById('cd-days').textContent  = '0';
                document.getElementById('cd-hours').textContent = '0';
                document.getElementById('cd-mins').textContent  = '0';
                document.getElementById('cd-secs').textContent  = '0';
                document.getElementById('cd-msg').textContent   = '🎉 Today is the Day! Happy Birthday Likhita! 🎂';
                return;
            }
            const days  = Math.floor(diff / 86400000);
            const hours = Math.floor((diff % 86400000) / 3600000);
            const mins  = Math.floor((diff % 3600000)  / 60000);
            const secs  = Math.floor((diff % 60000)    / 1000);
            document.getElementById('cd-days').textContent  = String(days).padStart(2,'0');
            document.getElementById('cd-hours').textContent = String(hours).padStart(2,'0');
            document.getElementById('cd-mins').textContent  = String(mins).padStart(2,'0');
            document.getElementById('cd-secs').textContent  = String(secs).padStart(2,'0');
        }
        update();
        setInterval(update, 1000);
    })();
    </script>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# SECTION RENDERERS
# ══════════════════════════════════════════════════════════════════════════════

def render_hero():
    """Landing hero with animated title and transparent bg photo."""
    bg_photo = f'<img src="data:image/jpeg;base64,{likhita3}" class="hero-bg-photo" alt="" />' if IMAGES_LOADED else ''
    st.markdown(f"""
    <div class="section hero">
        {bg_photo}
        <div class="hero-eyebrow">✦ A Special Surprise For ✦</div>
        <div class="hero-title">Happy Birthday<br><span>Likhita</span> 💛</div>
        <div class="hero-sub">
            "She sings like the soul of classical music found a home,
            codes like the future bends to her fingertips,
            and loves like sunshine — warm, endless, golden."
        </div>
        <div class="hero-badge">✦ April 11 · A Day As Radiant As She Is ✦</div>
    </div>
    """, unsafe_allow_html=True)


def render_countdown():
    """Live countdown to April 11 2026 12:00 AM — uses components.html so JS actually runs."""
    import streamlit.components.v1 as components
    components.html("""
    <!DOCTYPE html>
    <html>
    <head>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Dancing+Script:wght@600&display=swap" rel="stylesheet">
    <style>
      * { margin:0; padding:0; box-sizing:border-box; }
      body {
        background: linear-gradient(135deg, #1a1400 0%, #110e00 100%);
        border-top: 1px solid rgba(245,200,66,0.15);
        border-bottom: 1px solid rgba(245,200,66,0.15);
        font-family: 'Lato', sans-serif;
        padding: 60px 5%;
        text-align: center;
      }
      .sec-label {
        font-family: 'Dancing Script', cursive;
        font-size: 1.1rem; color: #f5c842;
        letter-spacing: 3px; margin-bottom: 0.4rem;
      }
      .sec-title {
        font-family: 'Playfair Display', serif;
        font-size: clamp(1.8rem, 5vw, 3rem);
        color: #fff8e1; margin-bottom: 1rem;
      }
      #cd-msg {
        color: #f5c842; font-size: 1.1rem;
        min-height: 1.6rem; margin-bottom: 1rem;
      }
      .countdown-grid {
        display: flex; justify-content: center;
        gap: 1.5rem; flex-wrap: wrap; margin-top: 1.5rem;
      }
      .countdown-box {
        background: rgba(245,200,66,0.07);
        border: 1px solid rgba(245,200,66,0.25);
        border-radius: 16px; padding: 1.5rem 2rem;
        text-align: center; min-width: 110px;
      }
      .countdown-num {
        font-family: 'Playfair Display', serif;
        font-size: 3.2rem; font-weight: 700;
        color: #f5c842; line-height: 1;
      }
      .countdown-label {
        font-size: 0.75rem; letter-spacing: 2px;
        color: #c9a84c; margin-top: 0.4rem;
        font-family: sans-serif;
      }
    </style>
    </head>
    <body>
      <div class="sec-label">⏳ Counting Down To</div>
      <div class="sec-title">The Birthday Magic</div>
      <div id="cd-msg"></div>
      <div class="countdown-grid">
        <div class="countdown-box">
          <div class="countdown-num" id="cd-days">--</div>
          <div class="countdown-label">DAYS</div>
        </div>
        <div class="countdown-box">
          <div class="countdown-num" id="cd-hours">--</div>
          <div class="countdown-label">HOURS</div>
        </div>
        <div class="countdown-box">
          <div class="countdown-num" id="cd-mins">--</div>
          <div class="countdown-label">MINUTES</div>
        </div>
        <div class="countdown-box">
          <div class="countdown-num" id="cd-secs">--</div>
          <div class="countdown-label">SECONDS</div>
        </div>
      </div>
      <script>
        function update() {
          var now  = new Date();
          var bday = new Date(2026, 3, 11, 0, 0, 0);
          var diff = bday - now;
          if (diff <= 0) {
            document.getElementById('cd-days').textContent  = '00';
            document.getElementById('cd-hours').textContent = '00';
            document.getElementById('cd-mins').textContent  = '00';
            document.getElementById('cd-secs').textContent  = '00';
            document.getElementById('cd-msg').textContent   = '🎉 Today is the Day! Happy Birthday Likhita! 🎂';
            return;
          }
          var days  = Math.floor(diff / 86400000);
          var hours = Math.floor((diff % 86400000) / 3600000);
          var mins  = Math.floor((diff % 3600000)  / 60000);
          var secs  = Math.floor((diff % 60000)    / 1000);
          document.getElementById('cd-days').textContent  = String(days).padStart(2,'0');
          document.getElementById('cd-hours').textContent = String(hours).padStart(2,'0');
          document.getElementById('cd-mins').textContent  = String(mins).padStart(2,'0');
          document.getElementById('cd-secs').textContent  = String(secs).padStart(2,'0');
        }
        update();
        setInterval(update, 1000);
      </script>
    </body>
    </html>
    """, height=340, scrolling=False)


def render_message():
    """Heartfelt birthday message."""
    st.markdown("""
    <div class="section message-section">
        <div class="sec-label">💌 From the Heart</div>
        <div class="sec-title">A Letter Just For You</div>
        <div class="sec-divider"></div>
        <div class="message-card">
            <div class="message-text">
                <p>Dear Likhita,</p>
                <p>
                    On this beautiful day that the universe chose to gift us you,
                    I wanted you to know — you are nothing short of extraordinary.
                    Not because of any single thing you do, but because of the breathtaking
                    entirety of who you are.
                </p>
                <p>
                    🎵 <strong style="color:#f5c842;">Your voice</strong> — that sacred instrument 
                    you've nurtured through years of classical music — carries something rare.
                    When you sing, it doesn't just fill the room; it touches something deep inside
                    that no words could ever reach. The ragas you've mastered hold centuries of
                    devotion, and somehow you make them feel alive and personal every single time.
                </p>
                <p>
                    💻 <strong style="color:#f5c842;">Your mind</strong> is equally stunning.
                    You moved from raga to runtime, from thalas to algorithms — and you made it
                    look graceful. Becoming a software engineer is no small feat, and the fact that
                    <strong style="color:#f5c842;">Infosys recognised your brilliance</strong>
                    and gave you that internship placement? That's the world bowing to your dedication.
                    You earned every bit of it.
                </p>
                <p>
                    🙏 And through it all, you've kept your heart tethered to what matters —
                    your devotion to <strong style="color:#f5c842;">Lord Rama</strong>, your love
                    for music, your warmth with the people around you. You are both ancient and modern,
                    spiritual and technical, soft and unstoppable.
                </p>
                <p>
                    💜 Even your taste in music beyond the classical — your love for
                    <strong style="color:#e8b4ff;">BTS</strong> — shows the beautiful range of
                    your heart. You find joy everywhere. You deserve joy everywhere.
                </p>
                <p>
                    May this birthday mark the beginning of your most golden chapter yet.
                    May every dream you've whispered quietly to yourself come running toward you,
                    arms wide open. May life give you the same warmth you so freely give to others.
                </p>
                <p>
                    You are loved more than you know, admired more than you see,
                    and more special than any birthday message could ever fully say. 💛
                </p>
            </div>
            <div class="message-sign">— With all the love in the universe 🌸</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_gallery():
    """Gallery section removed — photos are shown in the slideshow below."""
    pass


def render_slideshow():
    """Full slideshow with all 5 photos — uses components.html so JS actually runs."""
    if not IMAGES_LOADED:
        return

    import streamlit.components.v1 as components

    # All 5 likhita images
    gallery_images = [likhita1, likhita2, likhita3, likhita4, likhita5]
    captions = [
        "Sunshine in white 🌸",
        "Looking up, always reaching higher ✨",
        "The golden girl 🌼",
        "Elegance in every thread 💛",
        "That smile says it all 😊",
    ]

    # Build JS array safely — each b64 string on its own line
    imgs_js_lines = ['[']
    for i, b in enumerate(gallery_images):
        comma = ',' if i < len(gallery_images) - 1 else ''
        imgs_js_lines.append(f'  "{b}"{comma}')
    imgs_js_lines.append(']')
    imgs_js = '\n'.join(imgs_js_lines)

    caps_js = '[' + ','.join([f'"{c}"' for c in captions]) + ']'

    dots_html = ''.join([
        f'<div class="dot {"active" if i==0 else ""}" onclick="goTo({i})"></div>'
        for i in range(len(gallery_images))
    ])

    components.html(f"""
    <!DOCTYPE html>
    <html>
    <head>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Dancing+Script:wght@600&display=swap" rel="stylesheet">
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      body {{
        background: linear-gradient(160deg, #100d00 0%, #0a0800 100%);
        font-family: sans-serif;
        padding: 60px 5%;
        color: #fff8e1;
        text-align: center;
      }}
      .sec-label {{
        font-family: 'Dancing Script', cursive;
        font-size: 1.1rem; color: #f5c842;
        letter-spacing: 3px; margin-bottom: 0.4rem;
      }}
      .sec-title {{
        font-family: 'Playfair Display', serif;
        font-size: clamp(1.6rem, 4vw, 2.8rem);
        color: #fff8e1; margin-bottom: 0.5rem;
      }}
      .divider {{
        width: 60px; height: 3px;
        background: linear-gradient(90deg, #f5c842, transparent);
        margin: 0.8rem auto 2rem;
        border-radius: 2px;
      }}
      .slideshow-wrap {{
        position: relative;
        max-width: 520px;
        margin: 0 auto;
        border-radius: 24px;
        overflow: hidden;
        border: 2px solid rgba(245,200,66,0.35);
        box-shadow: 0 0 60px rgba(245,200,66,0.18);
        background: #0d0a00;
      }}
      #slide-img {{
        width: 100%;
        display: block;
        height: 480px;
        object-fit: cover;
        object-position: top;
        transition: opacity 0.5s ease;
      }}
      .caption {{
        position: absolute;
        bottom: 0; left: 0; right: 0;
        background: linear-gradient(to top, rgba(13,10,0,0.85) 0%, transparent 100%);
        padding: 2rem 1.5rem 1.2rem;
        font-size: 1rem;
        color: #f5c842;
        letter-spacing: 0.5px;
        font-family: 'Dancing Script', cursive;
        font-size: 1.2rem;
      }}
      .prev-btn, .next-btn {{
        position: absolute;
        top: 50%; transform: translateY(-50%);
        background: rgba(245,200,66,0.15);
        border: 1px solid rgba(245,200,66,0.4);
        color: #f5c842;
        font-size: 1.4rem;
        width: 44px; height: 44px;
        border-radius: 50%;
        cursor: pointer;
        display: flex; align-items: center; justify-content: center;
        transition: background 0.2s;
        z-index: 2;
      }}
      .prev-btn {{ left: 12px; }}
      .next-btn {{ right: 12px; }}
      .prev-btn:hover, .next-btn:hover {{
        background: rgba(245,200,66,0.35);
      }}
      .dots {{
        display: flex; justify-content: center;
        gap: 10px; margin-top: 1.4rem;
      }}
      .dot {{
        width: 9px; height: 9px;
        border-radius: 50%;
        background: rgba(245,200,66,0.3);
        cursor: pointer;
        transition: all 0.3s;
      }}
      .dot.active {{
        background: #f5c842;
        transform: scale(1.5);
      }}
      .counter {{
        margin-top: 0.8rem;
        color: #c9a84c;
        font-size: 0.85rem;
        letter-spacing: 1px;
      }}
    </style>
    </head>
    <body>
      <div class="sec-label">📸 Memories &amp; 🎬 Slideshow</div>
      <div class="sec-title">Through the Years, Through the Smiles</div>
      <div class="divider"></div>

      <div class="slideshow-wrap">
        <img id="slide-img" src="" alt="Likhita" />
        <div class="caption" id="slide-cap"></div>
        <button class="prev-btn" onclick="goTo(cur-1)">&#8249;</button>
        <button class="next-btn" onclick="goTo(cur+1)">&#8250;</button>
      </div>

      <div class="dots">{dots_html}</div>
      <div class="counter" id="slide-counter">1 / {len(gallery_images)}</div>

      <script>
        var imgs = {imgs_js};
        var caps = {caps_js};
        var cur = 0;
        var timer = null;

        function goTo(n) {{
          cur = (n + imgs.length) % imgs.length;
          var imgEl = document.getElementById('slide-img');
          var capEl = document.getElementById('slide-cap');
          var ctrEl = document.getElementById('slide-counter');
          imgEl.style.opacity = '0';
          setTimeout(function() {{
            imgEl.src = 'data:image/jpeg;base64,' + imgs[cur];
            capEl.textContent = caps[cur];
            ctrEl.textContent = (cur+1) + ' / ' + imgs.length;
            imgEl.style.opacity = '1';
          }}, 250);
          document.querySelectorAll('.dot').forEach(function(d,i) {{
            d.classList.toggle('active', i === cur);
          }});
          // reset timer
          clearInterval(timer);
          timer = setInterval(function() {{ goTo(cur+1); }}, 4000);
        }}

        // Init
        goTo(0);
      </script>
    </body>
    </html>
    """, height=700, scrolling=False)


def render_singing():
    """Section celebrating her classical singing talent."""
    st.markdown("""
    <div class="section singing-section">
        <div class="singing-inner">
            <div class="singing-text">
                <div class="sec-label">🎵 Her Gift to the World</div>
                <div class="sec-title">The Classical Singer</div>
                <div class="sec-divider"></div>
                <div class="singing-quote">
                    "Music is the language of the spirit. It opens the secret of life,
                    bringing peace, abolishing strife." — Khalil Gibran
                </div>
                <p style="color:#c9a84c; line-height:1.9; font-size:1.05rem;">
                    Likhita carries within her a voice that has been shaped by years of discipline,
                    devotion, and deep love for classical music. The ancient ragas she weaves are not
                    just melodies — they are prayers, stories, and emotions that transcend time.
                </p>
                <p style="color:#c9a84c; line-height:1.9; font-size:1.05rem; margin-top:1rem;">
                    Every note she sings is a testament to her patience, her practice, and her
                    pure love for this art form. In a world of noise, she offers music that heals.
                </p>
                <div class="notes-row" style="margin-top:2rem;">
                    <span class="note-badge">🎼 Carnatic Classical</span>
                    <span class="note-badge">🎵 Devotional</span>
                    <span class="note-badge">🌟 Performer</span>
                </div>
            </div>
            <div class="singing-art">
                <div class="music-note">🎤</div>
                <div style="font-family:'Playfair Display',serif; font-size:1.6rem; color:#fff8e1; margin-top:1rem;">
                    The Stage Is<br>Always Yours
                </div>
                <div style="color:#c9a84c; margin-top:1rem; font-size:0.95rem; line-height:1.8;">
                    Classical music is not just a skill — it is a <em>calling</em>.
                    And you answered it beautifully.
                </div>
                <div style="margin-top:2rem; font-size:3rem; letter-spacing:0.5rem; opacity:0.7;">
                    ♩ ♪ ♫ ♬
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_rama():
    """Devotional section for Lord Rama."""
    rama_img = img_tag(rama, style="width:100%; display:block;") if IMAGES_LOADED else ""
    st.markdown(f"""
    <div class="section rama-section">
        <div class="rama-inner">
            <div class="rama-image-wrap">
                {rama_img}
            </div>
            <div class="rama-text">
                <div class="sec-label">🙏 Her Devotion</div>
                <div class="sec-title">Jai Shri Ram 🪔</div>
                <div class="sec-divider"></div>
                <p style="color:#c9a84c; line-height:2; font-size:1.05rem;">
                    In Likhita's heart lives a deep, unwavering devotion to Lord Rama —
                    the embodiment of dharma, love, and righteousness. She finds strength
                    in that faith, and it reflects in the purity of her character and the
                    grace with which she walks through life.
                </p>
                <div class="rama-quote">
                    "रामो विग्रहवान् धर्मः" —<br>
                    <em>Rama is Dharma personified.</em><br><br>
                    May His blessings always light your path, Likhita.
                    May Shri Ram's grace be your strength in every step,
                    every song, and every line of code you write. 🪷
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_bts():
    """BTS fan section."""
    bts_img = img_tag(bts, style="width:100%; display:block;") if IMAGES_LOADED else ""
    st.markdown(f"""
    <div class="section bts-section">
        <div class="bts-inner">
            <div class="bts-text">
                <div class="sec-label">💜 For the ARMY</div>
                <div class="bts-title">BTS Forever 💜</div>
                <div class="sec-divider" style="background:linear-gradient(90deg,#ba55d3,transparent);"></div>
                <div class="bts-message">
                    <p>To the girl who has BTS playing in her heart alongside classical ragas —
                    your taste in music is as beautifully wide as your soul. 💜</p>
                    <p>Whether it's the deep philosophy of RM, the angelic voice of Jin,
                    the smooth moves of J-Hope, or the golden vocals of Jungkook —
                    BTS taught you that music has no boundaries, and neither do you.</p>
                    <p>On your special day, I hope you feel as celebrated as BTS makes
                    their ARMYs feel: <em>seen, loved, and utterly adored.</em></p>
                </div>
                <div class="bts-badge">💜 "I Purple You" — Forever ARMY 💜</div>
            </div>
            <div class="bts-image-wrap">
                {bts_img}
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_achievements():
    """Achievement cards section."""
    achievements = [
        ("🎓", "Software Engineer", "Turning logic into solutions and dreams into reality through code — one elegant function at a time."),
        ("🏢", "Infosys Intern", "Selected among thousands. Infosys recognised a brilliant mind and the world is about to see so much more."),
        ("🎵", "Classical Artist", "A trained classical singer whose voice carries the soul of ancient music into the modern world."),
        ("💛", "Golden Soul", "Warm, kind, devoted, and endlessly talented — the kind of person who makes the world better simply by existing."),
    ]
    cards_html = "".join([f"""
    <div class="achieve-card">
        <div class="achieve-icon">{icon}</div>
        <div class="achieve-title">{title}</div>
        <div class="achieve-desc">{desc}</div>
    </div>
    """ for icon, title, desc in achievements])

    st.markdown(f"""
    <div class="section achieve-section">
        <div class="sec-label">⭐ She Is</div>
        <div class="sec-title">All That She's Become</div>
        <div class="sec-divider"></div>
        <div class="achieve-grid">{cards_html}</div>
    </div>
    """, unsafe_allow_html=True)


def render_surprise():
    """Interactive surprise section with Streamlit button."""
    st.markdown("""
    <div class="section surprise-section">
        <div class="sec-label">🎁 Psst…</div>
        <div class="sec-title">There's a Secret Surprise</div>
        <div class="sec-divider" style="margin:0 auto 2rem;"></div>
        <p style="color:#c9a84c; font-size:1.1rem;">Click the button below when you're ready 👇</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        clicked = st.button("✨ Click for Your Surprise 🎁")

    if clicked or st.session_state.get("surprise_revealed"):
        st.session_state["surprise_revealed"] = True
        st.balloons()
        st.markdown("""
        <div style="max-width:780px; margin: 0 auto; padding: 0 5% 4rem;">
            <div class="surprise-reveal">
                <div class="surprise-emoji">🌟💛🌸</div>
                <div class="surprise-text">
                    "Here is the secret they don't tell you about people like Likhita:
                    <br><br>
                    The universe made very few people with a voice that can sing sacred ragas 
                    AND a mind that can architect software systems AND a heart that holds 
                    unwavering faith AND a personality that makes everyone around her feel at home.
                    <br><br>
                    You are that rare kind of magic.
                    <br><br>
                    So on this birthday, let the stars align for you. Let every dream 
                    you've been too humble to speak aloud come true. Let your classical 
                    music fill bigger stages, your code run on bigger systems, and your 
                    smile light up even more faces.
                    <br><br>
                    You are seen. You are celebrated. You are deeply, completely loved. 💛
                    <br><br>
                    Happy Birthday, Likhita. 🎂✨"
                </div>
                <div style="margin-top:2.5rem; font-size:2.5rem; letter-spacing:0.5rem; animation: float 2s ease-in-out infinite;">
                    🎉 🎂 💛 🌸 ✨ 🎊
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)


def render_footer():
    st.markdown("""
    <div class="birthday-footer">
        <div class="footer-hearts">💛 💛 💛</div>
        <div style="font-family:'Dancing Script',cursive; font-size:1.8rem; color:#c9a84c; margin-bottom:0.5rem;">
            Happy Birthday, Likhita ✨
        </div>
        <div>Made with all the love in the world · April 11 · 🎂</div>
        <div style="margin-top:0.5rem; font-size:0.8rem; opacity:0.5;">♥ ♫ ♥ ♫ ♥</div>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════════

def main():
    inject_css()
    inject_particles()

    render_hero()
    render_countdown()
    render_message()
    render_gallery()
    render_slideshow()
    render_singing()
    render_rama()
    render_bts()
    render_achievements()
    render_surprise()
    render_footer()


if __name__ == "__main__":
    main()