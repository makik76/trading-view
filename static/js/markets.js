/* ================================
   TradeView Pro - Markets Page JS
   ================================ */

document.addEventListener('DOMContentLoaded', function () {
    initCategoryFilter();
    initMarketSearch();
    initTableSort();
    initPagination();
    initPillToggle();
});

// === Category Filter ===
function initCategoryFilter() {
    const categoryBtns = document.querySelectorAll('.category-btn');

    categoryBtns.forEach(btn => {
        btn.addEventListener('click', function () {
            categoryBtns.forEach(b => b.classList.remove('active'));
            this.classList.add('active');

            const category = this.dataset.category;
            filterByCategory(category);
        });
    });
}

function filterByCategory(category) {
    const rows = document.querySelectorAll('.table-row');

    rows.forEach(row => {
        if (category === 'all') {
            row.style.display = '';
        } else {
            // Filter logic based on symbol category
            const symbol = row.dataset.symbol;
            const isMatch = checkCategory(symbol, category);
            row.style.display = isMatch ? '' : 'none';
        }
    });

    // Also filter trending cards
    const trendingCards = document.querySelectorAll('.trending-card');
    trendingCards.forEach(card => {
        if (category === 'all') {
            card.style.display = '';
        } else {
            // Filter logic
            card.style.display = '';
        }
    });
}

function checkCategory(symbol, category) {
    const cryptoSymbols = ['BTC', 'ETH', 'SOL', 'XRP', 'ADA', 'DOT'];
    const stockSymbols = ['AAPL', 'TSLA', 'NVDA', 'MSFT', 'GOOGL', 'META'];
    const forexSymbols = ['EURUSD', 'GBPUSD', 'USDJPY'];

    switch (category) {
        case 'crypto':
            return cryptoSymbols.includes(symbol);
        case 'stocks':
            return stockSymbols.includes(symbol);
        case 'forex':
            return forexSymbols.includes(symbol);
        default:
            return true;
    }
}

// === Market Search ===
function initMarketSearch() {
    const searchInput = document.getElementById('marketSearch');

    if (searchInput) {
        searchInput.addEventListener('input', debounce(function (e) {
            const query = e.target.value.toLowerCase().trim();
            searchMarkets(query);
        }, 200));
    }
}

function searchMarkets(query) {
    const rows = document.querySelectorAll('.table-row');

    rows.forEach(row => {
        const symbolName = row.querySelector('.table-symbol-name')?.textContent.toLowerCase() || '';
        const symbolTicker = row.querySelector('.table-symbol-full')?.textContent.toLowerCase() || '';

        if (query === '' || symbolName.includes(query) || symbolTicker.includes(query)) {
            row.style.display = '';
        } else {
            row.style.display = 'none';
        }
    });

    // Also search trending cards
    const trendingCards = document.querySelectorAll('.trending-card');
    trendingCards.forEach(card => {
        const name = card.querySelector('.trending-name')?.textContent.toLowerCase() || '';
        const symbol = card.querySelector('.trending-symbol')?.textContent.toLowerCase() || '';

        if (query === '' || name.includes(query) || symbol.includes(query)) {
            card.style.display = '';
        } else {
            card.style.display = 'none';
        }
    });
}

// === Table Sorting ===
function initTableSort() {
    const headers = document.querySelectorAll('.data-table th');

    headers.forEach((header, index) => {
        if (index > 0 && index < 7) { // Skip rank and actions
            header.style.cursor = 'pointer';
            header.addEventListener('click', function () {
                sortTable(index, this);
            });
        }
    });
}

function sortTable(columnIndex, header) {
    const table = document.querySelector('.data-table');
    const tbody = table.querySelector('tbody');
    const rows = Array.from(tbody.querySelectorAll('tr'));

    // Determine sort direction
    const isAscending = header.classList.contains('sort-asc');

    // Remove sort classes from all headers
    table.querySelectorAll('th').forEach(th => {
        th.classList.remove('sort-asc', 'sort-desc');
    });

    // Add sort class to current header
    header.classList.add(isAscending ? 'sort-desc' : 'sort-asc');

    // Sort rows
    rows.sort((a, b) => {
        let aVal = a.cells[columnIndex].textContent.trim();
        let bVal = b.cells[columnIndex].textContent.trim();

        // Handle numeric values
        aVal = parseValue(aVal);
        bVal = parseValue(bVal);

        if (typeof aVal === 'number' && typeof bVal === 'number') {
            return isAscending ? bVal - aVal : aVal - bVal;
        }

        return isAscending ? bVal.localeCompare(aVal) : aVal.localeCompare(bVal);
    });

    // Re-append sorted rows
    rows.forEach(row => tbody.appendChild(row));

    // Update rank numbers
    rows.forEach((row, index) => {
        row.cells[0].textContent = index + 1;
    });
}

