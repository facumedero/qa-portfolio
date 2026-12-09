import { test, expect, USERS } from '../fixtures';

test.describe('Login', () => {
  test.beforeEach(async ({ loginPage }) => {
    await loginPage.goto();
  });

  test('TC-001 login exitoso con usuario válido', async ({ loginPage, inventoryPage }) => {
    await loginPage.login(USERS.standard.user, USERS.standard.pass);
    await inventoryPage.expectLoaded();
  });

  test('TC-002 contraseña incorrecta muestra error', async ({ loginPage }) => {
    await loginPage.login(USERS.standard.user, 'wrong_pass');
    await loginPage.expectError('Username and password do not match any user in this service');
  });

  test('TC-003 usuario bloqueado no puede ingresar', async ({ loginPage }) => {
    await loginPage.login(USERS.locked.user, USERS.locked.pass);
    await loginPage.expectError('Sorry, this user has been locked out.');
  });

  test('TC-004 campos vacíos piden usuario', async ({ loginPage }) => {
    await loginPage.loginButton.click();
    await loginPage.expectError('Username is required');
  });

  test('TC-005 sin contraseña pide contraseña', async ({ loginPage }) => {
    await loginPage.username.fill(USERS.standard.user);
    await loginPage.loginButton.click();
    await loginPage.expectError('Password is required');
  });

  test('TC-006 no se puede acceder al inventario sin sesión', async ({ page, loginPage }) => {
    await page.goto('/inventory.html');
    await loginPage.expectError(/You can only access '\/inventory\.html' when you are logged in/);
  });

  test('TC-007 logout vuelve al login', async ({ loginPage, inventoryPage, page }) => {
    await loginPage.login(USERS.standard.user, USERS.standard.pass);
    await inventoryPage.expectLoaded();
    await inventoryPage.logout();
    await expect(page).toHaveURL('/');
    await expect(loginPage.loginButton).toBeVisible();
  });
});
