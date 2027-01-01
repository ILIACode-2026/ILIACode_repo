import { expect, test, type Page } from "@playwright/test";

const jwtMode = process.env.NEXT_PUBLIC_B6_AUTH_MODE === "jwt";

type ObservedRequest = {
  path: string;
  method: string;
  authorization: string | undefined;
  cookie: string | undefined;
  requestedRole: string | null;
  status?: number;
  body: unknown;
};

async function mockJwtApi(page: Page) {
  let role: "dev" | "testeur" | "stagiaire" | "admin" | null = null;
  let forceUnauthorized = false;
  let forbidSecurity = false;
  const users = new Map<string, string>();
  const observed: ObservedRequest[] = [];

  await page.route("**/api/**", async (route) => {
    const request = route.request();
    const url = new URL(request.url());
    const path = url.pathname;
    const headers = await request.allHeaders();
    const body = request.postDataJSON() as
      | Record<string, unknown>
      | undefined;
    const observedRequest: ObservedRequest = {
      path,
      method: request.method(),
      authorization: headers.authorization,
      cookie: headers.cookie,
      requestedRole: url.searchParams.get("role"),
      body,
    };
    observed.push(observedRequest);

    const respond = (status: number, data: unknown) => {
      observedRequest.status = status;
      return route.fulfill({
        status,
        contentType: "application/json",
        body: JSON.stringify(data),
      });
    };

    if (path === "/api/identity")
      return respond(500, { detail: "JWT must not call identity" });

    if (path === "/api/login") {
      const username = String(body?.username ?? "");
      if (username === "unavailable")
        return respond(503, { detail: "JWT secret is not configured" });
      if (username === "new-stagiaire") {
        if (users.get(username) !== body?.password)
          return respond(401, { detail: "Invalid username or password" });
        role = "stagiaire";
      } else if (["admin", "stagiaire"].includes(username)) {
        role = username as "admin" | "stagiaire";
      } else {
        return respond(401, { detail: "Invalid username or password" });
      }
      return respond(200, {
        access_token: "mock-" + username,
        token_type: "bearer",
        username,
        role,
      });
    }

    if (!role) return respond(401, { detail: "JWT authentication required" });
    if (
      forceUnauthorized &&
      (path === "/api/sessions" || path === "/api/provider/check")
    ) {
      forceUnauthorized = false;
      return respond(401, { detail: "Token expired" });
    }
    if (headers.authorization !== `Bearer mock-${role === "admin" ? "admin" : role === "stagiaire" ? "new-stagiaire" : ""}` &&
        headers.authorization !== "Bearer mock-admin" &&
        headers.authorization !== "Bearer mock-stagiaire") {
      return respond(401, { detail: "Missing bearer token" });
    }
    if (path === "/api/status") {
      return respond(200, {
        mode: "mock",
        provider: "Local Mock Simulator",
        model: "mock-simulator",
        available_models: ["mock-simulator"],
        api_demo: {
          authorized: false,
          configured: false,
          key_configured: false,
          base_url: null,
          timeout_s: 60,
          max_tokens: 1024,
          free_text_opt_in: false,
        },
        prompts: { en: "", fr: "", darija: "", ar: "" },
        integrations: {},
      });
    }
    if (path === "/api/sessions" && request.method() === "GET")
      return respond(200, []);
    if (path === "/api/sessions" && request.method() === "POST")
      return respond(200, { id: "mock-session", title: "New conversation" });
    if (path === "/api/sessions/mock-session")
      return respond(200, {
        id: "mock-session",
        title: "New conversation",
        summary: "",
        turns: [],
      });
    if (path === "/api/metrics/security" && forbidSecurity) {
      forbidSecurity = false;
      return respond(403, { detail: "Role does not match the account" });
    }
    if (path === "/api/audit/logs") return respond(200, []);
    if (path === "/api/metrics/eval")
      return respond(200, {
        simulated: true,
        requests: 0,
        latency_ms: null,
        pass_at_1: null,
        intents: {},
        tickets: [],
        report: null,
      });
    if (path === "/api/metrics/security")
      return respond(200, {
        simulated: true,
        accepted: 0,
        blocked: 0,
        canary: null,
        choices: ["public", "restricted", "policy"],
        detector: "lexical",
        guard_report: null,
        scenarios: [],
        report: null,
      });
    if (path === "/api/auth/users" && role !== "admin")
      return respond(403, { detail: "Only an admin can create accounts" });
    if (path === "/api/auth/users" && request.method() === "POST") {
      const createBody = body as
        | { username?: string; password?: string; role?: string }
        | undefined;
      if (
        !createBody?.username ||
        !createBody.password ||
        !["stagiaire", "testeur", "dev", "admin"].includes(
          createBody.role ?? "",
        )
      ) {
        return respond(422, { detail: "Invalid account data" });
      }
      users.set(createBody.username, createBody.password);
      return respond(201, {
        username: createBody.username,
        role: createBody.role,
      });
    }
    return respond(200, {});
  });

  return {
    observed,
    setUnauthorized() {
      forceUnauthorized = true;
    },
    setSecurityForbidden() {
      forbidSecurity = true;
    },
  };
}