function parseValue(value) {
    // Remove currency symbols and convert K/M/B/T
    const clean = value.replace(/[$,%]/g, '').trim();

    if (clean.endsWith('T')) {
        return parseFloat(clean) * 1e12;
    } else if (clean.endsWith('B')) {
        return parseFloat(clean) * 1e9;
    } else if (clean.endsWith('M')) {
        return parseFloat(clean) * 1e6;
    } else if (clean.endsWith('K')) {
        return parseFloat(clean) * 1e3;
    }

    const num = parseFloat(clean.replace(/,/g, ''));
    return isNaN(num) ? clean : num;
}

// === Pagination ===
function initPagination() {
    const pageButtons = document.querySelectorAll('.page-btn:not(:disabled)');

    pageButtons.forEach(btn => {
        btn.addEventListener('click', function () {
            if (this.querySelector('i')) {
                // Navigation button
                const isNext = this.querySelector('.fa-chevron-right');
                navigatePage(isNext ? 'next' : 'prev');
            } else {
                // Page number button
                goToPage(parseInt(this.textContent));
            }
        });
    });
}

function navigatePage(direction) {
    const currentPage = document.querySelector('.page-btn.active');
    if (currentPage) {
        const currentNum = parseInt(currentPage.textContent);
        const newPage = direction === 'next' ? currentNum + 1 : currentNum - 1;
        goToPage(newPage);
    }
}

function goToPage(pageNum) {
    console.log('Going to page:', pageNum);

    // Update active button
    document.querySelectorAll('.page-btn').forEach(btn => {
        btn.classList.remove('active');
        if (btn.textContent == pageNum) {
            btn.classList.add('active');
        }
    });

    // Fetch page data (placeholder)
    // fetchPageData(pageNum);
}

// === Pill Toggle ===
function initPillToggle() {
    const pillOptions = document.querySelectorAll('.table-controls .pill-option');

    pillOptions.forEach(option => {
        option.addEventListener('click', function () {
            pillOptions.forEach(o => o.classList.remove('active'));
            this.classList.add('active');

            const sortType = this.textContent.trim().toLowerCase();
            sortByType(sortType);
        });
    });
}

function sortByType(type) {
    const tbody = document.querySelector('.data-table tbody');
    const rows = Array.from(tbody.querySelectorAll('tr'));

    rows.sort((a, b) => {
        let aVal, bVal;

        switch (type) {
            case 'gainers':
                aVal = parseFloat(a.querySelector('.change-badge')?.textContent.replace(/[^0-9.-]/g, '')) || 0;
                bVal = parseFloat(b.querySelector('.change-badge')?.textContent.replace(/[^0-9.-]/g, '')) || 0;
                return bVal - aVal; // Highest gainers first

            case 'losers':
                aVal = parseFloat(a.querySelector('.change-badge')?.textContent.replace(/[^0-9.-]/g, '')) || 0;
                bVal = parseFloat(b.querySelector('.change-badge')?.textContent.replace(/[^0-9.-]/g, '')) || 0;
                return aVal - bVal; // Biggest losers first

            case 'volume':
                aVal = parseValue(a.cells[4].textContent);
                bVal = parseValue(b.cells[4].textContent);
                return bVal - aVal; // Highest volume first

            default:
                return 0;
        }
    });

    rows.forEach((row, index) => {
        row.cells[0].textContent = index + 1;
        tbody.appendChild(row);
    });
}

// === Utility Functions ===
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// === Row Click Handler ===
document.querySelectorAll('.table-row').forEach(row => {
    row.addEventListener('click', function (e) {
        // Don't navigate if clicking the trade button
        if (e.target.closest('.btn')) return;

        const symbol = this.dataset.symbol;
        if (symbol) {
            window.location.href = `/charts/?symbol=${symbol}`;
        }
    });
});

// === Trending Card Click ===
document.querySelectorAll('.trending-card').forEach(card => {
    card.addEventListener('click', function () {
        const symbol = this.querySelector('.trending-symbol')?.textContent;
        if (symbol) {
            window.location.href = `/charts/?symbol=${symbol}`;
        }
    });
});
