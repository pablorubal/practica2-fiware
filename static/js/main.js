/*============================================================================
  FIWARE Warehouse Management - Main JavaScript
  ============================================================================*/

// Global state
const app = {
    currentPage: 'home',
    data: {
        employees: [],
        stores: [],
        products: [],
        shelves: [],
        inventory: []
    },
    currentLang: localStorage.getItem('lang') || 'en',
    isDarkMode: localStorage.getItem('darkMode') === 'true'
};

// Initialize app on page load
document.addEventListener('DOMContentLoaded', () => {
    console.log('🚀 Initializing FIWARE Warehouse Management System...');
    
    // Apply saved theme
    if (app.isDarkMode) {
        document.body.classList.add('dark-mode');
    }
    
    // Setup event listeners
    setupEventListeners();
    
    // Load initial data
    loadAllData();
    
    // Initialize Socket.IO
    initSocketIO();
    
    // Setup i18n
    updateUILanguage();
});

/*============================================================================
  EVENT LISTENERS
  ============================================================================*/

function setupEventListeners() {
    // Navigation
    document.querySelectorAll('.navbar-menu a').forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const page = link.dataset.page;
            navigateTo(page);
        });
    });
    
    // Theme toggle
    const themeToggle = document.getElementById('theme-toggle');
    themeToggle.addEventListener('click', () => {
        app.isDarkMode = !app.isDarkMode;
        document.body.classList.toggle('dark-mode');
        localStorage.setItem('darkMode', app.isDarkMode);
        themeToggle.innerHTML = app.isDarkMode 
            ? '<i class="fas fa-sun"></i>' 
            : '<i class="fas fa-moon"></i>';
    });
    
    // Language toggle
    const langToggle = document.getElementById('lang-toggle');
    langToggle.addEventListener('click', () => {
        app.currentLang = app.currentLang === 'en' ? 'es' : 'en';
        localStorage.setItem('lang', app.currentLang);
        langToggle.textContent = app.currentLang.toUpperCase();
        updateUILanguage();
    });
    
    // Add buttons
    document.getElementById('btn-add-employee')?.addEventListener('click', () => showEmployeeForm());
    document.getElementById('btn-add-store')?.addEventListener('click', () => showStoreForm());
    document.getElementById('btn-add-product')?.addEventListener('click', () => showProductForm());
    
    // Modal buttons
    document.querySelector('.close-btn')?.addEventListener('click', closeModal);
    document.getElementById('btn-modal-cancel')?.addEventListener('click', closeModal);
    document.getElementById('modal-backdrop')?.addEventListener('click', closeModal);
}

/*============================================================================
  NAVIGATION
  ============================================================================*/

function navigateTo(page) {
    console.log(`📍 Navigating to: ${page}`);
    
    // Hide all pages
    document.querySelectorAll('.page').forEach(p => {
        p.classList.remove('active');
    });
    
    // Show selected page
    const pageElement = document.getElementById(`page-${page}`);
    if (pageElement) {
        pageElement.classList.add('active');
        app.currentPage = page;
        
        // Load data for page if needed
        switch(page) {
            case 'employees':
                loadEmployees();
                break;
            case 'stores':
                loadStores();
                initializeMap();
                break;
            case 'products':
                loadProducts();
                break;
            case 'inventory':
                loadInventory();
                break;
        }
    }
    
    // Update navbar
    document.querySelectorAll('.navbar-menu a').forEach(link => {
        link.classList.toggle('active', link.dataset.page === page);
    });
}

/*============================================================================
  DATA LOADING
  ============================================================================*/

async function loadAllData() {
    console.log('📦 Loading initial data...');
    try {
        await Promise.all([
            loadEmployees(),
            loadStores(),
            loadProducts()
        ]);
        updateStats();
    } catch (error) {
        console.error('Error loading data:', error);
        showNotification('Failed to load data', 'danger');
    }
}

async function loadEmployees() {
    try {
        const response = await fetch('/api/employees');
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const data = await response.json();
        app.data.employees = data;
        renderEmployeesTable();
    } catch (error) {
        console.error('Error loading employees:', error);
    }
}

async function loadStores() {
    try {
        const response = await fetch('/api/stores');
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const data = await response.json();
        app.data.stores = data;
        renderStoresTable();
    } catch (error) {
        console.error('Error loading stores:', error);
    }
}

async function loadProducts() {
    try {
        const response = await fetch('/api/products');
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const data = await response.json();
        app.data.products = data;
        renderProductsTable();
    } catch (error) {
        console.error('Error loading products:', error);
    }
}

async function loadInventory() {
    try {
        const response = await fetch('/api/inventory');
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const data = await response.json();
        app.data.inventory = data;
        renderInventoryTable();
    } catch (error) {
        console.error('Error loading inventory:', error);
    }
}

