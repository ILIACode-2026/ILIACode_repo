import { expect, test } from "@playwright/test";
test("review a streamed correction, inspect reports and manage isolated sessions", async ({
  page,
}) => {
  test.setTimeout(90000);
  const errors: string[] = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await page.goto("/");
  await expect(
    page.getByRole("heading", { name: "What are we building?" }),
  ).toBeVisible();
  await page.getByRole("button", { name: "Review a correction" }).click();
  await page.getByRole("button", { name: "Send message" }).click();
  await page.getByRole("button", { name: "tickets/validation.py:1-3" }).click();
  await expect(page.locator(".monaco-editor").first()).toBeVisible();
  await page.getByRole("button", { name: "Run pytest" }).click();
  await expect(page.locator(".output")).toContainText("FAILED");
  await page.getByRole("button", { name: "Chat", exact: true }).click();
  await page
    .getByRole("button", { name: "Review correction", exact: true })
    .click();
  await expect(page.locator(".monaco-diff-editor")).toBeVisible();
  page.once("dialog", (d) => d.accept());
  await page.getByRole("button", { name: "Apply correction" }).click();
  await expect(page.locator(".output")).toContainText("Correction applied");
  await page.getByRole("button", { name: "Run pytest" }).click();
  await expect(page.locator(".output")).toContainText("PASSED");
  await page.getByRole("button", { name: "Evaluation", exact: true }).click();
  await page.getByText("Evaluation tickets · 48").click();
  await expect(page.getByText("#48 · Fail")).toBeVisible();
  await page.getByRole("button", { name: "Security", exact: true }).click();
  await page.getByLabel("Scenario", { exact: true }).selectOption("restricted");
  await page.getByLabel("Demonstration role").selectOption("stagiaire");
  await page.getByRole("button", { name: "Run security test" }).click();
  await expect(page.getByRole("status")).toContainText("BLOCKED");
  await page.getByRole("button", { name: "Chat", exact: true }).click();
  await page.getByRole("button", { name: "Refresh", exact: true }).click();
  await page.getByRole("button", { name: "Reset", exact: true }).click();
  await expect(page.getByText("No summary yet.")).toBeVisible();
  page.once("dialog", (d) => d.accept("Zero validation"));
  await page.getByRole("button", { name: "Rename", exact: true }).click();
  await expect(
    page.getByRole("button", { name: "Zero validation" }),
  ).toBeVisible();
  await page
    .getByRole("button", { name: "New conversation", exact: true })
    .first()
    .click();
  await expect(
    page.getByRole("heading", { name: "What are we building?" }),
  ).toBeVisible();
  await page.getByRole("button", { name: "Zero validation" }).click();
  await expect(
    page.getByRole("button", { name: "Review correction", exact: true }),
  ).toBeVisible();
  await page.getByLabel("Workspace role").selectOption("stagiaire");
  await expect(
    page.getByRole("heading", { name: "What are we building?" }),
  ).toBeVisible();
  await expect(
    page.getByRole("button", { name: "Zero validation" }),
  ).toHaveCount(0);
  page.once("dialog", (d) => d.accept());
  await page.getByRole("button", { name: "Delete", exact: true }).click();
  await expect(
    page.getByRole("heading", { name: "What are we building?" }),
  ).toBeVisible();
  expect(errors).toEqual([]);
});
test("interrupted streams are recoverable", async ({ page }) => {
  await page.goto("/");
  await page
    .getByRole("textbox", { name: "Message" })
    .fill("Explain the source");
  await page.route("**/api/chat/stream*", (r) =>
    r.fulfill({
      contentType: "text/event-stream",
      body: "event: delta\ndata: 42\n\n",
    }),
  );
  await page.getByRole("button", { name: "Send message" }).click();
  await expect(page.locator(".compose").getByRole("alert")).toContainText(
    "Invalid stream event",
  );
  await page.unroute("**/api/chat/stream*");
  await page.getByRole("button", { name: "Send message" }).click();
  await expect(
    page.getByRole("button", { name: "Retry response" }),
  ).toBeVisible();
});

test("stop a generation and resume on a phone-sized workspace", async ({
  page,
}) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto("/");
  await page
    .getByRole("textbox", { name: "Message" })
    .fill("Corrige la validation");
  await page.getByLabel("Language").selectOption("fr");
  await page.getByRole("button", { name: "Send message" }).click();
  await page.getByRole("button", { name: "Stop generation" }).click();
  await expect(page.locator(".compose")).toContainText("Generation stopped.");
  await page.getByRole("button", { name: "Send message" }).click();
  await expect(page.locator("article")).toContainText("Zéro est valide");
  await expect(
    page.getByRole("button", { name: "Retry response" }),
  ).toBeVisible();
  await page.getByRole("button", { name: "Toggle navigation" }).click();
  await page.getByRole("button", { name: "Repository", exact: true }).click();
  await expect(page.locator(".monaco-editor").first()).toBeVisible();
});

test("settings connectivity check, saved conversations, and sidebar collapse", async ({
  page,
}) => {
  const errors: string[] = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await page.goto("/");
  await page.getByRole("button", { name: "Review a correction" }).click();
  await page.getByRole("button", { name: "Send message" }).click();
  await expect(
    page.getByRole("button", { name: "Mark response helpful" }),
  ).toBeVisible();
  await page.getByRole("button", { name: "Mark response helpful" }).click();
  await page.getByRole("button", { name: "Save conversation" }).click();
  await page.getByRole("tab", { name: "Saved" }).click();
  await expect(
    page.locator(".history-row .hist-btn").first(),
  ).toBeVisible();
  await page.getByRole("button", { name: "Collapse sidebar" }).click();
  await expect(
    page.getByRole("button", { name: "Expand sidebar" }),
  ).toBeVisible();
  await page.getByRole("button", { name: "Settings", exact: true }).click();
  await expect(
    page.getByRole("heading", { name: "Settings" }),
  ).toBeVisible();
  await page
    .getByRole("button", { name: "Test provider connectivity" })
    .click();
  await expect(page.getByText("Connected")).toBeVisible();
  expect(errors).toEqual([]);
});

test("delete all workspace data and clear saved conversation pins", async ({
  page,
}) => {
  await page.goto("/");
  await page.evaluate(() =>
    localStorage.setItem("iliacode.saved.dev", '["old-session"]'),
  );
  await page.getByRole("button", { name: "Settings", exact: true }).click();
  page.once("dialog", (dialog) => dialog.accept());
  await page
    .getByRole("button", { name: "Delete all workspace data" })
    .click();
  await expect(
    page.getByRole("heading", { name: "What are we building?" }),
  ).toBeVisible();
  expect(
    await page.evaluate(() => localStorage.getItem("iliacode.saved.dev")),
  ).toBeNull();
});
