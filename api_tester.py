"""
API Tester — Test REST APIs from the command line.
Like Postman, but in 60 lines of Python.

Usage:
    python api_tester.py GET https://api.github.com/users/octocat
    python api_tester.py POST https://httpbin.org/post --data '{"key": "value"}'
    python api_tester.py tests.json  # Run test suite
"""

import requests
import json
import sys
import time


def test_endpoint(method, url, headers=None, data=None, expected_status=200):
    start = time.time()
    try:
        r = requests.request(
            method.upper(), url,
            headers=headers or {},
            json=json.loads(data) if data else None,
            timeout=30
        )
        elapsed = (time.time() - start) * 1000

        status_ok = r.status_code == expected_status
        emoji = "✅" if status_ok else "❌"

        print(f"{emoji} {method.upper()} {url}")
        print(f"   Status: {r.status_code} (expected {expected_status})")
        print(f"   Time: {elapsed:.0f}ms")
        print(f"   Size: {len(r.content)} bytes")

        try:
            body = r.json()
            preview = json.dumps(body, indent=2)[:200]
            print(f"   Body: {preview}")
        except:
            print(f"   Body: {r.text[:200]}")

        return status_ok
    except Exception as e:
        print(f"❌ {method.upper()} {url}")
        print(f"   Error: {e}")
        return False


def run_suite(filepath):
    with open(filepath) as f:
        tests = json.load(f)

    passed = 0
    failed = 0

    for t in tests:
        ok = test_endpoint(
            t.get("method", "GET"),
            t["url"],
            t.get("headers"),
            json.dumps(t["data"]) if "data" in t else None,
            t.get("expected_status", 200)
        )
        if ok:
            passed += 1
        else:
            failed += 1
        print()

    print(f"Results: {passed} passed, {failed} failed, {passed+failed} total")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python api_tester.py GET <url> [--data <json>]")
        print("       python api_tester.py tests.json")
        sys.exit(1)

    if sys.argv[1].endswith(".json"):
        run_suite(sys.argv[1])
    else:
        method = sys.argv[1]
        url = sys.argv[2] if len(sys.argv) > 2 else ""
        data = None
        for i, arg in enumerate(sys.argv):
            if arg == "--data" and i + 1 < len(sys.argv):
                data = sys.argv[i + 1]
        test_endpoint(method, url, data=data)
