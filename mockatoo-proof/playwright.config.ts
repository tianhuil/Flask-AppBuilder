import { defineConfig } from "@playwright/test";

export default defineConfig({
  testDir: "./tests",
  use: { baseURL: "http://127.0.0.1:5000" },
  webServer: {
    command: "APP_ENV=test flask --app app run --host 127.0.0.1 --port 5000",
    cwd: ".",
    url: "http://127.0.0.1:5000",
    reuseExistingServer: !process.env.CI,
  },
});
