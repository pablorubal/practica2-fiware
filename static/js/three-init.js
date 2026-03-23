/*============================================================================
  Three.js 3D Warehouse Visualization
  ============================================================================*/

let scene = null;
let camera = null;
let renderer = null;
let warehouse = null;

function initializeWarehouse3D() {
    console.log('🎬 Initializing Three.js 3D scene...');
    
    if (!scene) {
        // Setup scene
        scene = new THREE.Scene();
        scene.background = new THREE.Color(0x1e1e1e);
        scene.fog = new THREE.Fog(0x1e1e1e, 100, 1000);
        
        // Add lighting
        const ambientLight = new THREE.AmbientLight(0xffffff, 0.6);
        scene.add(ambientLight);
        
        const directionalLight = new THREE.DirectionalLight(0xffffff, 0.8);
        directionalLight.position.set(50, 50, 50);
        directionalLight.castShadow = true;
        directionalLight.shadow.mapSize.width = 2048;
        directionalLight.shadow.mapSize.height = 2048;
        scene.add(directionalLight);
        
        // Add grid
        const gridHelper = new THREE.GridHelper(100, 20);
        scene.add(gridHelper);
        
        // Create warehouse structure
        createWarehouseStructure();
    }
    
    return scene;
}

function createWarehouseStructure() {
    console.log('🏭 Creating warehouse structure...');
    
    const group = new THREE.Group();
    group.name = 'Warehouse';
    
    // Floor
    const floorGeometry = new THREE.PlaneGeometry(100, 100);
    const floorMaterial = new THREE.MeshStandardMaterial({ color: 0x444444 });
    const floor = new THREE.Mesh(floorGeometry, floorMaterial);
    floor.rotation.x = -Math.PI / 2;
    floor.receiveShadow = true;
    group.add(floor);
    
    // Shelves (example: 4x4 grid of shelves)
    for (let i = 0; i < 4; i++) {
        for (let j = 0; j < 4; j++) {
            const shelf = createShelf(
                i * 25 - 37.5,
                0,
                j * 25 - 37.5,
                20,
                30,
                10
            );
            group.add(shelf);
        }
    }
    
    // Ceiling beams
    for (let i = 0; i < 5; i++) {
        const beam = createBeam(i * 25 - 50, 30, 0, 100, 2, 2);
        group.add(beam);
    }
    
    scene.add(group);
    warehouse = group;
}

function createShelf(x, y, z, width, height, depth) {
    const group = new THREE.Group();
    group.position.set(x, y, z);
    
    // Shelf structure
    const shelfMaterial = new THREE.MeshStandardMaterial({ color: 0x8B7355 });
    
    // Posts
    const postGeometry = new THREE.BoxGeometry(2, height, 2);
    const postPositions = [
        [-width/2 + 1, 0, -depth/2 + 1],
        [width/2 - 1, 0, -depth/2 + 1],
        [-width/2 + 1, 0, depth/2 - 1],
        [width/2 - 1, 0, depth/2 - 1]
    ];
    
    postPositions.forEach(pos => {
        const post = new THREE.Mesh(postGeometry, shelfMaterial);
        post.position.set(...pos);
        post.castShadow = true;
        post.receiveShadow = true;
        group.add(post);
    });
    
    // Shelves
    const shelfPlaneGeometry = new THREE.BoxGeometry(width - 4, 1, depth - 2);
    for (let i = 0; i < 3; i++) {
        const shelf = new THREE.Mesh(shelfPlaneGeometry, shelfMaterial);
        shelf.position.y = (i + 1) * (height / 4);
        shelf.castShadow = true;
        shelf.receiveShadow = true;
        group.add(shelf);
    }
    
    return group;
}

function createBeam(x, y, z, length, width, height) {
    const geometry = new THREE.BoxGeometry(length, height, width);
    const material = new THREE.MeshStandardMaterial({ color: 0x888888 });
    const beam = new THREE.Mesh(geometry, material);
    beam.position.set(x, y, z);
    beam.castShadow = true;
    beam.receiveShadow = true;
    return beam;
}

function initRenderer(containerId = 'warehouse-3d') {
    const container = document.getElementById(containerId);
    if (!container) return;
    
    const width = container.clientWidth;
    const height = container.clientHeight;
    
    // Camera
    camera = new THREE.PerspectiveCamera(75, width / height, 0.1, 1000);
    camera.position.set(50, 50, 50);
    camera.lookAt(0, 0, 0);
    
    // Renderer
    renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
    renderer.setSize(width, height);
    renderer.setPixelRatio(window.devicePixelRatio);
    renderer.shadowMap.enabled = true;
    container.appendChild(renderer.domElement);
    
    // Show scene
    initializeWarehouse3D();
    animate();
    
    console.log('✅ Three.js renderer initialized');
}

function animate() {
    if (!renderer) return;
    
    requestAnimationFrame(animate);
    
    // Rotate warehouse slightly for visual effect
    if (warehouse) {
        warehouse.rotation.y += 0.0005;
    }
    
    renderer.render(scene, camera);
}

function resizeRenderer() {
    if (!renderer || !camera) return;
    
    const container = renderer.domElement.parentElement;
    const width = container.clientWidth;
    const height = container.clientHeight;
    
    camera.aspect = width / height;
    camera.updateProjectionMatrix();
    renderer.setSize(width, height);
}

// Handle window resize
window.addEventListener('resize', resizeRenderer);

console.log('✅ Three.js module loaded');
