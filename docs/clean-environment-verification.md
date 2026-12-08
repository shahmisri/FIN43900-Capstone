# Clean-Environment Verification

## Scope

This was a local isolated-copy test, not a GitHub cold-clone test. The latest
project files have not been manually uploaded to GitHub. The temporary copy
was created at `.phase7-clean-environment/` inside the repository, excluding
`.git`, `.env`, and any existing virtual environment. The copy was refreshed
with the final intended project files before the test.

## Environment and procedure

- Operating system: macOS.
- Python: CPython 3.14.4.
- Fresh environment: `.phase7-clean-environment/.venv/`.
- Dependencies were installed from the copied `requirements.txt` only:

  ```bash
  cd .phase7-clean-environment
  python3 -m venv .venv
  .venv/bin/python -m pip install -r requirements.txt
  ```

- Installation completed successfully. Observed versions included Streamlit
  1.68.0, pandas 3.1.2, and python-dotenv 1.2.4.
- No `.env` was copied. The app smoke tests explicitly unset
  `GENAI_API_KEY` and `GENAI_MODEL`; both were confirmed absent.
- Automated tests were run using
  `.venv/bin/python -m unittest discover -v`: **36 passed, 0 failed**.
- Streamlit AppTest was run with a 30-second harness timeout. It returned zero
  application exceptions, rendered all seven tabs, showed the preserved
  `gpt-oss:120b` historical interaction, and left all four review checkboxes
  unchecked for the new session.
- A live local server was also started without API credentials. The
  `/_stcore/health` endpoint returned `ok`; the application page returned HTTP
  200 with `text/html`. The process was stopped after the check.
- AppTest emitted Streamlit's bare-mode `ScriptRunContext` warning. It did not
  correspond to an application exception or prevent rendering.

## First failure and repair

The first AppTest run used its default three-second timeout and failed with
`RuntimeError: AppTest script run timed out after 3(s)`. The app and its
dependencies had started; this was a cold-start timeout in the test harness.
The same test passed when rerun with `timeout=30`. No application source or
dependency repair was needed for this clean-environment timeout.

Separately, during the earlier Phase 5B work, the selected main interpreter was
missing the already-declared `python-dotenv` dependency. It was installed
through the project requirements; the clean virtual environment subsequently
installed all declared dependencies successfully from `requirements.txt`.

## Result and boundary

The isolated-copy tests and no-key application smoke checks passed. Saved
historical AI evidence rendered without an API request; a new live assessment
remains optional and user-triggered. This result verifies the local copied
submission contents only. It does not certify a GitHub cold clone, and it does
not validate the live Purdue API.
