# Publishing status rules

- CREATED — metadata and artwork prepared; no publishing action confirmed.
- PUBLISHING ATTEMPTED — a real publish request was submitted; waiting for result.
- PUBLISHED — only after explicit success from Instagram publishing service; record permalink/media ID if returned.
- FAILED — action returned an error; record exact error.
- NOT PUBLISHED — required public asset URL or permissions are unavailable.

Never infer publication from a successful Git commit or asset upload.
