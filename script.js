// EvacGen MVP - Frontend JavaScript

const API_BASE_URL = window.location.origin;

// Form submission handler
document.getElementById('evacuationForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const form = e.target;
    const submitBtn = document.getElementById('submitBtn');
    const loading = document.getElementById('loading');
    const error = document.getElementById('error');
    const resultsSection = document.getElementById('resultsSection');
    const formSection = document.querySelector('.form-section');
    
    // Hide previous results/errors
    error.style.display = 'none';
    resultsSection.style.display = 'none';
    formSection.style.display = 'none';
    
    // Show loading
    loading.style.display = 'block';
    submitBtn.disabled = true;
    
    // Get form values
    const hazard = document.getElementById('hazard').value;
    const severity = document.querySelector('input[name="severity"]:checked').value;
    const useLLM = document.getElementById('useLLM').checked;
    
    try {
        // Make API request
        const response = await fetch(
            `${API_BASE_URL}/api/evacuate?hazard=${encodeURIComponent(hazard)}&severity=${encodeURIComponent(severity)}&use_llm=${useLLM}`
        );
        
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || 'Failed to generate instructions');
        }
        
        const data = await response.json();
        
        // Display results
        displayResults(data);
        
    } catch (err) {
        // Display error
        document.getElementById('errorMessage').textContent = err.message;
        error.style.display = 'block';
        formSection.style.display = 'block';
    } finally {
        loading.style.display = 'none';
        submitBtn.disabled = false;
    }
});

function displayResults(data) {
    const resultsSection = document.getElementById('resultsSection');
    const formSection = document.querySelector('.form-section');
    const instructionsBox = document.getElementById('instructionsBox');
    
    // Update result info
    document.getElementById('resultHazard').textContent = 
        data.hazard.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase());
    document.getElementById('resultSeverity').textContent = 
        data.severity.charAt(0).toUpperCase() + data.severity.slice(1);
    
    // Format and display instructions
    let instructions = data.instructions;
    
    // If instructions are plain text, format them nicely
    if (instructions && !instructions.includes('<ol>') && !instructions.includes('<ul>')) {
        // Try to detect numbered list format
        const lines = instructions.split('\n');
        let formatted = '';
        
        for (let line of lines) {
            line = line.trim();
            if (!line) continue;
            
            // Check if line starts with a number
            const numberedMatch = line.match(/^(\d+)\.\s*(.+)$/);
            if (numberedMatch) {
                formatted += `${numberedMatch[1]}. ${numberedMatch[2]}\n`;
            } else {
                formatted += `${line}\n`;
            }
        }
        
        instructions = formatted || instructions;
    }
    
    instructionsBox.textContent = instructions;
    
    // Show results, hide form
    resultsSection.style.display = 'block';
    formSection.style.display = 'none';
}

function resetForm() {
    const formSection = document.querySelector('.form-section');
    const resultsSection = document.getElementById('resultsSection');
    const error = document.getElementById('error');
    const loading = document.getElementById('loading');
    
    // Reset form
    document.getElementById('evacuationForm').reset();
    document.getElementById('medium').checked = true;
    document.getElementById('useLLM').checked = true;
    
    // Show form, hide everything else
    formSection.style.display = 'block';
    resultsSection.style.display = 'none';
    error.style.display = 'none';
    loading.style.display = 'none';
    
    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Load available hazards on page load (optional enhancement)
async function loadHazards() {
    try {
        const response = await fetch(`${API_BASE_URL}/api/hazards`);
        const data = await response.json();
        // Could populate dropdown dynamically, but we're using static for now
        console.log('Available hazards:', data.hazards);
    } catch (err) {
        console.error('Failed to load hazards:', err);
    }
}

// Initialize on page load
window.addEventListener('DOMContentLoaded', () => {
    loadHazards();
});

