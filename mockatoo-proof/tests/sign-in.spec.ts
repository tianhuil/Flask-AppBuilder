import { expect, Page, test } from "@playwright/test";

async function startOAuth(page: Page) {
  await page.goto("/login/github");
}

test("GitHub sign-in reaches Mockatoo", async ({ page }) => {
  await startOAuth(page);
  await expect(page).toHaveURL(/app\.mockatoo\.globalunderdog\.com/);
  await expect(page.locator("#email")).toBeVisible();
});

test("GitHub sign-in completes through Mockatoo", async ({ page }) => {
  const { MOCKATOO_TEST_EMAIL: email, MOCKATOO_TEST_PASSWORD: password } = process.env;
  test.skip(!email || !password, "Mockatoo test credentials are not configured");

  await startOAuth(page);
  await page.locator("#email").fill(email!);
  await page.locator("#password").fill(password!);
  await page.getByRole("button", { name: "Log in with password" }).click();
  await page.getByRole("button", { name: "Authorize" }).click();
  await expect(page).not.toHaveURL(/app\.mockatoo\.globalunderdog\.com/);
});
