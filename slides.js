const slides = Array.from(document.querySelectorAll('.slide'));
const deck = document.getElementById('deck');
const counter = document.getElementById('counter');
const prev = document.getElementById('prev');
const next = document.getElementById('next');
const progressBar = document.getElementById('progress-bar');
const dotsContainer = document.getElementById('dots');
const autoButton = document.getElementById('auto');

let index = 0;
let isAnimating = false;
let autoplayId = null;

const setBackground = (slide) => {
    const color = slide.dataset.bg || '#0b1220';
    deck.style.background = color;
    const accent = slide.dataset.accent || '#4cc9f0';
    document.documentElement.style.setProperty('--accent', accent);
    const image = slide.dataset.bgImg;
    if (image) {
        slide.style.setProperty('--bg-image', `url("${image}")`);
    }
};

const updateCounter = () => {
    counter.textContent = `${index + 1} / ${slides.length}`;
};

const updateProgress = () => {
    const percent = ((index + 1) / slides.length) * 100;
    progressBar.style.width = `${percent}%`;
};

const updateDots = () => {
    const dots = dotsContainer.querySelectorAll('.dot-btn');
    dots.forEach((dot, dotIndex) => {
        dot.classList.toggle('active', dotIndex === index);
    });
};

const goTo = (target) => {
    if (isAnimating || target === index || target < 0 || target >= slides.length) return;

    const current = slides[index];
    const nextSlide = slides[target];
    const direction = target > index ? 'right' : 'left';

    isAnimating = true;
    current.classList.remove('active');
    current.classList.add(direction === 'right' ? 'exit-left' : 'exit-right');

    nextSlide.classList.add('active');
    nextSlide.classList.remove('exit-left', 'exit-right');

    setBackground(nextSlide);
    index = target;
    updateCounter();
    updateProgress();
    updateDots();

    setTimeout(() => {
        current.classList.remove('exit-left', 'exit-right');
        isAnimating = false;
    }, 850);
};

const nextSlide = () => goTo(index + 1);
const prevSlide = () => goTo(index - 1);

next.addEventListener('click', nextSlide);
prev.addEventListener('click', prevSlide);

const buildDots = () => {
    dotsContainer.innerHTML = '';
    slides.forEach((_, dotIndex) => {
        const dot = document.createElement('button');
        dot.className = 'dot-btn';
        dot.setAttribute('aria-label', `Go to slide ${dotIndex + 1}`);
        dot.addEventListener('click', () => goTo(dotIndex));
        dotsContainer.appendChild(dot);
    });
};

const toggleAutoplay = () => {
    if (autoplayId) {
        clearInterval(autoplayId);
        autoplayId = null;
        autoButton.textContent = 'Auto';
        return;
    }
    autoplayId = setInterval(() => {
        if (index === slides.length - 1) {
            goTo(0);
            return;
        }
        nextSlide();
    }, 6000);
    autoButton.textContent = 'Pause';
};

autoButton.addEventListener('click', toggleAutoplay);

window.addEventListener('keydown', (event) => {
    if (event.key === 'ArrowRight') nextSlide();
    if (event.key === 'ArrowLeft') prevSlide();
});

let wheelTimeout;
window.addEventListener('wheel', (event) => {
    if (wheelTimeout) return;
    if (event.deltaY > 0) nextSlide();
    if (event.deltaY < 0) prevSlide();
    wheelTimeout = setTimeout(() => (wheelTimeout = null), 600);
});

let touchStartX = 0;
let touchStartY = 0;

window.addEventListener('touchstart', (event) => {
    const touch = event.touches[0];
    touchStartX = touch.clientX;
    touchStartY = touch.clientY;
});

window.addEventListener('touchend', (event) => {
    const touch = event.changedTouches[0];
    const deltaX = touch.clientX - touchStartX;
    const deltaY = touch.clientY - touchStartY;
    if (Math.abs(deltaX) > Math.abs(deltaY) && Math.abs(deltaX) > 40) {
        if (deltaX < 0) nextSlide();
        if (deltaX > 0) prevSlide();
    }
});

setBackground(slides[0]);
updateCounter();
updateProgress();
buildDots();
updateDots();
