# RUNBOOK — Stage 5
---

## Requirements

- Python 3.10+
- pip

---

## Running with Docker

### Build & Start
```bash
docker compose up --build
```

API available at:
```
http://localhost:8000
```

Swagger UI:
```
http://localhost:8000/docs
```

---

## Running with Docker

### Build & Start
```bash
docker compose up --build
```

API available at:
```
http://localhost:8000
```

Swagger UI:
```
http://localhost:8000/docs
```

---

## Running Tests inside Docker

```bash
docker compose exec api pytest --cov=app --cov-branch
```

## Coverage Summary

Example output:

```
Name                     Stmts   Miss Branch BrPart  Cover
----------------------------------------------------------
app/__init__.py              0      0      0      0   100%
app/assets/__init__.py       0      0      0      0   100%
app/assets/metadata.py      72      7      6      1    90%
app/assets/paths.py          3      0      0      0   100%
app/assets/router.py        28      2      0      0    93%
app/assets/security.py      36      0      6      0   100%
app/assets/service.py       86      9     22      4    88%
app/core/__init__.py         0      0      0      0   100%
app/core/errors.py          24      4      0      0    83%
app/main.py                  9      0      0      0   100%
----------------------------------------------------------
TOTAL                      258     22     34      5    91%

```