/*============================================================================
  TABLE RENDERING
  ============================================================================*/

function renderEmployeesTable() {
    const tbody = document.getElementById('employees-tbody');
    
    if (app.data.employees.length === 0) {
        tbody.innerHTML = '<tr><td colspan="5" class="no-data">No employees found</td></tr>';
        return;
    }
    
    tbody.innerHTML = app.data.employees.map(emp => `
        <tr>
            <td>
                <strong>${emp.name || emp.id}</strong>
            </td>
            <td>${emp.email || '-'}</td>
            <td>${emp.storeId || '-'}</td>
            <td>${emp.skills || '-'}</td>
            <td>
                <div class="action-buttons">
                    <button class="btn btn-secondary" onclick="editEmployee('${emp.id}')">
                        <i class="fas fa-edit"></i>
                    </button>
                    <button class="btn btn-danger" onclick="deleteEmployee('${emp.id}')">
                        <i class="fas fa-trash"></i>
                    </button>
                </div>
            </td>
        </tr>
    `).join('');
}

function renderStoresTable() {
    const tbody = document.getElementById('stores-tbody');
    
    if (app.data.stores.length === 0) {
        tbody.innerHTML = '<tr><td colspan="5" class="no-data">No stores found</td></tr>';
        return;
    }
    
    tbody.innerHTML = app.data.stores.map(store => `
        <tr>
            <td>
                <strong>${store.name || store.id}</strong>
            </td>
            <td>${store.countryCode || '-'}</td>
            <td>${store.address || '-'}</td>
            <td>
                <span class="badge badge-info">${store.temperature || '-'} °C</span>
            </td>
            <td>
                <div class="action-buttons">
                    <button class="btn btn-secondary" onclick="viewStore3D('${store.id}')">
                        <i class="fas fa-cube"></i>
                    </button>
                    <button class="btn btn-danger" onclick="deleteStore('${store.id}')">
                        <i class="fas fa-trash"></i>
                    </button>
                </div>
            </td>
        </tr>
    `).join('');
}

function renderProductsTable() {
    const tbody = document.getElementById('products-tbody');
    
    if (app.data.products.length === 0) {
        tbody.innerHTML = '<tr><td colspan="5" class="no-data">No products found</td></tr>';
        return;
    }
    
    tbody.innerHTML = app.data.products.map(product => `
        <tr>
            <td>
                <strong>${product.name || product.id}</strong>
            </td>
            <td>$${(product.price || 0).toFixed(2)}</td>
            <td>${product.size || '-'}</td>
            <td>
                <span class="badge" style="background-color: ${product.color || '#ccc'}; color: white;">
                    ${product.color || 'N/A'}
                </span>
            </td>
            <td>
                <div class="action-buttons">
                    <button class="btn btn-secondary" onclick="editProduct('${product.id}')">
                        <i class="fas fa-edit"></i>
                    </button>
                    <button class="btn btn-danger" onclick="deleteProduct('${product.id}')">
                        <i class="fas fa-trash"></i>
                    </button>
                </div>
            </td>
        </tr>
    `).join('');
}

function renderInventoryTable() {
    const tbody = document.getElementById('inventory-tbody');
    
    if (app.data.inventory.length === 0) {
        tbody.innerHTML = '<tr><td colspan="6" class="no-data">No inventory items found</td></tr>';
        return;
    }
    
    tbody.innerHTML = app.data.inventory.map(item => {
        const isLowStock = item.stockCount <= 10;
        const statusBadge = isLowStock 
            ? '<span class="badge badge-warning">Low Stock</span>'
            : '<span class="badge badge-success">In Stock</span>';
        
        return `
            <tr>
                <td>${item.productId || '-'}</td>
                <td>${item.storeId || '-'}</td>
                <td>${item.shelfId || '-'}</td>
                <td>${item.stockCount || 0}</td>
                <td>${statusBadge}</td>
                <td>
                    <div class="action-buttons">
                        <button class="btn btn-secondary" onclick="editInventory('${item.id}')">
                            <i class="fas fa-edit"></i>
                        </button>
                        <button class="btn btn-danger" onclick="deleteInventory('${item.id}')">
                            <i class="fas fa-trash"></i>
                        </button>
                    </div>
                </td>
            </tr>
        `;
    }).join('');
}

function updateStats() {
    document.getElementById('stat-stores').textContent = app.data.stores.length;
    document.getElementById('stat-employees').textContent = app.data.employees.length;
    document.getElementById('stat-products').textContent = app.data.products.length;
}

/*============================================================================
  FORMS
  ============================================================================*/

