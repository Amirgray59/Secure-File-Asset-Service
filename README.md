
# Stage 5 — Secure File / Asset Service

## Overview
This stage introduces a **secure image asset pipeline** built with FastAPI.  
The service provides safe upload, listing, and deletion of image files while enforcing strict validation and filesystem safety guarantees.

Key goals:
- Secure file upload
- Atomic writes
- Metadata synchronization
- Path traversal protection
- Production-ready error handling
- Test coverage with branch analysis

---

## Features

### Image Upload
- Accepts only real image files using **magic number validation**
- Rejects fake extensions
- Enforces **5MB size limit**
- Collision-free filenames using UUID
- Atomic write pattern using temporary files

### Image Deletion
- Safe unlink with traversal prevention
- Metadata cleanup
- Proper HTTP status codes

### Image Listing
- Returns IDs stored in `metadata.json`

---

## Security Measures

| Threat | Mitigation |
|-------|-----------|
| Fake extension upload | Magic number validation (`imghdr`) |
| Large file DoS | Size limit enforcement |
| Path traversal (`../`) | Canonical path resolution + parent check |
| Overwrite attack | UUID filenames + collision detection |
| Partial writes | Atomic temp write + `os.replace` |
| Metadata desync | Central metadata contract |

---

## Project Structure

```
app/
 ├─ assets/
 │   ├─ router.py
 │   ├─ service.py
 │   ├─ security.py
 │   ├─ metadata.py
 │   └─ paths.py
 ├─ core/
 │   ├─ config.py
 │   ├─ errors.py
 │   └─ middleware.py
 └─ main.py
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

---

## Coverage Summary

Example output:

```
Name                       Stmts   Miss Branch BrPart  Cover
------------------------------------------------------------
app/__init__.py                0      0      0      0   100%
app/assets/__init__.py         0      0      0      0   100%
app/assets/exceptions.py       0      0      0      0   100%
app/assets/metadata.py        72      8      6      2    85%
app/assets/paths.py            3      0      0      0   100%
app/assets/router.py          36      5      2      1    84%
app/assets/schemas.py          0      0      0      0   100%
app/assets/security.py        36      0      6      0   100%
app/assets/service.py         82      8     20      3    89%
app/core/__init__.py           0      0      0      0   100%
app/core/config.py            20      9      0      0    55%
app/core/errors.py            24      3      0      0    88%
app/core/middelware.py         0      0      0      0   100%
app/main.py                    9      0      0      0   100%
------------------------------------------------------------
TOTAL                        282     33     34      6    88%

```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|---------|------------|
| POST | `/images` | Upload image |
| GET | `/images` | List image IDs |
| DELETE | `/images/{id}` | Delete image |

---

## Metadata Contract

`metadata.json` structure:

```json
{
  "images": [
    {
      "id": "uuid",
      "path": "uuid.png",
      "mime": "image/png",
      "size": 12345
    }
  ]
}
```

---

## Acceptance Criteria Coverage

- Traversal attempts rejected
- Only real images accepted
- Size limits enforced
- Atomic write pattern implemented
- Metadata sync verified
- Proper HTTP verbs & status codes

---

## ADR Reference

**ADR-005 — Asset Pipeline & Security**

Decisions:
- UUID filenames
- Atomic filesystem writes
- Metadata JSON contract
- Centralized validation layer

---

## Notes
- Static files are persisted using Docker volumes.
- Tests isolate filesystem paths to prevent cross-test interference.
- Designed for production-safe asset handling.
