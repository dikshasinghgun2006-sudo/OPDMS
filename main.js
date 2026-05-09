/**
 * OPDMS - Main JavaScript
 * Handles client-side interactions, form validation, and UI enhancements.
 */

// ============================================================
// Auto-dismiss flash messages after 5 seconds
// ============================================================
document.addEventListener('DOMContentLoaded', () => {
    // Auto-dismiss alerts
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.animation = 'slideOutRight 0.4s ease-in forwards';
            setTimeout(() => alert.remove(), 400);
        }, 5000);
    });

    // Mobile hamburger menu toggle
    const hamburger = document.querySelector('.hamburger');
    const navMenu = document.querySelector('.navbar-nav');
    if (hamburger && navMenu) {
        hamburger.addEventListener('click', () => {
            navMenu.classList.toggle('show');
            hamburger.textContent = navMenu.classList.contains('show') ? '✕' : '☰';
        });

        // Close menu on nav link click
        navMenu.querySelectorAll('.nav-link').forEach(link => {
            link.addEventListener('click', () => {
                navMenu.classList.remove('show');
                hamburger.textContent = '☰';
            });
        });
    }

    // Password visibility toggle
    document.querySelectorAll('.input-toggle').forEach(toggle => {
        toggle.addEventListener('click', () => {
            const input = toggle.parentElement.querySelector('input');
            if (input.type === 'password') {
                input.type = 'text';
                toggle.textContent = '🙈';
            } else {
                input.type = 'password';
                toggle.textContent = '👁';
            }
        });
    });

    // Form validation styling
    document.querySelectorAll('.form-control').forEach(input => {
        input.addEventListener('invalid', () => {
            input.style.borderColor = 'var(--danger)';
            input.style.boxShadow = '0 0 0 3px rgba(255, 82, 82, 0.15)';
        });

        input.addEventListener('input', () => {
            if (input.validity.valid) {
                input.style.borderColor = '';
                input.style.boxShadow = '';
            }
        });
    });

    // Animate stat counters on dashboard
    animateCounters();
});

// ============================================================
// Close alert manually
// ============================================================
function closeAlert(element) {
    const alert = element.closest('.alert');
    alert.style.animation = 'slideOutRight 0.4s ease-in forwards';
    setTimeout(() => alert.remove(), 400);
}

// Add slideOutRight animation
const styleSheet = document.createElement('style');
styleSheet.textContent = `
    @keyframes slideOutRight {
        from { opacity: 1; transform: translateX(0); }
        to { opacity: 0; transform: translateX(100px); }
    }
`;
document.head.appendChild(styleSheet);

// ============================================================
// Animate number counters
// ============================================================
function animateCounters() {
    const counters = document.querySelectorAll('.stat-value[data-count]');
    counters.forEach(counter => {
        const target = parseFloat(counter.getAttribute('data-count'));
        const isCurrency = counter.getAttribute('data-currency') === 'true';
        const duration = 1500;
        const startTime = performance.now();

        function updateCounter(currentTime) {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);

            // Easing function (ease-out cubic)
            const eased = 1 - Math.pow(1 - progress, 3);
            const current = target * eased;

            if (isCurrency) {
                counter.textContent = '₹' + formatNumber(current.toFixed(0));
            } else {
                counter.textContent = Math.round(current).toLocaleString();
            }

            if (progress < 1) {
                requestAnimationFrame(updateCounter);
            } else {
                if (isCurrency) {
                    counter.textContent = '₹' + formatNumber(target.toFixed(2));
                } else {
                    counter.textContent = Math.round(target).toLocaleString();
                }
            }
        }

        requestAnimationFrame(updateCounter);
    });
}

function formatNumber(num) {
    return parseFloat(num).toLocaleString('en-IN');
}

// ============================================================
// Form submission with loading state
// ============================================================
function handleFormSubmit(form) {
    const submitBtn = form.querySelector('button[type="submit"]');
    if (submitBtn) {
        submitBtn.classList.add('loading');
        submitBtn.disabled = true;
    }
    return true;
}

// ============================================================
// Confirm deletion
// ============================================================
function confirmDelete(patientName) {
    return confirm(`Are you sure you want to delete patient "${patientName}"? This action cannot be undone.`);
}

// ============================================================
// Client-side form validation helpers
// ============================================================
function validatePatientForm(form) {
    const patientId = form.querySelector('[name="patient_id"]');
    const name = form.querySelector('[name="name"]');
    const age = form.querySelector('[name="age"]');
    const feesAmount = form.querySelector('[name="fees_amount"]');
    
    let errors = [];

    if (patientId && !patientId.value.trim()) {
        errors.push('Patient ID is required');
    }

    if (name && !name.value.trim()) {
        errors.push('Patient name is required');
    }

    if (age) {
        const ageVal = parseInt(age.value);
        if (isNaN(ageVal) || ageVal < 1 || ageVal > 150) {
            errors.push('Age must be between 1 and 150');
        }
    }

    if (feesAmount) {
        const feeVal = parseFloat(feesAmount.value);
        if (isNaN(feeVal) || feeVal < 0) {
            errors.push('Fees amount must be a valid positive number');
        }
    }

    if (errors.length > 0) {
        alert(errors.join('\n'));
        return false;
    }

    return true;
}

// ============================================================
// Date validation helper
// ============================================================
function validateDates(form) {
    const admissionDate = form.querySelector('[name="admission_date"]');
    const dischargeDate = form.querySelector('[name="discharge_date"]');

    if (admissionDate && dischargeDate && dischargeDate.value) {
        if (new Date(dischargeDate.value) < new Date(admissionDate.value)) {
            alert('Discharge date cannot be before admission date.');
            dischargeDate.focus();
            return false;
        }
    }
    return true;
}

// ============================================================
// Combined form validation
// ============================================================
function validateAndSubmit(form) {
    if (!validatePatientForm(form)) return false;
    if (!validateDates(form)) return false;
    return handleFormSubmit(form);
}