function showEmployeeForm(employeeId = null) {
    const modalTitle = document.getElementById('modal-title');
    const modalBody = document.getElementById('modal-body');
    
    modalTitle.textContent = employeeId ? 'Edit Employee' : 'Add Employee';
    
    modalBody.innerHTML = `
        <form id="employee-form">
            <div class="form-group">
                <label for="emp-name">Name</label>
                <input type="text" id="emp-name" required>
            </div>
            <div class="form-group">
                <label for="emp-email">Email</label>
                <input type="email" id="emp-email" required>
            </div>
            <div class="form-group">
                <label for="emp-username">Username</label>
                <input type="text" id="emp-username" required>
            </div>
            <div class="form-group">
                <label for="emp-password">Password</label>
                <input type="password" id="emp-password" required>
            </div>
            <div class="form-group">
                <label for="emp-date">Date of Contract</label>
                <input type="date" id="emp-date" required>
            </div>
            <div class="form-group">
                <label for="emp-skills">Skills</label>
                <select id="emp-skills" required>
                    <option value="">Select a skill</option>
                    <option value="MachineryDriving">Machinery Driving</option>
                    <option value="WritingReports">Writing Reports</option>
                    <option value="CustomerRelationships">Customer Relationships</option>
                </select>
            </div>
            <div class="form-group">
                <label for="emp-store">Store</label>
                <select id="emp-store" required>
                    <option value="">Select a store</option>
                    ${app.data.stores.map(s => `<option value="${s.id}">${s.name}</option>`).join('')}
                </select>
            </div>
        </form>
    `;
    
    openModal();
    
    document.getElementById('btn-modal-save').onclick = async () => {
        const formData = {
            name: document.getElementById('emp-name').value,
            email: document.getElementById('emp-email').value,
            username: document.getElementById('emp-username').value,
            password: document.getElementById('emp-password').value,
            dateOfContract: document.getElementById('emp-date').value,
            skills: document.getElementById('emp-skills').value,
            storeId: document.getElementById('emp-store').value
        };
        
        if (validateForm(formData)) {
            await saveEmployee(formData, employeeId);
        }
    };
}

function showStoreForm(storeId = null) {
    const modalTitle = document.getElementById('modal-title');
    const modalBody = document.getElementById('modal-body');
    
    modalTitle.textContent = storeId ? 'Edit Store' : 'Add Store';
    
    modalBody.innerHTML = `
        <form id="store-form">
            <div class="form-group">
                <label for="store-name">Name</label>
                <input type="text" id="store-name" required>
            </div>
            <div class="form-group">
                <label for="store-url">URL</label>
                <input type="url" id="store-url" required>
            </div>
            <div class="form-group">
                <label for="store-phone">Telephone</label>
                <input type="tel" id="store-phone" required>
            </div>
            <div class="form-group">
                <label for="store-country">Country Code</label>
                <input type="text" id="store-country" placeholder="ES, US, etc." required maxlength="2">
            </div>
            <div class="form-group">
                <label for="store-capacity">Capacity (m²)</label>
                <input type="number" id="store-capacity" min="1" required>
            </div>
            <div class="form-group">
                <label for="store-description">Description</label>
                <textarea id="store-description"></textarea>
            </div>
            <div class="form-group">
                <label for="store-lat">Latitude</label>
                <input type="number" id="store-lat" step="0.0001" min="-90" max="90" required>
            </div>
            <div class="form-group">
                <label for="store-lon">Longitude</label>
                <input type="number" id="store-lon" step="0.0001" min="-180" max="180" required>
            </div>
        </form>
    `;
    
    openModal();
    
    document.getElementById('btn-modal-save').onclick = async () => {
        const formData = {
            name: document.getElementById('store-name').value,
            url: document.getElementById('store-url').value,
            telephone: document.getElementById('store-phone').value,
            countryCode: document.getElementById('store-country').value,
            capacity: parseFloat(document.getElementById('store-capacity').value),
            description: document.getElementById('store-description').value,
            latitude: parseFloat(document.getElementById('store-lat').value),
            longitude: parseFloat(document.getElementById('store-lon').value)
        };
        
        if (validateForm(formData)) {
            await saveStore(formData, storeId);
        }
    };
}

