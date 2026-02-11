/* ================================
   TradeView Pro - Home Page JS
   ================================ */

document.addEventListener('DOMContentLoaded', function () {
    initHeroChart();
    initMarketToggle();
    initCounterAnimation();
    initTickerTape();
});

// === Hero Chart Animation ===
function initHeroChart() {
    const chartLine = document.querySelector('.chart-line');
    const chartArea = document.querySelector('.chart-area');

    if (chartLine) {
        // Animate the chart line drawing
        const length = chartLine.getTotalLength ? chartLine.getTotalLength() : 1000;
        chartLine.style.strokeDasharray = length;
        chartLine.style.strokeDashoffset = length;

        setTimeout(() => {
            chartLine.style.transition = 'stroke-dashoffset 2s ease-out';
            chartLine.style.strokeDashoffset = '0';
        }, 500);
    }

    // Toolbar buttons
    document.querySelectorAll('.toolbar-btn').forEach(btn => {
        btn.addEventListener('click', function () {
            document.querySelector('.toolbar-btn.active')?.classList.remove('active');
            this.classList.add('active');
        });
    });
}

// === Market Toggle ===
function initMarketToggle() {
    const pillOptions = document.querySelectorAll('.pill-toggle .pill-option');

    pillOptions.forEach(option => {
        option.addEventListener('click', function () {
            const toggle = this.closest('.pill-toggle');
            toggle.querySelector('.pill-option.active')?.classList.remove('active');
            this.classList.add('active');

            const market = this.dataset.market;
            if (market) {
                filterMarkets(market);
            }
        });
    });
}

function filterMarkets(market) {
    const marketCards = document.querySelectorAll('.market-card');

    marketCards.forEach(card => {
        if (market === 'all') {
            card.style.display = '';
            card.classList.add('animate-fade-in');
        } else {
            const cardMarket = card.dataset.market;
            if (cardMarket === market) {
                card.style.display = '';
                card.classList.add('animate-fade-in');
            } else {
                card.style.display = 'none';
            }
        }
    });
}

// === Counter Animation ===
function initCounterAnimation() {
    const counters = document.querySelectorAll('.stat-number');

    const observerOptions = {
        threshold: 0.5
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                animateCounter(entry.target);
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    counters.forEach(counter => observer.observe(counter));
}

function animateCounter(element) {
    const text = element.textContent;
    const match = text.match(/^([\d.]+)([A-Z+]*)/);

    if (!match) return;

    const target = parseFloat(match[1]);
    const suffix = match[2] || '';
    const duration = 2000;
    const startTime = performance.now();

    function updateCounter(currentTime) {
        const elapsed = currentTime - startTime;
        const progress = Math.min(elapsed / duration, 1);

        // Ease out cubic
        const easeProgress = 1 - Math.pow(1 - progress, 3);
        const current = target * easeProgress;

        element.textContent = current.toFixed(target % 1 === 0 ? 0 : 1) + suffix;

        if (progress < 1) {
            requestAnimationFrame(updateCounter);
        }
    }

    requestAnimationFrame(updateCounter);
}

// === Ticker Tape ===
function initTickerTape() {
    const tickerWrapper = document.querySelector('.ticker-wrapper');

    if (tickerWrapper) {
        // Clone ticker items for seamless loop
        const items = tickerWrapper.innerHTML;
        tickerWrapper.innerHTML = items + items;

        // Pause on hover
        tickerWrapper.parentElement.addEventListener('mouseenter', () => {
            tickerWrapper.style.animationPlayState = 'paused';
        });

        tickerWrapper.parentElement.addEventListener('mouseleave', () => {
            tickerWrapper.style.animationPlayState = 'running';
        });
    }
}

// === Live Price Updates ===
function updatePrices() {
    document.querySelectorAll('.market-price, .ticker-price').forEach(el => {
        const currentPrice = parseFloat(el.textContent.replace(/[$,]/g, ''));
        if (isNaN(currentPrice)) return;

        const change = (Math.random() - 0.5) * 0.002 * currentPrice;
        const newPrice = currentPrice + change;

        // Format based on price
        if (newPrice > 1000) {
            el.textContent = '$' + newPrice.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
        } else if (newPrice > 1) {
            el.textContent = '$' + newPrice.toFixed(2);
        } else {
            el.textContent = '$' + newPrice.toFixed(4);
        }

        // Flash animation
        el.classList.add(change > 0 ? 'price-flash-up' : 'price-flash-down');
        setTimeout(() => {
            el.classList.remove('price-flash-up', 'price-flash-down');
        }, 500);
    });
}

// Update prices every 3 seconds (disabled by default)
// setInterval(updatePrices, 3000);

// === Smooth Scroll for CTA ===
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});
