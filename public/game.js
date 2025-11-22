// Cat Hand Game - JavaScript WASM Loader

const CAT_FACES = ['😺', '😸', '😹', '😻', '🙀'];
const MOODS = [
  'Sleepy Cat 😴',
  'Curious Cat 🐱',
  'Happy Cat 😸',
  'Excited Cat 😻',
  'CRAZY CAT! 🙀'
];

let wasmInstance = null;

// DOM Elements
const gameEl = document.getElementById('game');
const loadingEl = document.getElementById('loading');
const pawBtn = document.getElementById('paw-btn');
const pawCountEl = document.getElementById('paw-count');
const totalPawsEl = document.getElementById('total-paws');
const catFaceEl = document.getElementById('cat-face');
const moodTextEl = document.getElementById('mood-text');
const resetBtn = document.getElementById('reset-btn');

// Load WebAssembly module
async function loadWasm() {
  try {
    const response = await fetch('game.wasm');
    const wasmBuffer = await response.arrayBuffer();
    const wasmModule = await WebAssembly.instantiate(wasmBuffer, {
      env: {
        abort: () => console.error('WASM abort called')
      }
    });

    wasmInstance = wasmModule.instance.exports;

    // Hide loading, show game
    loadingEl.style.display = 'none';
    gameEl.style.display = 'block';

    // Update initial state
    updateDisplay();

    console.log('WebAssembly loaded successfully!');
  } catch (error) {
    console.error('Failed to load WebAssembly:', error);
    loadingEl.innerHTML = 'Error loading game. Make sure to build the WASM first! 😿';
  }
}

// Update the display based on WASM state
function updateDisplay() {
  if (!wasmInstance) return;

  const pawCount = wasmInstance.getPawCount();
  const totalPaws = wasmInstance.getTotalPaws();
  const happiness = wasmInstance.getCatHappiness();

  pawCountEl.textContent = pawCount;
  totalPawsEl.textContent = totalPaws;
  catFaceEl.textContent = CAT_FACES[happiness - 1] || CAT_FACES[0];
  moodTextEl.textContent = MOODS[happiness - 1] || MOODS[0];
}

// Create floating paw animation
function createFloatingPaw(x, y) {
  const paw = document.createElement('div');
  paw.className = 'floating-paw';
  paw.textContent = '🐾';
  paw.style.left = `${x}px`;
  paw.style.top = `${y}px`;
  document.body.appendChild(paw);

  // Remove after animation
  setTimeout(() => paw.remove(), 1000);
}

// Handle paw button click
function onPawPress(event) {
  if (!wasmInstance) return;

  // Call WASM function
  wasmInstance.pawPress();

  // Update display
  updateDisplay();

  // Bounce animation
  catFaceEl.classList.remove('bounce');
  void catFaceEl.offsetWidth; // Trigger reflow
  catFaceEl.classList.add('bounce');

  // Create floating paw at random position near click
  const rect = pawBtn.getBoundingClientRect();
  const offset = wasmInstance.getRandomOffset();
  createFloatingPaw(
    rect.left + rect.width / 2 + offset,
    rect.top + offset
  );
}

// Handle reset button
function onReset() {
  if (!wasmInstance) return;

  wasmInstance.resetPaws();
  updateDisplay();
}

// Event listeners
pawBtn.addEventListener('click', onPawPress);
resetBtn.addEventListener('click', onReset);

// Keyboard support (spacebar)
document.addEventListener('keydown', (e) => {
  if (e.code === 'Space') {
    e.preventDefault();
    onPawPress({ clientX: window.innerWidth / 2, clientY: window.innerHeight / 2 });
  }
});

// Load the game
loadWasm();
