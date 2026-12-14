global_style = '''
.keyboard-focus:focus-visible,
button:focus-visible,
[tabindex="0"]:focus-visible,
[role="checkbox"]:focus-visible,
[role="radio"]:focus-visible {
    outline: 3px solid #2563eb !important;
    outline-offset: 3px;
}
'''

login_page_style = '''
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

.ride-card:focus-visible {
    box-shadow: 0 0 0 3px #2563eb !important;
}
'''

help_page_style = '''
'''