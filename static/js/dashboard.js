/* ================================
   TradeView Pro - Dashboard JavaScript
   ================================ */

document.addEventListener('DOMContentLoaded', function () {
    initSidebarNav();
    initDateRange();
    initAnimations();
});

// === Sidebar Navigation ===
function initSidebarNav() {
    const navItems = document.querySelectorAll('.sidebar-nav .nav-item');

    navItems.forEach(item => {
        item.addEventListener('click', function (e) {
            // Don't prevent if it has an actual href
            if (this.getAttribute('href') === '#') {
                e.preventDefault();
            }

            navItems.forEach(i => i.classList.remove('active'));
            this.classList.add('active');
        });
    });
}

// === Date Range Selector ===
function initDateRange() {
    const rangeButtons = document.querySelectorAll('.range-btn');

    rangeButtons.forEach(btn => {
        btn.addEventListener('click', function () {
            rangeButtons.forEach(b => b.classList.remove('active'));
            this.classList.add('active');

            const range = this.textContent.trim();
            updatePortfolioData(range);
        });
    });
}

function updatePortfolioData(range) {
    console.log('Updating portfolio data for range:', range);
    // Fetch and update data based on selected range
}

// === Animations ===
function initAnimations() {
    // Animate value counter on load
    const valueAmount = document.querySelector('.value-amount');
    if (valueAmount) {
        animateValue(valueAmount, 0, 127458.32, 2000);
    }

    // Animate stat cards on scroll
    const statCards = document.querySelectorAll('.stat-card');
    const observer = new IntersectionObserver((entries) => {
        entries.forEach((entry, index) => {
            if (entry.isIntersecting) {
                setTimeout(() => {
                    entry.target.style.opacity = '1';
                    entry.target.style.transform = 'translateY(0)';
                }, index * 100);
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.2 });

    statCards.forEach(card => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        card.style.transition = 'all 0.5s ease';
        observer.observe(card);
    });
}

function animateValue(element, start, end, duration) {
    const startTime = performance.now();

    function update(currentTime) {
        const elapsed = currentTime - startTime;
        const progress = Math.min(elapsed / duration, 1);

        // Ease out cubic
        const easeProgress = 1 - Math.pow(1 - progress, 3);
        const current = start + (end - start) * easeProgress;

        element.textContent = '$' + current.toLocaleString('en-US', {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2
        });

        if (progress < 1) {
            requestAnimationFrame(update);
        }
    }

    requestAnimationFrame(update);
}

// === Live Updates ===
function simulateLiveData() {
    // Simulate portfolio value changes
    const valueElement = document.querySelector('.value-amount');
    if (valueElement) {
        const currentValue = parseFloat(valueElement.textContent.replace(/[$,]/g, ''));
        const change = (Math.random() - 0.5) * 100;
        const newValue = currentValue + change;

        valueElement.textContent = '$' + newValue.toLocaleString('en-US', {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2
        });

        // Update change indicator
        const changeElement = document.querySelector('.value-change');
        if (changeElement) {
            const totalChange = newValue - 124212.65; // Original value
            const percentChange = (totalChange / 124212.65) * 100;

            changeElement.innerHTML = `
                <i class="fas fa-arrow-${totalChange >= 0 ? 'up' : 'down'}"></i>
                ${totalChange >= 0 ? '+' : ''}$${Math.abs(totalChange).toLocaleString('en-US', {
                minimumFractionDigits: 2,
                maximumFractionDigits: 2
            })} (${percentChange >= 0 ? '+' : ''}${percentChange.toFixed(2)}%) today
            `;

            changeElement.className = `value-change ${totalChange >= 0 ? 'text-success' : 'text-danger'}`;
        }
    }

    // Simulate holding price changes
    document.querySelectorAll('.holding-item').forEach(item => {
        const valueEl = item.querySelector('.holding-value .value');
        const changeEl = item.querySelector('.holding-value .change');

        if (valueEl && changeEl) {
            const currentValue = parseFloat(valueEl.textContent.replace(/[$,]/g, ''));
            const change = (Math.random() - 0.5) * 0.01 * currentValue;
            const newValue = currentValue + change;
            const percent = (change / currentValue) * 100;

            valueEl.textContent = '$' + newValue.toLocaleString('en-US', {
                minimumFractionDigits: 2,
                maximumFractionDigits: 2
            });

            changeEl.textContent = (percent >= 0 ? '+' : '') + percent.toFixed(2) + '%';
            changeEl.className = `change ${percent >= 0 ? 'text-success' : 'text-danger'}`;
        }
    });
}

// Uncomment to enable live updates
// setInterval(simulateLiveData, 5000);

// === Alert Management ===
function deleteAlert(button) {
    const alertItem = button.closest('.alert-item');
    if (alertItem) {
        alertItem.style.opacity = '0';
        alertItem.style.transform = 'translateX(-20px)';
        setTimeout(() => {
            alertItem.remove();
        }, 300);
    }
}

function resetAlert(button) {
    const alertItem = button.closest('.alert-item');
    if (alertItem) {
        alertItem.classList.remove('triggered');
        alertItem.querySelector('.alert-status').textContent = 'Watching';
        alertItem.querySelector('.alert-icon i').className = 'fas fa-bell';
    }
}

// Attach click handlers for alert buttons
document.querySelectorAll('.alert-item .btn-icon').forEach(btn => {
    btn.addEventListener('click', function () {
        if (this.querySelector('.fa-trash')) {
            deleteAlert(this);
        } else if (this.querySelector('.fa-redo')) {
            resetAlert(this);
        }
    });
});
