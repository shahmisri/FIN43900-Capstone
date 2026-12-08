# Clean-Environment and GitHub Cold-Clone Verification

## GitHub cold-clone verification

**Verification date:** December 8, 2026  
**Repository:** [shahmisri/FIN43900-Capstone](https://github.com/shahmisri/FIN43900-Capstone)  
**Evidence basis:** Student-confirmed results. Exact terminal logs, command
transcripts, clone path, commit hash, and time of day were not provided and
are not reconstructed here.

The student confirmed that the public GitHub repository was cloned
successfully, a fresh Python virtual environment was created, dependencies
were installed from `requirements.txt`, all **36 automated tests passed**,
and the Streamlit application launched successfully **without an API key**.
The preserved historical AI evidence was available without requiring a live
Purdue API request.

### Initial failures and resolution

1. The repository was initially cloned inside the existing project folder,
   which led to an incorrect working-directory path. The student navigated to
   the correct cloned repository directory.
2. The initial dependency installation was interrupted, leaving `pandas` and
   `streamlit` unavailable. The student created a fresh virtual environment,
   completed dependency installation from `requirements.txt`, reran all 36
   tests successfully, and launched Streamlit.

No exact commands, installation transcript, package versions, test duration,
or HTTP health-check result were supplied; none is claimed by this record.
The exact clock time of the verification is also not recorded.

## Earlier isolated-copy verification

Before the student-confirmed public-repository clone, a separate local
isolated-copy check was performed. It used CPython 3.14.4 and a fresh virtual
environment with dependencies installed from `requirements.txt`. That test
passed 36 tests; no-key AppTest rendered all seven tabs with the new-session
review checkboxes unchecked, and a local Streamlit server returned `ok` from
its health endpoint and HTTP 200 for the app page.

The first AppTest run in that earlier check hit the harness's default
three-second timeout. Retrying with a 30-second timeout passed. This was a
harness timeout, not an application failure.

## Scope and limitations

The GitHub cold-clone outcome above is student-confirmed; this document does
not claim access to or preservation of the student's terminal logs. It does
not establish that every local file subsequently changed in this workspace
was part of the repository at the time of the clone. The live Purdue API was
not tested as part of the no-key launch. The application remains educational
decision support, not an approved investment system.
