/*============================================================================
  Leaflet Map Initialization
  ============================================================================*/

let map = null;
let markers = [];

function initializeMap() {
    // Only initialize if map container exists and not already initialized
    const mapContainer = document.getElementById('stores-map');
    if (!mapContainer || map) return;
    
    console.log('🗺️  Initializing Leaflet map...');
    
    // Create map centered on Spain
    map = L.map('stores-map').setView([40, -3], 5);
    
    // Add OpenStreetMap tiles
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '&copy; OpenStreetMap contributors',
        maxZoom: 19,
        minZoom: 2
    }).addTo(map);
    
    // Add markers for all stores
    addStoreMarkers();
    
    // Fit bounds to show all markers
    if (markers.length > 0) {
        const group = new L.featureGroup(markers);
        map.fitBounds(group.getBounds().pad(0.1));
    }
}

function addStoreMarkers() {
    // Clear existing markers
    markers.forEach(marker => marker.remove());
    markers = [];
    
    // Add marker for each store
    app.data.stores.forEach(store => {
        if (store.latitude && store.longitude) {
            const marker = L.marker([store.latitude, store.longitude], {
                title: store.name,
                riseOnHover: true
            });
            
            const popup = `
                <div style="min-width: 200px;">
                    <h3>${store.name}</h3>
                    <p><strong>Country:</strong> ${store.countryCode}</p>
                    <p><strong>Capacity:</strong> ${store.capacity} m²</p>
                    <p><strong>Description:</strong> ${store.description || 'N/A'}</p>
                    ${store.temperature ? `<p><strong>Temperature:</strong> ${store.temperature}°C</p>` : ''}
                    <button class="btn btn-primary btn-sm" onclick="viewStore3D('${store.id}')">
                        <i class="fas fa-cube"></i> View 3D Tour
                    </button>
                </div>
            `;
            
            marker.bindPopup(popup);
            marker.addTo(map);
            markers.push(marker);
        }
    });
    
    console.log(`📍 Added ${markers.length} store markers to map`);
}

function updateMapMarkers() {
    if (!map) return;
    addStoreMarkers();
    
    // Recenter map
    if (markers.length > 0) {
        const group = new L.featureGroup(markers);
        map.fitBounds(group.getBounds().pad(0.1));
    }
}

function setMapCenter(lat, lon, zoom = 12) {
    if (!map) return;
    map.setView([lat, lon], zoom);
}

function addMapMarker(lat, lon, title, description) {
    if (!map) return;
    
    const marker = L.marker([lat, lon]).addTo(map);
    if (title) {
        marker.bindPopup(`<strong>${title}</strong><br>${description || ''}`);
    }
    
    return marker;
}

console.log('✅ Leaflet map module loaded');
