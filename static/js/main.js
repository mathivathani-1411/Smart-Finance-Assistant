// Common JavaScript functionality for Smart Finance Assistant

// Global variables and utilities
const API_BASE = '';

// Utility functions
function showAlert(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type}`;
    alertDiv.textContent = message;

    // Insert at top of page
    const firstElement = document.body.firstChild;
    document.body.insertBefore(alertDiv, firstElement);

    // Remove after 5 seconds
    setTimeout(() => {
        alertDiv.remove();
    }, 5000);
}

function formatCurrency(amount) {
    return new Intl.NumberFormat('en-IN', {
        style: 'currency',
        currency: 'INR'
    }).format(amount);
}

function formatNumber(number) {
    return new Intl.NumberFormat('en-IN').format(number);
}

// API helper functions
async function apiCall(endpoint, method = 'GET', data = null) {
    const options = {
        method: method,
        headers: {
            'Content-Type': 'application/json',
        }
    };

    if (data) {
        options.body = JSON.stringify(data);
    }

    try {
        const response = await fetch(API_BASE + endpoint, options);
        return await response.json();
    } catch (error) {
        console.error('API call failed:', error);
        showAlert('Network error. Please try again.', 'error');
        return { success: false, error: error.message };
    }
}

// Digital Jar functionality
async function createJar(name, target) {
    const result = await apiCall('/api/create-jar', 'POST', { name, target });
    if (result.success) {
        showAlert('Jar created successfully!', 'success');
        location.reload();
    } else {
        showAlert('Failed to create jar. Please try again.', 'error');
    }
}

async function addMoneyToJar(jarId, amount) {
    const result = await apiCall('/api/add-money', 'POST', { 
        jar_id: jarId, 
        amount: parseFloat(amount) 
    });
    if (result.success) {
        showAlert('Money added successfully!', 'success');
        location.reload();
    } else {
        showAlert('Failed to add money. Please try again.', 'error');
    }
}

// Habit tracking functionality
async function toggleHabit(habitId) {
    const result = await apiCall('/api/toggle-habit', 'POST', { habit_id: habitId });
    if (result.success) {
        location.reload();
    } else {
        showAlert('Failed to update habit. Please try again.', 'error');
    }
}

async function addHabit(name, target) {
    const result = await apiCall('/api/add-habit', 'POST', { name, target });
    if (result.success) {
        showAlert('Habit added successfully!', 'success');
        location.reload();
    } else {
        showAlert('Failed to add habit. Please try again.', 'error');
    }
}

// AI Q&A functionality
async function askAI(question) {
    const result = await apiCall('/api/ask-ai', 'POST', { question });
    return result.response || 'Sorry, I could not process your question.';
}

// NLU Analysis functionality
async function analyzeText(text) {
    const result = await apiCall('/api/analyze-text', 'POST', { text });
    return result.analysis || null;
}

// Initialize page functionality
document.addEventListener('DOMContentLoaded', function() {
    // Add smooth scrolling to all links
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

    // Add loading states to forms
    document.querySelectorAll('form').forEach(form => {
        form.addEventListener('submit', function() {
            const submitBtn = form.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.innerHTML = '<span class="loading"></span> Processing...';
            }
        });
    });

    // Add hover effects to cards
    document.querySelectorAll('.card').forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-2px)';
        });

        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });
});

// Export functions for global use
window.SmartFinance = {
    createJar,
    addMoneyToJar,
    toggleHabit,
    addHabit,
    askAI,
    analyzeText,
    showAlert,
    formatCurrency,
    formatNumber
};
