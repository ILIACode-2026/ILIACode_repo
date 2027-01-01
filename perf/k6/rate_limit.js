import http from "k6/http";
import { check, fail } from "k6";
import { Counter } from "k6/metrics";

const BASE = (__ENV.B6_BASE_URL || "http://127.0.0.1:8001").replace(/\/$/, "");
const IS_LOOPBACK = /^https?:\/\/(127\.0\.0\.1|localhost)(:\d+)?$/.test(BASE);
const rl429 = new Counter("b6_ratelimit_429");
const ok200 = new Counter("b6_ratelimit_200");

export const options = { vus: 1, iterations: 35 };

export function setup() {
  if (!IS_LOOPBACK) fail(`Loopback only: ${BASE}`);
  const st = http.get(`${BASE}/api/status`);
  if (st.status !== 200 || st.json("mode") !== "mock") {
    fail("Rate limit test restricted to mock mode.");
  }
  const jar = http.cookieJar();
  http.post(`${BASE}/api/identity`, null, { jar });
  const s = http.post(`${BASE}/api/sessions?role=dev`, null, { jar });
  return { sid: s.json("id"), cookie: s.headers["Set-Cookie"] || "", idCookie: jar.cookiesForURL(BASE) };
}

export default function (data) {
  const cookieHeader = (data.idCookie.ilia_user ? `ilia_user=${data.idCookie.ilia_user[0]}` : "");
  const r = http.post(
    `${BASE}/api/chat`,
    JSON.stringify({ role: "dev", session_id: data.sid, question: "Explain validation." }),
    { headers: { "Content-Type": "application/json", Cookie: cookieHeader } },
  );
  if (r.status === 200) ok200.add(1);
  if (r.status === 429) {
    rl429.add(1);
    check(r, { "has Retry-After": (res) => Boolean(res.headers["Retry-After"] || res.headers["retry-after"]) });
  }
}

export function handleSummary(data) {
  return { "summary-ratelimit.json": JSON.stringify(data, null, 2) };
}
