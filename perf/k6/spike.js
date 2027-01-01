import http from "k6/http";
import { check, fail } from "k6";
import { Counter } from "k6/metrics";

const BASE = (__ENV.B6_BASE_URL || "http://127.0.0.1:8001").replace(/\/$/, "");
const IS_LOOPBACK = /^https?:\/\/(127\.0\.0\.1|localhost)(:\d+)?$/.test(BASE);
const rejected = new Counter("b6_spike_429");
const ok200 = new Counter("b6_spike_200");

export const options = {
  stages: [
    { duration: "5s", target: 2 },
    { duration: "3s", target: 30 },
    { duration: "8s", target: 30 },
    { duration: "6s", target: 2 },
  ],
};

export function setup() {
  if (!IS_LOOPBACK) fail(`Loopback only: ${BASE}`);
  const st = http.get(`${BASE}/api/status`);
  if (st.status !== 200 || st.json("mode") !== "mock") {
    fail("Spike test restricted to mock mode.");
  }
}

let sid = null;
export default function () {
  const jar = http.cookieJar();
  if (!sid) {
    http.post(`${BASE}/api/identity`, null, { jar });
    const s = http.post(`${BASE}/api/sessions?role=dev`, null, { jar });
    if (s.status !== 200) return;
    sid = s.json("id");
  }
  const r = http.post(
    `${BASE}/api/chat`,
    JSON.stringify({ role: "dev", session_id: sid, question: "Fix the zero-amount validation bug." }),
    { headers: { "Content-Type": "application/json" }, jar },
  );
  if (r.status === 200) ok200.add(1);
  else if (r.status === 429) rejected.add(1);
  check(r, { "spike handled (200/429)": (res) => res.status === 200 || res.status === 429 });
}

export function handleSummary(data) {
  return { "summary-spike.json": JSON.stringify(data, null, 2) };
}
