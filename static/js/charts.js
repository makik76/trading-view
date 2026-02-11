/* ================================
   TradeView Pro - Charts Page JS
   ================================ */

document.addEventListener('DOMContentLoaded', function () {
    initWatchlist();
    initTimeframes();
    initChartTypes();
    initDrawingTools();
    initOrderForm();
    initOrderBook();
    initPanelTabs();
});

// === Watchlist ===
function initWatchlist() {
    const watchlistItems = document.querySelectorAll('.watchlist-item');

    watchlistItems.forEach(item => {
        item.addEventListener('click', function () {
            document.querySelector('.watchlist-item.active')?.classList.remove('active');
            this.classList.add('active');

            const symbol = this.dataset.symbol;
            if (symbol) {
                loadChart(symbol);
            }
        });
    });
}

function loadChart(symbol) {
    console.log('Loading chart for:', symbol);
    // Update symbol display
    const symbolName = document.querySelector('.symbol-info .symbol-name');
    if (symbolName) {
        symbolName.textContent = symbol;
    }
}

// === Timeframes ===
function initTimeframes() {
    const tfButtons = document.querySelectorAll('.tf-btn');

    tfButtons.forEach(btn => {
        btn.addEventListener('click', function () {
            document.querySelector('.tf-btn.active')?.classList.remove('active');
            this.classList.add('active');

            const timeframe = this.textContent;
            changeTimeframe(timeframe);
        });
    });
}

function changeTimeframe(tf) {
    console.log('Changing timeframe to:', tf);
    // Update chart with new timeframe
}

// === Chart Types ===
function initChartTypes() {
    const typeButtons = document.querySelectorAll('.type-btn');

    typeButtons.forEach(btn => {
        btn.addEventListener('click', function () {
            document.querySelector('.type-btn.active')?.classList.remove('active');
            this.classList.add('active');

            const type = this.getAttribute('title');
            changeChartType(type);
        });
    });
}

function changeChartType(type) {
    console.log('Changing chart type to:', type);
    // Update chart visualization
}

// === Drawing Tools ===
function initDrawingTools() {
    const toolButtons = document.querySelectorAll('.tool-btn');

    toolButtons.forEach(btn => {
        btn.addEventListener('click', function () {
            // Only deactivate within same group for drawing tools
            const group = this.closest('.tool-group');
            if (group && !this.getAttribute('title')?.includes('Undo') &&
                !this.getAttribute('title')?.includes('Redo') &&
                !this.getAttribute('title')?.includes('Delete')) {
                group.querySelector('.tool-btn.active')?.classList.remove('active');
                this.classList.add('active');
            }

            const tool = this.getAttribute('title');
            selectTool(tool);
        });
    });
}

function selectTool(tool) {
    console.log('Selected tool:', tool);

    // Handle special tools
    switch (tool) {
        case 'Undo':
            undoAction();
            break;
        case 'Redo':
            redoAction();
            break;
        case 'Delete All':
            deleteAllDrawings();
            break;
        default:
            // Set current drawing tool
            break;
    }
}

function undoAction() {
    console.log('Undo');
}

function redoAction() {
    console.log('Redo');
}

function deleteAllDrawings() {
    if (confirm('Delete all drawings?')) {
        console.log('All drawings deleted');
    }
}

// === Order Form ===
function initOrderForm() {
    // Order type tabs
    const orderTabs = document.querySelectorAll('.order-widget .order-tab');
    orderTabs.forEach(tab => {
        tab.addEventListener('click', function () {
            orderTabs.forEach(t => t.classList.remove('active'));
            this.classList.add('active');

            const isSell = this.classList.contains('sell');
            updateOrderButton(isSell);
        });
    });

    // Order type buttons
    const orderTypes = document.querySelectorAll('.order-type-btn');
    orderTypes.forEach(btn => {
        btn.addEventListener('click', function () {
            orderTypes.forEach(b => b.classList.remove('active'));
            this.classList.add('active');
        });
    });

    // Amount presets
    const presets = document.querySelectorAll('.preset-btn');
    presets.forEach(btn => {
        btn.addEventListener('click', function () {
            const percent = parseFloat(this.textContent);
            calculateAmount(percent);
        });
    });

    // Input calculations
    const priceInput = document.querySelector('.order-form input[value*="3,456"]');
    const amountInput = document.querySelector('.order-form input[placeholder="0.00"]');

    if (priceInput && amountInput) {
        [priceInput, amountInput].forEach(input => {
            input.addEventListener('input', calculateTotal);
        });
    }
}

