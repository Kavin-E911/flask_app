// Main JavaScript file for Job Search Assistant

// Global variables
let currentUser = null;
let systemStatus = {};

// Initialize the application
$(document).ready(function() {
    initializeApp();
    setActiveNavItem();
    initializeTooltips();
});

// Initialize the application
function initializeApp() {
    console.log('Job Search Assistant initialized');
    
    // Load system status
    loadSystemStatus();
    
    // Set up AJAX defaults
    $.ajaxSetup({
        beforeSend: function(xhr, settings) {
            if (settings.type === 'POST' || settings.type === 'PUT' || settings.type === 'DELETE') {
                xhr.setRequestHeader('X-CSRFToken', getCookie('csrf_token'));
            }
        }
    });
    
    // Handle AJAX errors globally
    $(document).ajaxError(function(event, xhr, settings, error) {
        if (xhr.status === 401) {
            showToast('Error', 'Session expired. Please refresh the page.', 'error');
        } else if (xhr.status === 500) {
            showToast('Error', 'Internal server error. Please try again later.', 'error');
        }
    });
}

// Set active navigation item
function setActiveNavItem() {
    const currentPath = window.location.pathname;
    $('.navbar-nav .nav-link').removeClass('active');
    
    $('.navbar-nav .nav-link').each(function() {
        const href = $(this).attr('href');
        if (href === currentPath) {
            $(this).addClass('active');
        }
    });
}

// Initialize tooltips
function initializeTooltips() {
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

// Show loading spinner
function showLoading(message = 'Loading...') {
    const spinner = $('#loadingSpinner');
    spinner.find('.visually-hidden').text(message);
    spinner.show();
}

// Hide loading spinner
function hideLoading() {
    $('#loadingSpinner').hide();
}

// Show toast notification
function showToast(title, message, type = 'info') {
    const toast = $('#toastNotification');
    const toastBody = toast.find('.toast-body');
    const toastHeader = toast.find('.toast-header');
    
    // Set icon based on type
    let icon = 'fas fa-info-circle';
    let bgClass = 'bg-info';
    
    switch (type) {
        case 'success':
            icon = 'fas fa-check-circle';
            bgClass = 'bg-success';
            break;
        case 'error':
            icon = 'fas fa-exclamation-circle';
            bgClass = 'bg-danger';
            break;
        case 'warning':
            icon = 'fas fa-exclamation-triangle';
            bgClass = 'bg-warning';
            break;
    }
    
    // Update toast content
    toastHeader.find('i').attr('class', icon + ' me-2 text-white');
    toastHeader.find('strong').text(title);
    toastHeader.removeClass('bg-info bg-success bg-danger bg-warning').addClass(bgClass);
    toastBody.text(message);
    
    // Show toast
    const bsToast = new bootstrap.Toast(toast[0]);
    bsToast.show();
}

// Load system status
function loadSystemStatus() {
    $.ajax({
        url: '/api/system_status',
        type: 'GET',
        success: function(data) {
            if (data.success) {
                systemStatus = data.status;
                updateSystemStatusDisplay();
            }
        },
        error: function(xhr, status, error) {
            console.error('Error loading system status:', error);
        }
    });
}

// Update system status display
function updateSystemStatusDisplay() {
    // This function can be overridden by individual pages
    console.log('System status updated:', systemStatus);
}

// Format date
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

// Format file size
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}

// Validate email
function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

// Validate phone number
function validatePhone(phone) {
    const re = /^[\+]?[1-9][\d]{0,15}$/;
    return re.test(phone.replace(/\s/g, ''));
}

// Truncate text
function truncateText(text, maxLength) {
    if (text.length <= maxLength) {
        return text;
    }
    return text.substring(0, maxLength) + '...';
}

// Escape HTML
function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, function(m) { return map[m]; });
}

// Get cookie value
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

// Copy text to clipboard
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(function() {
        showToast('Success', 'Copied to clipboard!', 'success');
    }, function() {
        showToast('Error', 'Failed to copy to clipboard.', 'error');
    });
}

// Download text as file
function downloadTextFile(filename, content) {
    const blob = new Blob([content], { type: 'text/plain' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    window.URL.revokeObjectURL(url);
}

// Animate element
function animateElement(element, animation) {
    $(element).addClass('animate__animated animate__' + animation);
    $(element).one('animationend', function() {
        $(element).removeClass('animate__animated animate__' + animation);
    });
}

// Debounce function
function debounce(func, wait, immediate) {
    var timeout;
    return function() {
        var context = this, args = arguments;
        var later = function() {
            timeout = null;
            if (!immediate) func.apply(context, args);
        };
        var callNow = immediate && !timeout;
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
        if (callNow) func.apply(context, args);
    };
}

// Throttle function
function throttle(func, limit) {
    var inThrottle;
    return function() {
        var args = arguments;
        var context = this;
        if (!inThrottle) {
            func.apply(context, args);
            inThrottle = true;
            setTimeout(function() {
                inThrottle = false;
            }, limit);
        }
    };
}

// Smooth scroll to element
function smoothScrollTo(element, offset = 0) {
    const elementTop = $(element).offset().top;
    $('html, body').animate({
        scrollTop: elementTop - offset
    }, 500);
}

// Check if element is in viewport
function isInViewport(element) {
    const rect = element.getBoundingClientRect();
    return (
        rect.top >= 0 &&
        rect.left >= 0 &&
        rect.bottom <= (window.innerHeight || document.documentElement.clientHeight) &&
        rect.right <= (window.innerWidth || document.documentElement.clientWidth)
    );
}

// Format currency
function formatCurrency(amount, currency = 'USD') {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: currency
    }).format(amount);
}