function showProductForm(productId = null) {
    const modalTitle = document.getElementById('modal-title');
    const modalBody = document.getElementById('modal-body');
    
    modalTitle.textContent = productId ? 'Edit Product' : 'Add Product';
    
    modalBody.innerHTML = `
        <form id="product-form">
            <div class="form-group">
                <label for="prod-name">Name</label>
                <input type="text" id="prod-name" required>
            </div>
            <div class="form-group">
                <label for="prod-price">Price ($)</label>
                <input type="number" id="prod-price" step="0.01" min="0.01" required>
            </div>
            <div class="form-group">
                <label for="prod-size">Size</label>
                <input type="text" id="prod-size" placeholder="e.g., Large, Medium, Small" required>
            </div>
            <div class="form-group">
                <label for="prod-color">Color (Hex)</label>
                <input type="color" id="prod-color" required>
            </div>
        </form>
    `;
    
    openModal();
    
    document.getElementById('btn-modal-save').onclick = async () => {
        const formData = {
            name: document.getElementById('prod-name').value,
            price: parseFloat(document.getElementById('prod-price').value),
            size: document.getElementById('prod-size').value,
            color: document.getElementById('prod-color').value
        };
        
        if (validateForm(formData)) {
            await saveProduct(formData, productId);
        }
    };
}

/*============================================================================
  CRUD OPERATIONS
  ============================================================================*/

async function saveEmployee(data, employeeId = null) {
    try {
        const response = await fetch('/api/employees', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        
        showNotification('Employee saved successfully!', 'success');
        closeModal();
        await loadEmployees();
    } catch (error) {
        console.error('Error saving employee:', error);
        showNotification('Failed to save employee', 'danger');
    }
}

async function saveStore(data, storeId = null) {
    try {
        const response = await fetch('/api/stores', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        
        showNotification('Store saved successfully!', 'success');
        closeModal();
        await loadStores();
    } catch (error) {
        console.error('Error saving store:', error);
        showNotification('Failed to save store', 'danger');
    }
}

async function saveProduct(data, productId = null) {
    try {
        const response = await fetch('/api/products', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        
        showNotification('Product saved successfully!', 'success');
        closeModal();
        await loadProducts();
    } catch (error) {
        console.error('Error saving product:', error);
        showNotification('Failed to save product', 'danger');
    }
}

async function deleteEmployee(employeeId) {
    if (!confirm('Are you sure you want to delete this employee?')) return;
    try {
        const response = await fetch(`/api/employees/${employeeId}`, { method: 'DELETE' });
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        showNotification('Employee deleted!', 'success');
        await loadEmployees();
    } catch (error) {
        showNotification('Failed to delete employee', 'danger');
    }
}

async function deleteStore(storeId) {
    if (!confirm('Are you sure you want to delete this store?')) return;
    try {
        const response = await fetch(`/api/stores/${storeId}`, { method: 'DELETE' });
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        showNotification('Store deleted!', 'success');
        await loadStores();
    } catch (error) {
        showNotification('Failed to delete store', 'danger');
    }
}

async function deleteProduct(productId) {
    if (!confirm('Are you sure you want to delete this product?')) return;
    try {
        const response = await fetch(`/api/products/${productId}`, { method: 'DELETE' });
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        showNotification('Product deleted!', 'success');
        await loadProducts();
    } catch (error) {
        showNotification('Failed to delete product', 'danger');
    }
}

/*============================================================================
  MODAL MANAGEMENT
  ============================================================================*/

function openModal() {
    document.getElementById('modal-form').classList.add('active');
    document.getElementById('modal-backdrop').classList.add('active');
}

function closeModal() {
    document.getElementById('modal-form').classList.remove('active');
    document.getElementById('modal-backdrop').classList.remove('active');
}

/*============================================================================
  NOTIFICATIONS
  ============================================================================*/

function showNotification(message, type = 'info') {
    const container = document.getElementById('notifications-container');
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.innerHTML = `
        <strong>${message}</strong>
    `;
    
    container.appendChild(notification);
    
    setTimeout(() => {
        notification.classList.add('removing');
        setTimeout(() => notification.remove(), 300);
    }, 5000);
}

/*============================================================================
  UTILITIES
  ============================================================================*/

function validateForm(formData) {
    for (const [key, value] of Object.entries(formData)) {
        if (value === '' || value === null || value === undefined) {
            showNotification(`Missing required field: ${key}`, 'warning');
            return false;
        }
    }
    return true;
}

function editEmployee(id) {
    console.log('Edit employee:', id);
    // TODO: Implement edit
}

function editProduct(id) {
    console.log('Edit product:', id);
    // TODO: Implement edit
}

function editInventory(id) {
    console.log('Edit inventory:', id);
    // TODO: Implement edit
}

function deleteInventory(id) {
    console.log('Delete inventory:', id);
    // TODO: Implement delete
}

function viewStore3D(storeId) {
    console.log('View 3D store:', storeId);
    showNotification('3D visualization coming soon!', 'info');
}

function updateUILanguage() {
    // TODO: Implement i18n updates
    console.log('Language changed to:', app.currentLang);
}

console.log('✅ Main.js loaded successfully');
