# CECS 448 Semester Project - UI/UX Design

## Team Members

- Nicholas Parra
- David Gerges
- Javier Salamanca
- Samuel Garcia

## Tools and Dependencies

- Python 3.14+
- [NiceGUI](https://nicegui.io) 4.1 (uses Quasar, Vue, and Tailwind)
- python-dotenv

## Setup Instructions

1. Install [Python](https://www.python.org) (if not installed already)

2. Clone the repository and navigate to the root directory, then open PowerShell

3. Create and activate a virtual environment, then install dependencies: `nicegui`, `dotenv` (others are included in the Standard Python Library)

    ```powershell
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    ```

4. Create a `.env` file in the project folder with a `STO_SECRET` environment 
    variable. NiceGUI requires it for session storage.

   ```powershell
   Copy-Item .env.example .env
   ```

    Set the environment variable to any long string of characters
    ```bash
    STO_SECRET = secret_key_here
    ```

5. Run the application using `python main.py`

6. Open the app at http://localhost:8080, if not automatically opened in the browser

## Mock Data and Simulated Responses

Mock data is imported as needed when UI state relies on data that would normally be queried or populated over time. Relevant files can be found in the mock/ directory.

Simulated responses/exceptions are configured using imported control variables. Relevant files can be found in the simulation/ directory.

For example, location data (for locations and destinations for trip selection) is stored in /mock/location_data.py. Status event update configuration is stored in /simulation/my_trip.py.