// Format number
function formatNumber(number) {
    return new Intl.NumberFormat('en-US').format(number);
}

// Generate random ID
function generateRandomId() {
    return Math.random().toString(36).substr(2, 9);
}

// Load more content (pagination helper)
function loadMoreContent(url, container, data = {}) {
    showLoading('Loading more content...');
    
    $.ajax({
        url: url,
        type: 'GET',
        data: data,
        success: function(response) {
            hideLoading();
            if (response.success) {
                $(container).append(response.html);
                if (!response.has_more) {
                    $('.load-more-btn').hide();
                }
            } else {
                showToast('Error', response.error || 'Failed to load more content.', 'error');
            }
        },
        error: function(xhr, status, error) {
            hideLoading();
            showToast('Error', 'Failed to load more content. Please try again.', 'error');
        }
    });
}

// Search functionality
function performSearch(query, searchType = 'general') {
    if (!query.trim()) {
        showToast('Warning', 'Please enter a search query.', 'warning');
        return;
    }
    
    showLoading('Searching...');
    
    $.ajax({
        url: '/api/search',
        type: 'POST',
        data: JSON.stringify({
            query: query,
            search_type: searchType
        }),
        contentType: 'application/json',
        success: function(response) {
            hideLoading();
            if (response.success) {
                displaySearchResults(response.results);
            } else {
                showToast('Error', response.error || 'Search failed.', 'error');
            }
        },
        error: function(xhr, status, error) {
            hideLoading();
            showToast('Error', 'Search failed. Please try again.', 'error');
        }
    });
}

// Display search results
function displaySearchResults(results) {
    // This function should be implemented by individual pages
    console.log('Search results:', results);
}

// Auto-save functionality
function autoSave(data, endpoint) {
    $.ajax({
        url: endpoint,
        type: 'POST',
        data: JSON.stringify(data),
        contentType: 'application/json',
        success: function(response) {
            if (response.success) {
                $('.auto-save-status').html('<i class="fas fa-check text-success"></i> Saved');
            }
        },
        error: function(xhr, status, error) {
            $('.auto-save-status').html('<i class="fas fa-exclamation-triangle text-warning"></i> Save failed');
        }
    });
}

// Form validation
function validateForm(formId) {
    const form = $(formId);
    let isValid = true;
    
    // Clear previous errors
    form.find('.is-invalid').removeClass('is-invalid');
    form.find('.invalid-feedback').remove();
    
    // Check required fields
    form.find('[required]').each(function() {
        if (!$(this).val().trim()) {
            $(this).addClass('is-invalid');
            $(this).after('<div class="invalid-feedback">This field is required.</div>');
            isValid = false;
        }
    });
    
    // Check email fields
    form.find('[type="email"]').each(function() {
        if ($(this).val() && !validateEmail($(this).val())) {
            $(this).addClass('is-invalid');
            $(this).after('<div class="invalid-feedback">Please enter a valid email address.</div>');
            isValid = false;
        }
    });
    
    // Check phone fields
    form.find('[type="tel"]').each(function() {
        if ($(this).val() && !validatePhone($(this).val())) {
            $(this).addClass('is-invalid');
            $(this).after('<div class="invalid-feedback">Please enter a valid phone number.</div>');
            isValid = false;
        }
    });
    
    return isValid;
}

// Modal helpers
function showModal(modalId) {
    const modal = new bootstrap.Modal(document.getElementById(modalId));
    modal.show();
}

function hideModal(modalId) {
    const modal = bootstrap.Modal.getInstance(document.getElementById(modalId));
    if (modal) {
        modal.hide();
    }
}

// Local storage helpers
function setLocalStorage(key, value) {
    try {
        localStorage.setItem(key, JSON.stringify(value));
    } catch (e) {
        console.error('Error saving to localStorage:', e);
    }
}

function getLocalStorage(key) {
    try {
        const item = localStorage.getItem(key);
        return item ? JSON.parse(item) : null;
    } catch (e) {
        console.error('Error reading from localStorage:', e);
        return null;
    }
}

function removeLocalStorage(key) {
    try {
        localStorage.removeItem(key);
    } catch (e) {
        console.error('Error removing from localStorage:', e);
    }
}

// Export functions for use in other scripts
window.JobSearchAssistant = {
    showLoading,
    hideLoading,
    showToast,
    formatDate,
    formatFileSize,
    validateEmail,
    validatePhone,
    truncateText,
    escapeHtml,
    copyToClipboard,
    downloadTextFile,
    animateElement,
    debounce,
    throttle,
    smoothScrollTo,
    isInViewport,
    formatCurrency,
    formatNumber,
    generateRandomId,
    loadMoreContent,
    performSearch,
    autoSave,
    validateForm,
    showModal,
    hideModal,
    setLocalStorage,
    getLocalStorage,
    removeLocalStorage
};
