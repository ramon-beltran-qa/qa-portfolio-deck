// k6 load test for QuickPizza (https://quickpizza.grafana.com), the public demo
// app Grafana provides for practising k6. REQ-18 in 01-manual/TRACEABILITY-MATRIX.md.
//
// Scenario: ramp to 10 virtual users, each one opens the home page, reads the
// quotes API and asks for a pizza recommendation (POST with the public demo token).
// Thresholds are the acceptance criteria: k6 exits non-zero if any fails, so CI goes red.

import http from 'k6/http';
import { check, group, sleep } from 'k6';

const BASE_URL = __ENV.BASE_URL || 'https://quickpizza.grafana.com';

export const options = {
  stages: [
    { duration: '10s', target: 10 },
    { duration: '20s', target: 10 },
    { duration: '5s', target: 0 },
  ],
  thresholds: {
    http_req_failed: ['rate<0.01'],                  // < 1% errors
    http_req_duration: ['p(95)<1500'],               // whole test
    'http_req_duration{name:recommendation}': ['p(95)<2000'],
    checks: ['rate>0.99'],
  },
};

export default function () {
  group('browse', () => {
    const home = http.get(`${BASE_URL}/`, { tags: { name: 'home' } });
    check(home, { 'home: status 200': (r) => r.status === 200 });

    const quotes = http.get(`${BASE_URL}/api/quotes`, { tags: { name: 'quotes' } });
    check(quotes, {
      'quotes: status 200': (r) => r.status === 200,
      'quotes: list not empty': (r) => r.json('quotes').length > 0,
    });
  });

  group('order', () => {
    const body = JSON.stringify({
      maxCaloriesPerSlice: 1000,
      mustBeVegetarian: false,
      excludedIngredients: [],
      excludedTools: [],
      maxNumberOfToppings: 5,
      minNumberOfToppings: 2,
    });
    const res = http.post(`${BASE_URL}/api/pizza`, body, {
      headers: {
        'Content-Type': 'application/json',
        Authorization: 'token abcdef0123456789', // public token from the k6 docs
      },
      tags: { name: 'recommendation' },
    });
    check(res, {
      'pizza: status 200': (r) => r.status === 200,
      'pizza: has a name': (r) => !!r.json('pizza.name'),
    });
  });

  sleep(1);
}

export function handleSummary(data) {
  return { 'k6-summary.json': JSON.stringify(data, null, 2) };
}
