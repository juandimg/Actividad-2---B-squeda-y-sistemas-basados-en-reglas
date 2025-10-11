
document.addEventListener('DOMContentLoaded', () => {
    const mapContainer = document.querySelector('.map-container');
    if (!mapContainer) {
        // Esto es normal si no estás en la página principal (index)
        return; 
    }

    // Aseguramos que la variable global nodeData exista
    if (typeof nodeData === 'undefined') {
        console.error('Error: La variable nodeData no está definida. Asegúrate de que index.html la pase correctamente.');
        return;
    }

    // Coordenadas de ejemplo para los 50 nodos en el mapa (en porcentajes)
    // ESTAS SON LAS POSICIONES QUE DEBES AJUSTAR SEGÚN TU IMAGEN DEL MAPA
    const nodePositions = {
        'A': { x: 45, y: 55 }, 
        'B': { x: 50, y: 30 }, 
        'C': { x: 40, y: 50 }, 
        'D': { x: 60, y: 20 }, 
        'E': { x: 48, y: 58 }, 
        'F': { x: 42, y: 56 }, 
        'G': { x: 30, y: 35 }, 
        'H': { x: 20, y: 80 }, 
        'I': { x: 55, y: 90 }, 
        'J': { x: 35, y: 65 }, 
        'K': { x: 65, y: 25 },
        'L': { x: 52, y: 40 },
        'M': { x: 47, y: 45 },
        'N': { x: 40, y: 70 },
        'O': { x: 35, y: 75 },
        'P': { x: 55, y: 60 },
        'Q': { x: 60, y: 50 },
        'R': { x: 58, y: 35 },
        'S': { x: 70, y: 20 },
        'T': { x: 60, y: 85 },
        'U': { x: 15, y: 15 },
        'V': { x: 25, y: 70 },
        'W': { x: 10, y: 65 },
        'X': { x: 75, y: 10 },
        'Y': { x: 20, y: 95 },
        'Z': { x: 80, y: 90 },
        'AA': { x: 85, y: 95 },
        'AB': { x: 25, y: 90 },
        'AC': { x: 75, y: 80 },
        'AD': { x: 30, y: 75 },
        'AE': { x: 70, y: 25 },
        'AF': { x: 68, y: 28 },
        'AG': { x: 72, y: 15 },
        'AH': { x: 73, y: 16 },
        'AI': { x: 78, y: 85 },
        'AJ': { x: 38, y: 68 },
        'AK': { x: 40, y: 60 },
        'AL': { x: 62, y: 86 },
        'AM': { x: 74, y: 17 },
        'AN': { x: 41, y: 62 },
        'AO': { x: 12, y: 68 },
        'AP': { x: 11, y: 66 },
        'AQ': { x: 68, y: 30 },
        'AR': { x: 65, y: 22 },
        'AS': { x: 75, y: 20 },
        'AT': { x: 55, y: 28 },
        'AU': { x: 60, y: 32 },
        'AV': { x: 70, y: 35 },
        'AW': { x: 52, y: 48 },
        'AX': { x: 45, y: 40 },
        'AY': { x: 35, y: 80 },
        'AZ': { x: 65, y: 55 }
    };
    
    // Aquí usamos la variable global 'nodeData' que pasamos desde Flask.
    // Itera sobre todos los nodos definidos en 'data.py' para crearlos.
     // Itera sobre los nodos que realmente existen en el diccionario
    for (const [node, name] of Object.entries(nodeData)) {
        const pos = nodePositions[node];
        if (pos) {
            const point = document.createElement('div');
            point.classList.add('map-point');
            point.style.left = `${pos.x}%`;
            point.style.top = `${pos.y}%`;
            point.title = name;
            
            const label = document.createElement('span');
            label.textContent = node;
            label.classList.add('node-label');
            
            point.appendChild(label);
            mapContainer.appendChild(point);
        }
    }
});