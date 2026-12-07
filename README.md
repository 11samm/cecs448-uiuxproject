# CECS 448 Semester Project - UI/UX Design

**SoloTranspo** is a working demo of the passenger experience for a fictional,
wheelchair-accessible autonomous campus shuttle. A passenger plans and
reserves an accessible ride, finds the pickup stop, identifies the shuttle,
boards safely, and recovers when the shuttle is delayed or unavailable.

All data and responses are **fictional and simulated in local code**. There is
no database, real sign-in, live shuttle feed, map, GPS, routing, or real
support messaging.

## Team Members

- Nicholas Parra
- David Gerges
- Javier Salamanca
- Samuel Garcia

## Tools and Dependencies

- Python 3.10 or newer (developed with Python 3.14)
- [NiceGUI](https://nicegui.io) 4.1 (uses Quasar, Vue, and Tailwind)
- python-dotenv

Both packages are listed in `requirements.txt`.

## Setup and Run (Windows PowerShell)

1. Clone the repository and open PowerShell in the project folder.
2. Create and activate a virtual environment, then install dependencies:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project folder with a `STO_SECRET` value
   (copy `.env.example`). NiceGUI uses it to sign the per-visitor session
   storage; the app will not start without it. Do not commit `.env`.

   ```powershell
   Copy-Item .env.example .env
   ```

   Then edit `.env` and replace the placeholder with any long random string.

4. Start the app and open http://localhost:8080:

   ```powershell
   python main.py
   ```

On macOS/Linux the steps are the same, using `source .venv/bin/activate` and `cp`.

## Configuration (for hosting)

| Variable | Required | Default | Purpose |
| --- | --- | --- | --- |
| `STO_SECRET` | Yes | none | Secret for NiceGUI's signed session storage |
| `PORT` | No | `8080` | Port to listen on (most free hosts set this) |
| `HOST` | No | `0.0.0.0` | Interface to bind |
| `STO_RELOAD` | No | `true` | Set to `false` in production to turn off auto-reload |

- Start command: `python main.py`
- Build command: `pip install -r requirements.txt`
- NiceGUI uses a WebSocket connection, so the host must support WebSockets.
- Session data is written to a local `.nicegui/` folder. On hosts with an
  ephemeral filesystem, active demo trips reset when the server restarts.

## Where the Mock Data Lives

All fictional data is in **`data/mock_data.py`**, with comments:

- `STOPS`: campus stops, their boarding bay, map coordinates, and the
  plain-text accessible pickup directions
- `RIDES_BY_DESTINATION`: which destinations return available rides, an
  alternative time, or no rides, and each shuttle's timing and wheelchair space
- `DELAY`, `REPLACEMENT_SHUTTLE`, `BOARDING`: the simulated disruption,
  replacement shuttle, and boarding details
- `HELP_*`: assistance issues, support types, the simulated agent, and the
  fallback service

Per-visitor state (form values, active reservation, last cancelled trip) is
kept in NiceGUI's `app.storage.user` and handled in `trip_state.py`. Each
browser gets its own session, so several reviewers can run the demo at once.
Log Out clears that session.

## Project Layout

| File | Purpose |
| --- | --- |
| `main.py` | Routes (`/login`, `/plan-trip`, `/my-trip`, `/help`) and server settings |
| `pages/login.py` | Simulated demo sign-in and Continue as Guest |
| `pages/plan_trip.py` | Trip form, validation, ride results, reservation |
| `pages/my_trip.py` | Reservation details, status refresh, boarding, delay recovery, cancel |
| `pages/help.py` | Request Assistance form with simulated results |
| `components/header.py` | Shared header and navigation |
| `components/accessibility_needs_dialog.py` | Accessibility needs checklist |
| `components/route_preview.py` | CSULB map (OpenStreetMap) with stop markers and a simulated route line |
| `trip_state.py` | Session storage, ride search, validation, time formatting |
| `data/mock_data.py` | All fictional data |
| `styles.py` | Shared CSS (focus outline, status boxes, route preview) |

## Demo Walkthrough

Sign-in is simulated: click **Continue as Guest**, or log in with any username
and password (for example `demo_rider` / `demo123`). Create Account is
disabled because accounts are outside the demo.

The default destination results (from `data/mock_data.py`):

| Destination | Result |
| --- | --- |
| Library, Hillside Village, Hillside Commons, Hillside Dining Hall, The Outpost Grill | Rides available by the requested time |
| Engineering 3 | Alternative ride arriving 20 minutes later |
| Student Union | No rides available (stop closed) |

With **Wheelchair** selected (the default), shuttle STO-07 on Library and
Hillside Village shows "No wheelchair space available" and cannot be selected.
Remove the Wheelchair chip and search again to make it selectable.

### Use Case 1: Plan, reserve, and board (routine)

1. On the Log In page click **Continue as Guest**.
2. On Plan Trip, keep or set **Trip Date** (today or later) and enter an
   **Arrive By** time, for example 10:00 AM.
3. Keep the **Wheelchair** accessibility need (use **Add Accessibility Need** to
   add others).
4. Click **Use My Location** (sets pickup to The Outpost Grill, simulated) or
   pick a **Pickup Location**.
5. Click the **Library** chip under Campus Stops. The CSULB map marks the
   pickup and drop-off and draws a dashed route line.
6. Click **Confirm Trip**. Available Rides lists STO-12 (reservable) and STO-07
   (not reservable for a wheelchair).
7. Click **Select Ride** on STO-12, review the details, and click
   **Confirm Reservation**. A "Ride Reserved" confirmation appears.
8. Click **Go to My Trip**. It shows the shuttle ID, pickup stop and bay,
   pickup time, ETA, wheelchair space, accessible directions, and route preview.
   Refresh the browser to confirm the reservation is still there.
9. Leave the demo control on **Shuttle arrives on time** and click
   **Refresh Shuttle Status**. The status becomes "Arrived - boarding ready" with
   ramp, wheelchair space, and securement details.
10. Click **I'm On Board - Confirm Boarding**. The status becomes "Boarding
    confirmed". **Finish Demo and Plan Another Trip** ends the demo trip.

Other booking outcomes: choose **Engineering 3** (alternative time, can be
reserved) or **Student Union** (no rides, with **Change Trip Details** and
**Get Help**). Leaving fields empty, choosing a past date, or choosing the same
pickup and destination shows an error next to each field and a summary above
Confirm Trip.

### Use Case 2: Recover from a delayed or unavailable shuttle (high-stress)

Start with an active reservation (steps 1-8 above), on **My Trip**.

1. In **Reviewer demo control (simulated)**, choose
   **Shuttle is delayed (replacement available)**.
2. Click **Refresh Shuttle Status**. A Status Update dialog names the delay
   ("Unexpected obstruction on the route"), the revised pickup time, and ETA,
   with four choices. The same choices stay on the page.
3. Try each branch:
   - **Keep Waiting**: keeps the same shuttle, updates pickup time and ETA.
     Click **Refresh Shuttle Status** again to reach Boarding Ready, then
     confirm boarding.
   - **Switch to Another Shuttle**: shows replacement STO-21 at Bay B.
     **Confirm Switch** updates My Trip (shuttle, bay, pickup time,
     directions, and route preview). **Go Back** keeps the current shuttle.
   - **Request Assistance**: opens Help with the issue pre-filled. Choose
     **Support needed** and click **Confirm Request**.
   - **Cancel Trip**: opens a confirmation. **Keep My Trip** leaves the ride
     unchanged. **Yes, Cancel Trip** clears the reservation and shows
     "Trip cancelled". Refreshing the page does not bring it back, and
     **Plan a Trip** lets you book again. This works as a guest.
4. **No replacement available:** before step 2, choose
   **Shuttle is delayed (no replacement available)**. Switch to Another Shuttle
   then reports that no accessible replacement exists and offers Request
   Assistance, Cancel Trip, or Go Back.
5. **Help outcomes:** on the Help page (from the navigation or a trip), the
   demo control selects **Support connects** (simulated agent connected) or
   **Connection fails** (failure message plus the fictional Campus Accessible
   Van Service fallback, **Request Accessible Van (simulated)**, and
   **Try Again**). Help works without an active trip.

## Scope Notes

- In-ride tracking, drop-off, and post-trip feedback are outside these two
  demo flows. The My Trip stage list marks them "not in this demo".
- The route preview is a real CSULB map (OpenStreetMap tiles through NiceGUI's
  built-in Leaflet map, no API key). Library, Student Union, Engineering 3,
  and the Outpost use OpenStreetMap locations; the three Hillside stops are
  prototype names placed approximately on Hillside Drive. The dashed line is
  a straight simulated route, not real shuttle routing, and the pickup
  directions are fictional. A text summary is always shown beside the map.
- The map needs internet access to load tiles. OpenStreetMap's tile servers
  are fine for a class demo but are not meant for heavy traffic; attribution
  is shown on the map as required.
- Assignment 4 asks which Assignment 2 use case is omitted when two are
  implemented. **Team: confirm this from Assignment 2 and fill it in here.**
- Deployment URL and deployed testing results: **to be added by the team
  after deployment.**
