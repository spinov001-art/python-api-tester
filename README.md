# 🧪 Python API Tester

Test REST APIs from the command line. Like Postman, but 60 lines of Python.

## Quick Start

```bash
pip install requests

# Single request
python api_tester.py GET https://api.github.com/users/octocat

# POST with data
python api_tester.py POST https://httpbin.org/post --data '{"name": "test"}'

# Run test suite
python api_tester.py tests.json
```

## Test Suite Format

Create `tests.json`:

```json
[
    {"method": "GET", "url": "https://api.github.com", "expected_status": 200},
    {"method": "GET", "url": "https://httpbin.org/status/404", "expected_status": 404},
    {"method": "POST", "url": "https://httpbin.org/post", "data": {"key": "value"}}
]
```

## Output

```
✅ GET https://api.github.com/users/octocat
   Status: 200 (expected 200)
   Time: 234ms
   Size: 1305 bytes
   Body: {"login": "octocat", "id": 583231, ...}
```

## Related

- [awesome-no-auth-apis](https://github.com/spinov001-art/awesome-no-auth-apis) — 200+ APIs to test with
- [python-morning-briefing](https://github.com/spinov001-art/python-morning-briefing) — Multi-API automation

## License

MIT
