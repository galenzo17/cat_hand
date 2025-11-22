// Cat Hand Game - WebAssembly Logic
// This module handles the game state and scoring

// Game state
let pawCount: i32 = 0;
let totalPaws: i32 = 0;

// Get current paw count
export function getPawCount(): i32 {
  return pawCount;
}

// Get total paws ever pressed
export function getTotalPaws(): i32 {
  return totalPaws;
}

// Called when cat paw button is pressed
export function pawPress(): i32 {
  pawCount += 1;
  totalPaws += 1;
  return pawCount;
}

// Reset the current paw count (but keep total)
export function resetPaws(): void {
  pawCount = 0;
}

// Calculate a "cat happiness" score based on paws
export function getCatHappiness(): i32 {
  if (pawCount < 5) return 1;      // Sleepy cat
  if (pawCount < 15) return 2;     // Curious cat
  if (pawCount < 30) return 3;     // Happy cat
  if (pawCount < 50) return 4;     // Excited cat
  return 5;                         // Crazy cat!
}

// Get a random paw position (for animation variety)
export function getRandomOffset(): i32 {
  // Simple pseudo-random based on total paws
  return (totalPaws * 7 + pawCount * 13) % 20 - 10;
}
