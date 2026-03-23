/*============================================================================
  Form Validator - Client-side Validation
  ============================================================================*/

const formValidators = {
    // Email validation
    validateEmail: (email) => {
        const regex = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;
        return regex.test(email);
    },
    
    // Hex color validation
    validateColor: (color) => {
        const regex = /^#[0-9A-Fa-f]{6}$/;
        return regex.test(color);
    },
    
    // Country code validation (ISO 3166-1 alpha-2)
    validateCountryCode: (code) => {
        const regex = /^[A-Z]{2}$/;
        return regex.test(code);
    },
    
    // Coordinates validation (WGS84)
    validateCoordinates: (lat, lon) => {
        const latNum = parseFloat(lat);
        const lonNum = parseFloat(lon);
        return (latNum >= -90 && latNum <= 90) && (lonNum >= -180 && lonNum <= 180);
    },
    
    // Skills validation
    validateSkills: (skill) => {
        const validSkills = ['MachineryDriving', 'WritingReports', 'CustomerRelationships'];
        return validSkills.includes(skill);
    },
    
    // Positive number validation
    validatePositiveNumber: (num) => {
        return !isNaN(num) && parseFloat(num) > 0;
    },
    
    // Percentage validation (0-100)
    validatePercentage: (num) => {
        const n = parseFloat(num);
        return !isNaN(n) && n >= 0 && n <= 100;
    },
    
    // Date validation (ISO 8601)
    validateDate: (dateStr) => {
        const date = new Date(dateStr);
        return date instanceof Date && !isNaN(date.getTime());
    },
    
    // Required field
    validateRequired: (value) => {
        return value !== '' && value !== null && value !== undefined;
    },
    
    // Min length
    validateMinLength: (value, minLength) => {
        return value.length >= minLength;
    },
    
    // Max length
    validateMaxLength: (value, maxLength) => {
        return value.length <= maxLength;
    }
};

// Add real-time validation to form inputs
document.addEventListener('DOMContentLoaded', () => {
    setupFormValidation();
});

function setupFormValidation() {
    // Email inputs
    document.querySelectorAll('input[type="email"]').forEach(input => {
        input.addEventListener('blur', () => {
            const isValid = formValidators.validateEmail(input.value);
            updateValidationState(input, isValid);
        });
    });
    
    // Color inputs
    document.querySelectorAll('input[type="color"]').forEach(input => {
        input.addEventListener('change', () => {
            const isValid = formValidators.validateColor(input.value);
            updateValidationState(input, isValid);
        });
    });
    
    // Number inputs (positive)
    document.querySelectorAll('input[type="number"]').forEach(input => {
        if (input.min === '0' || input.min === '0.01') {
            input.addEventListener('blur', () => {
                const isValid = formValidators.validatePositiveNumber(input.value);
                updateValidationState(input, isValid);
            });
        }
    });
    
    // Date inputs
    document.querySelectorAll('input[type="date"], input[type="datetime-local"]').forEach(input => {
        input.addEventListener('blur', () => {
            const isValid = formValidators.validateDate(input.value);
            updateValidationState(input, isValid);
        });
    });
}

function updateValidationState(input, isValid) {
    if (isValid && input.value !== '') {
        input.style.borderColor = 'var(--color-success)';
        input.style.boxShadow = '0 0 0 3px rgba(76, 175, 80, 0.1)';
        showValidationMessage(input, 'Valid', 'success');
    } else if (!isValid && input.value !== '') {
        input.style.borderColor = 'var(--color-danger)';
        input.style.boxShadow = '0 0 0 3px rgba(244, 67, 54, 0.1)';
        showValidationMessage(input, 'Invalid format', 'danger');
    } else {
        input.style.borderColor = 'var(--border-color)';
        input.style.boxShadow = '';
    }
}

function showValidationMessage(input, message, type) {
    let messageEl = input.nextElementSibling;
    
    if (!messageEl || !messageEl.classList.contains('validation-message')) {
        messageEl = document.createElement('small');
        messageEl.className = 'validation-message';
        input.parentNode.insertBefore(messageEl, input.nextSibling);
    }
    
    messageEl.textContent = message;
    messageEl.style.color = type === 'success' ? 'var(--color-success)' : 'var(--color-danger)';
}

console.log('✅ Form validator module loaded');