function assertCookieFreeBearerTraffic(requests: ObservedRequest[]) {
  expect(requests.some((request) => request.path === "/api/identity")).toBe(
    false,
  );
  expect(requests.every((request) => request.cookie === undefined)).toBe(true);
  for (const request of requests) {
    if (request.path !== "/api/login") {
      expect(request.authorization).toMatch(/^Bearer mock-/);
    } else {
      expect(request.authorization).toBeUndefined();
    }
  }
}

async function signIn(
  page: Page,
  username: string,
  password = "test-password",
) {
  await page.getByLabel("Username").fill(username);
  await page.getByLabel("Password").fill(password);
  await page.getByRole("button", { name: "Sign in" }).click();
  await expect(
    page.getByRole("heading", { name: "What are we building?" }),
  ).toBeVisible();
}

test("JWT stagiaire is server-bound, read-only, and receives an explicit 403", async ({
  page,
}) => {
  test.skip(!jwtMode, "Run with NEXT_PUBLIC_B6_AUTH_MODE=jwt");
  const mock = await mockJwtApi(page);
  await page.goto("/");
  await expect(page.getByRole("heading", { name: "Welcome back" })).toBeVisible();
  expect(mock.observed.some((request) => request.path === "/api/identity")).toBe(
    false,
  );

  await signIn(page, "stagiaire");
  await page.getByRole("button", { name: "Settings", exact: true }).click();
  await expect(page.getByLabel("Workspace role")).toHaveCount(0);
  await expect(page.getByText("Stagiaire", { exact: true }).first()).toBeVisible();
  await expect(page.getByRole("button", { name: "Users", exact: true })).toHaveCount(0);
  expect(
    mock.observed
      .map((request) => request.requestedRole)
      .filter((value): value is string => value !== null)
      .every((value) => value === "stagiaire"),
  ).toBe(true);
  const adminRouteStatus = await page.evaluate(async () => {
    const session = JSON.parse(
      sessionStorage.getItem("iliacode.jwt-session") || "{}",
    ) as { access_token?: string };
    const response = await fetch("/api/auth/users", {
      method: "POST",
      credentials: "omit",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${session.access_token}`,
      },
      body: JSON.stringify({
        username: "unauthorized",
        password: "not-created",
        role: "admin",
      }),
    });
    return response.status;
  });
  expect(adminRouteStatus).toBe(403);
  expect(
    mock.observed.find(
      (request) =>
        request.path === "/api/auth/users" && request.method === "POST",
    )?.status,
  ).toBe(403);

  mock.setSecurityForbidden();
  await page.getByRole("button", { name: "Security", exact: true }).click();
  await expect(page.getByRole("alert").filter({ hasText: "Access Denied" }).first()).toBeVisible();
  expect(
    mock.observed.filter((request) => request.path === "/api/login"),
  ).toHaveLength(1);
  assertCookieFreeBearerTraffic(mock.observed);
});

test("JWT admin creates an account and the assigned user can log in", async ({
  page,
}) => {
  test.skip(!jwtMode, "Run with NEXT_PUBLIC_B6_AUTH_MODE=jwt");
  const mock = await mockJwtApi(page);
  await page.goto("/");
  await signIn(page, "admin");
  await expect(page.getByRole("button", { name: "Users", exact: true })).toBeVisible();
  await page.getByRole("button", { name: "Users", exact: true }).click();
  await expect(page.getByRole("heading", { name: "Admin · Users" })).toBeVisible();
  await page.getByRole("button", { name: "Create user" }).click();
  await page.getByLabel("Username", { exact: true }).fill("new-stagiaire");
  await page.getByLabel("Password", { exact: true }).fill("new-user-password");
  await page.getByLabel("New user role").selectOption("stagiaire");
  await page.getByRole("button", { name: "Create user", exact: true }).last().click();
  await expect(page.getByText("new-stagiaire", { exact: true })).toBeVisible();

  const creation = mock.observed.find(
    (request) =>
      request.path === "/api/auth/users" && request.method === "POST",
  );
  expect(creation?.body).toEqual({
    username: "new-stagiaire",
    password: "new-user-password",
    role: "stagiaire",
  });
  expect(creation?.authorization).toBe("Bearer mock-admin");
  expect(creation?.status).toBe(201);

  await page.getByRole("button", { name: "Logout" }).click();
  await signIn(page, "new-stagiaire", "new-user-password");
  await page.getByRole("button", { name: "Settings", exact: true }).click();
  await expect(page.getByText("Stagiaire", { exact: true }).first()).toBeVisible();
  expect(
    mock.observed.some((request) => request.path === "/api/identity"),
  ).toBe(false);
  assertCookieFreeBearerTraffic(mock.observed);
});

test("JWT 401 clears the session and returns to Login", async ({ page }) => {
  test.skip(!jwtMode, "Run with NEXT_PUBLIC_B6_AUTH_MODE=jwt");
  const mock = await mockJwtApi(page);
  await page.goto("/");
  await signIn(page, "stagiaire");
  mock.setUnauthorized();
  await page.getByRole("button", { name: "Settings", exact: true }).click();
  await page.getByRole("button", { name: "Test provider connectivity" }).click();
  await expect(page.getByRole("heading", { name: "Welcome back" })).toBeVisible();
  expect(
    await page.evaluate(() => sessionStorage.getItem("iliacode.jwt-session")),
  ).toBeNull();
  assertCookieFreeBearerTraffic(mock.observed);
});

test("JWT 503 displays the service configuration banner", async ({ page }) => {
  test.skip(!jwtMode, "Run with NEXT_PUBLIC_B6_AUTH_MODE=jwt");
  const mock = await mockJwtApi(page);
  await page.goto("/");
  await page.getByLabel("Username").fill("unavailable");
  await page.getByLabel("Password").fill("test-password");
  await page.getByRole("button", { name: "Sign in" }).click();
  await expect(
    page.getByRole("alert").filter({ hasText: "Authentication/service unavailable" }),
  ).toBeVisible();
  expect(mock.observed.every((request) => request.path === "/api/login")).toBe(
    true,
  );
  expect(
    await page.evaluate(() => sessionStorage.getItem("iliacode.jwt-session")),
  ).toBeNull();
});

test("local mode retains the manual role selector", async ({ page }) => {
  test.skip(jwtMode, "Local behavior is covered with the default local mode");
  await page.goto("/");
  await expect(
    page.getByRole("heading", { name: "What are we building?" }),
  ).toBeVisible();
  await page.getByRole("button", { name: "Settings", exact: true }).click();
  const role = page.getByLabel("Workspace role");
  await expect(role).toHaveValue("dev");
  await role.selectOption("stagiaire");
  await expect(role).toHaveValue("stagiaire");
});
