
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
