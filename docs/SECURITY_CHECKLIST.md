# SECURITY_CHECKLIST — Asset Upload Service (Stage 5)

## Scope

This checklist covers the **file/image upload and deletion pipeline** implemented in `app/assets`. It focuses on filesystem safety, input validation, API correctness, and operational hardening. Business logic, authentication, and authorization are explicitly out of scope for this stage.

---

## Threat Model Summary

**Attack Surface:**

* Multipart file uploads
* Filesystem writes under `/static/img`
* Metadata contract consumed by Docusaurus

**Primary Threats:**

* Path traversal
* Malicious file uploads (polyglots, spoofed MIME)
* Resource exhaustion (large files)
* Race conditions / partial writes
* Metadata corruption
* Information leakage via errors

---

## 1. Path Traversal & Filesystem Escape

### Threats

* `../` or `%2e%2e` traversal
* Absolute paths (`/etc/passwd`)
* Symlink escape

### Mitigations

* Never accept user‑provided filenames or paths
* Generate server‑side filenames only (UUID)
* Resolve final path and enforce it is under `/static/img`
* Reject absolute paths explicitly
* Do not follow symlinks when writing

### Validation

* Tests reject `../`, `%2e%2e/`, absolute paths
* All writes confined to `/static/img`

---

## 2. Malicious File Uploads (Type Spoofing)

### Threats

* Renamed executables (`.exe` → `.png`)
* Polyglot files (image + script)
* Fake MIME headers

### Mitigations

* Do not trust file extension
* Do not trust `Content-Type`
* Validate using magic‑number inspection
* Decode image using trusted library (Pillow)
* Whitelist formats only (PNG, JPEG, WEBP)

### Validation

* Non‑image binary rejected (415)
* Corrupted image rejected

---

## 3. Resource Exhaustion (Oversize Uploads)

### Threats

* Disk exhaustion
* Memory exhaustion
* Slow‑loris upload attempts

### Mitigations

* Enforce strict maximum file size
* Reject oversize files before write
* Stream upload to disk (no full memory buffering)

### Validation

* Oversize upload returns `413 Payload Too Large`
* File is never partially written

---

## 4. Overwrite & Collision Attacks

### Threats

* Overwriting existing assets
* Predictable filenames

### Mitigations

* Use UUID v4 or content hash for filenames
* Never reuse filenames
* Do not allow client‑specified overwrite

### Validation

* Duplicate uploads produce distinct filenames
* Overwrite attempts rejected

---

## 5. Race Conditions & Partial Writes

### Threats

* Crashes leaving corrupted files
* Concurrent readers seeing partial data

### Mitigations

* Write to temporary file first
* Flush and fsync before finalize
* Use atomic `os.replace` for final move

### Validation

* Atomic write pattern enforced
* No partial files visible

---

## 6. Metadata Integrity (`metadata.json`)

### Threats

* Concurrent updates corrupting JSON
* Partial writes
* Inconsistent state vs filesystem

### Mitigations

* File locking during metadata updates
* Atomic rewrite (temp → replace)
* Validate metadata schema before write

### Validation

* Concurrent updates safe
* Metadata always valid JSON

---

## 7. Error Handling & Information Disclosure

### Threats

* Leaking filesystem paths
* Stack traces in responses

### Mitigations

* Use RFC 7807 Problem Details
* Sanitize error messages
* Log internal errors, return generic messages

### Validation

* Errors contain no internal paths
* Correct HTTP status codes used

---

## 8. HTTP Semantics & API Safety

### Threats

* Misleading success responses
* Unsafe methods

### Mitigations

* POST returns `201 Created`
* DELETE returns `204 No Content`
* Location header always present on create

### Validation

* OpenAPI contract matches behavior
* Tests assert verbs and statuses

---

## 9. Operational Hardening

### Threats

* Permission misuse
* Container escape impact

### Mitigations

* Dedicated writable directory only
* Non‑root container user (recommended)
* Read‑only filesystem except `/static/img`

### Validation

* Docker configuration reviewed

---

## 10. Security Regression Testing

### Requirements

* Negative‑path tests mandatory
* Security tests block merges if failing
* Upload module must maintain 100% coverage

---

## Summary

All identified threats have explicit mitigations and test coverage requirements. This checklist is considered **mandatory acceptance criteria** for Stage 5 and must remain in sync with implementation changes.

---