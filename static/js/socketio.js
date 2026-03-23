/*============================================================================
  Socket.IO Client - Real-time Communication
  ============================================================================*/

const socket = io();

// Socket connection events
socket.on('connect', () => {
    console.log('✅ Connected to server');
    showNotification('Connected to server', 'success');
});

socket.on('disconnect', () => {
    console.log('❌ Disconnected from server');
    showNotification('Disconnected from server', 'warning');
});

socket.on('connect_error', (error) => {
    console.error('Connection error:', error);
    showNotification('Connection error', 'danger');
});

// Entity events
socket.on('entity_created', (data) => {
    console.log('📝 Entity created:', data);
    showNotification(`${data.type} created successfully`, 'success');
    
    // Reload relevant data
    switch(data.type) {
        case 'Employee': loadEmployees(); break;
        case 'Store': loadStores(); break;
        case 'Product': loadProducts(); break;
        case 'Shelf': break;
        case 'InventoryItem': loadInventory(); break;
    }
});

socket.on('entity_updated', (data) => {
    console.log('✏️  Entity updated:', data);
    showNotification(`${data.type} updated`, 'info');
    
    // Reload relevant data
    switch(data.type) {
        case 'Employee': loadEmployees(); break;
        case 'Store': loadStores(); break;
        case 'Product': loadProducts(); break;
        case 'InventoryItem': loadInventory(); break;
    }
});

socket.on('entity_deleted', (data) => {
    console.log('🗑️  Entity deleted:', data);
    showNotification(`${data.type} deleted`, 'info');
    
    // Reload relevant data
    switch(data.type) {
        case 'Employee': loadEmployees(); break;
        case 'Store': loadStores(); break;
        case 'Product': loadProducts(); break;
        case 'InventoryItem': loadInventory(); break;
    }
});

// Price and stock events
socket.on('price_changed', (data) => {
    console.log('💰 Price changed:', data);
    showNotification(
        `Product price updated to $${data.newPrice}`,
        'warning'
    );
    loadProducts();
});

socket.on('low_stock', (data) => {
    console.log('⚠️  Low stock alert:', data);
    showNotification(
        `⚠️  Low stock alert: ${data.productId} (${data.stockCount} units remaining)`,
        'danger'
    );
});

// Generic notification
socket.on('notification', (data) => {
    console.log('ℹ️  Notification:', data);
    showNotification(data.message, data.type || 'info');
});

// Subscribe to store updates
function subscribeToStore(storeId) {
    socket.emit('subscribe_store', { store_id: storeId });
    console.log(`📡 Subscribed to store: ${storeId}`);
}

// Subscribe to product updates
function subscribeToProduct(productId) {
    socket.emit('subscribe_product', { product_id: productId });
    console.log(`📡 Subscribed to product: ${productId}`);
}

console.log('✅ Socket.IO client initialized');