function updateOrderButton(isSell) {
    const btn = document.querySelector('.order-form .btn-success');
    if (btn) {
        if (isSell) {
            btn.className = 'btn btn-danger btn-lg w-full';
            btn.innerHTML = '<i class="fas fa-arrow-down"></i> Sell ETH';
        } else {
            btn.className = 'btn btn-success btn-lg w-full';
            btn.innerHTML = '<i class="fas fa-arrow-up"></i> Buy ETH';
        }
    }
}

function calculateAmount(percent) {
    const balanceEl = document.querySelector('.balance-value');
    if (!balanceEl) return;

    const balance = parseFloat(balanceEl.textContent.replace(/[^0-9.]/g, ''));
    const amount = (balance * percent / 100).toFixed(2);

    const totalInput = document.querySelector('.order-form input[readonly]');
    if (totalInput) {
        totalInput.value = amount;
    }

    calculateTotal();
}

function calculateTotal() {
    const priceInput = document.querySelector('.order-form input[value*="3,456"]');
    const totalInput = document.querySelector('.order-form input[readonly]');
    const amountInput = document.querySelector('.order-form input[placeholder="0.00"]');

    if (priceInput && amountInput && totalInput) {
        const price = parseFloat(priceInput.value.replace(/,/g, '')) || 0;
        const amount = parseFloat(amountInput.value) || 0;
        const total = price * amount;

        totalInput.value = total.toFixed(2);
    }
}

// === Order Book ===
function initOrderBook() {
    const bookRows = document.querySelectorAll('.book-row');

    bookRows.forEach(row => {
        row.addEventListener('click', function () {
            const price = this.querySelector('span').textContent;
            const priceInput = document.querySelector('.order-form input[value*="3,456"]');
            if (priceInput) {
                priceInput.value = price;
                calculateTotal();
            }
        });
    });

    // Simulate order book updates
    // setInterval(updateOrderBook, 1000);
}

function updateOrderBook() {
    const rows = document.querySelectorAll('.book-row');

    rows.forEach(row => {
        const cells = row.querySelectorAll('span');
        if (cells.length >= 2) {
            // Simulate small amount changes
            const currentAmount = parseFloat(cells[1].textContent);
            const change = (Math.random() - 0.5) * 0.5;
            const newAmount = Math.max(0.1, currentAmount + change).toFixed(2);
            cells[1].textContent = newAmount;

            // Update total
            const price = parseFloat(cells[0].textContent.replace(/,/g, ''));
            cells[2].textContent = (price * parseFloat(newAmount)).toFixed(2);
        }
    });
}

// === Panel Tabs ===
function initPanelTabs() {
    const panelTabs = document.querySelectorAll('.panel-tab');

    panelTabs.forEach(tab => {
        tab.addEventListener('click', function () {
            panelTabs.forEach(t => t.classList.remove('active'));
            this.classList.add('active');

            const panel = this.textContent.trim().toLowerCase();
            switchPanel(panel);
        });
    });
}

function switchPanel(panel) {
    console.log('Switching to panel:', panel);
    // Show/hide relevant panel content
}

// === Keyboard Shortcuts ===
document.addEventListener('keydown', function (e) {
    // Ctrl/Cmd + Z for undo
    if ((e.ctrlKey || e.metaKey) && e.key === 'z' && !e.shiftKey) {
        e.preventDefault();
        undoAction();
    }

    // Ctrl/Cmd + Shift + Z for redo
    if ((e.ctrlKey || e.metaKey) && e.key === 'z' && e.shiftKey) {
        e.preventDefault();
        redoAction();
    }

    // Delete key
    if (e.key === 'Delete' || e.key === 'Backspace') {
        // Delete selected drawing
    }

    // Escape to cancel
    if (e.key === 'Escape') {
        // Cancel current drawing action
    }
});

// === Crosshair ===
const chartArea = document.querySelector('.chart-area');
if (chartArea) {
    chartArea.addEventListener('mousemove', function (e) {
        // Update crosshair position
        const rect = this.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;

        // Could update crosshair lines here
    });
}
