global_style = '''
.header-card {
    # min-height: 100px;
    display: flex;
    justify-content: center; 
    align-items: center; 
    box-sizing: border-box;
    border: 3px solid grey;
    padding: 5px 10px 5px 10px;
    gap: 5px;
}

/* Explicit page background so text stays readable when the browser prefers dark mode */
body {
    background: #ffffff;
    color: #111827;
}

/* Visible keyboard focus on every interactive element */
a:focus-visible,
button:focus-visible,
input:focus-visible,
textarea:focus-visible,
[tabindex]:focus-visible,
.q-field--focused .q-field__control {
    outline: 3px solid #1d4ed8 !important;
    outline-offset: 2px;
}

.nav-link {
    padding: 4px 16px;
    border-radius: 9999px;
    background: #6b7280;
    color: #111827;
    font-weight: 600;
    text-decoration: none;
}

.nav-link[aria-current="page"] {
    background: #7dd3fc;
    text-decoration: underline;
}

/* Simulated route preview */
.route-preview {
    background: #f3f4f6;
    border-radius: 8px;
    padding: 16px;
}

.route-empty {
    color: #374151;
    padding: 24px 8px;
    text-align: center;
}

.route-stop {
    min-width: 110px;
}

.route-dot {
    width: 22px;
    height: 22px;
    border-radius: 9999px;
    border: 3px solid #111827;
}

.route-dot-start { background: #ffffff; }
.route-dot-end { background: #111827; }

.route-line {
    height: 0;
    border-top: 4px dashed #111827;
}

/* Text status boxes (state is always stated in words, not only by color) */
.status-box {
    border: 2px solid #374151;
    border-radius: 8px;
    padding: 12px 16px;
    background: #ffffff;
}

.status-box-warning { border-color: #b45309; background: #fffbeb; }
.status-box-success { border-color: #15803d; background: #f0fdf4; }
.status-box-error { border-color: #b91c1c; background: #fef2f2; }

.demo-controls {
    border: 2px dashed #6b7280;
    border-radius: 8px;
    padding: 12px 16px;
    background: #f9fafb;
}
'''

login_page_style = '''
.login-page {
    min-width: 75%; 
    align-items: stretch; 
    gap: 20px; 
    margin: 16px auto;
}

.login-card {
    min-width: 50%; 
    align-items: stretch;
    gap: 10px;
    border-radius: 20px;
}

.login-button {
    width: 100%;
    border-radius: 10px;
    min-height: 60px;
}

.create-button,
.guest-button {
    width: 100%;
    border-radius: 28px;
}
'''

plan_trip_page_style = '''
.login-page {
    min-width: 90%; 
    align-items: stretch; 
    gap: 20px; 
    margin: 16px auto;
}

.trip-field {
    background: white;
    border-radius: 6px;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.18);
}
'''

help_page_style = '''
'''