import { test, expect } from '../fixtures';

test.describe('Carrito', () => {
  test('TC-101 agregar un producto actualiza contador y botón', async ({ loggedInPage }) => {
    await loggedInPage.addToCart(0);
    await expect(loggedInPage.cartBadge).toHaveText('1');
    await loggedInPage.expectRemoveVisible(0);
  });

  test('TC-102 agregar varios productos', async ({ loggedInPage }) => {
    await loggedInPage.addToCart(0);
    await loggedInPage.addToCart(1);
    await loggedInPage.addToCart(2);
    await expect(loggedInPage.cartBadge).toHaveText('3');
  });

  test('TC-103 quitar producto desde el listado', async ({ loggedInPage }) => {
    await loggedInPage.addToCart(0);
    await loggedInPage.removeFromCart(0);
    await expect(loggedInPage.cartBadge).toHaveCount(0);
  });

  test('TC-104 el carrito muestra los productos agregados', async ({ loggedInPage, cartPage }) => {
    const first = await loggedInPage.itemName(0);
    const second = await loggedInPage.itemName(1);
    await loggedInPage.addToCart(0);
    await loggedInPage.addToCart(1);
    await loggedInPage.openCart();
    await cartPage.expectLoaded();
    expect(await cartPage.itemNames()).toEqual([first, second]);
  });

  test('TC-105 quitar producto desde el carrito', async ({ loggedInPage, cartPage }) => {
    await loggedInPage.addToCart(0);
    await loggedInPage.openCart();
    await cartPage.removeItem(0);
    await expect(cartPage.items).toHaveCount(0);
  });

  test('TC-107 ordenar por precio ascendente', async ({ loggedInPage }) => {
    await loggedInPage.sortBy('lohi');
    const prices = await loggedInPage.prices();
    expect(prices).toEqual([...prices].sort((a, b) => a - b));
  });
});
