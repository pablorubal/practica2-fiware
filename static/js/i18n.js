/*============================================================================
  Internationalization (i18n) - Language Support
  ============================================================================*/

const i18n = {
    en: {
        home: 'Home',
        employees: 'Employees',
        stores: 'Stores',
        products: 'Products',
        inventory: 'Inventory',
        addEmployee: 'Add Employee',
        addStore: 'Add Store',
        addProduct: 'Add Product',
        edit: 'Edit',
        delete: 'Delete',
        save: 'Save',
        cancel: 'Cancel',
        name: 'Name',
        email: 'Email',
        username: 'Username',
        password: 'Password',
        store: 'Store',
        price: 'Price',
        color: 'Color',
        size: 'Size',
        skills: 'Skills',
        actions: 'Actions',
        noData: 'No data found',
        loading: 'Loading...',
        success: 'Success',
        error: 'Error',
        warning: 'Warning'
    },
    es: {
        home: 'Inicio',
        employees: 'Empleados',
        stores: 'Tiendas',
        products: 'Productos',
        inventory: 'Inventario',
        addEmployee: 'Agregar Empleado',
        addStore: 'Agregar Tienda',
        addProduct: 'Agregar Producto',
        edit: 'Editar',
        delete: 'Eliminar',
        save: 'Guardar',
        cancel: 'Cancelar',
        name: 'Nombre',
        email: 'Correo',
        username: 'Usuario',
        password: 'Contraseña',
        store: 'Tienda',
        price: 'Precio',
        color: 'Color',
        size: 'Tamaño',
        skills: 'Habilidades',
        actions: 'Acciones',
        noData: 'Sin datos',
        loading: 'Cargando...',
        success: 'Éxito',
        error: 'Error',
        warning: 'Advertencia'
    }
};

function t(key) {
    const lang = app.currentLang || 'en';
    return i18n[lang]?.[key] || i18n['en'][key] || key;
}

function updateUILanguage() {
    // Update all data-i18n elements
    document.querySelectorAll('[data-i18n]').forEach(el => {
        const key = el.dataset.i18n;
        el.textContent = t(key);
    });
    
    // Update input placeholders
    document.querySelectorAll('[data-i18n-placeholder]').forEach(el => {
        const key = el.dataset.i18nPlaceholder;
        el.placeholder = t(key);
    });
    
    // Update button text
    document.querySelectorAll('[data-i18n-title]').forEach(el => {
        const key = el.dataset.i18nTitle;
        el.title = t(key);
    });
}

console.log('✅ i18n module loaded');
