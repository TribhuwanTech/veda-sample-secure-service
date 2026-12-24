# veda-sample-secure-service

A small Flask service set up the way the VEDASecure GitHub integration (VED-696) expects a healthy repository to be.

| VEDASecure check | Why it passes here |
| --- | --- |
| V1 Dependabot alerts | Current, pinned dependencies in `requirements.txt` |
| V2 Code scanning alerts | Escaped output and parameterised SQL; CodeQL runs on every push |
| V3 Secret scanning alerts | No secrets in the code |
| I2–I5 Branch protection | `main` is protected: pull request with 1 approval, no force push, no deletion |
| I6 Dependabot alerts | Turned on in the repository settings |
| I7 Secret scanning | Turned on in the repository settings |

Run locally: `pip install -r requirements.txt` then `python app.py`.
