const { test, expect } = require('@playwright/test');

test('Flappy Bird Game loads and starts', async ({ page }) => {
  // Go to the local server
  await page.goto('http://localhost:3000');

  // Check if the canvas exists
  const canvas = page.locator('#gameCanvas');
  await expect(canvas).toBeVisible();

  // Check if the initial message is correct
  const message = page.locator('#message');
  await expect(message).toHaveText('Press Space or Click to Start');

  // Take a screenshot of the initial state
  await page.screenshot({ path: 'tests/initial_state.png' });

  // Click on the canvas to start the game
  await canvas.click();

  // Wait a bit for the game to start and the bird to move
  await page.waitForTimeout(1000);

  // Check if the message is hidden
  await expect(message).toHaveClass(/hidden/);

  // Take a screenshot of the playing state
  await page.screenshot({ path: 'tests/playing_state.png' });
});
