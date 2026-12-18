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
global_style += '''
:root {
    --q-primary: #1649c6 !important;
    --solo-ink: #142448;
    --solo-blue: #1649c6;
    --solo-border: #d5dce8;
}
body {
    --q-primary: #1649c6 !important;
    background: #f3f5fa;
    color: var(--solo-ink);
}
.q-header.solo-header {
    background: #e5ddfc !important;
    color: var(--solo-ink) !important;
    border-bottom: 1px solid #c4b3ed;
    box-shadow: none !important;
}
.solo-header .q-layout__shadow {
    display: none;
}
body .solo-header .q-btn.solo-nav {
    border: 1px solid #7887a5;
    border-radius: 9px !important;
    min-height: 40px;
    background: #f9f7ff !important;
    color: var(--solo-ink) !important;
}
body .solo-header .q-btn.solo-nav.solo-current {
    background-color: #1649c6 !important;
    color: white !important;
    border-color: var(--solo-blue);
    outline: none !important;
    opacity: 1 !important;
}
body .solo-header .q-btn.solo-nav.disabled:not(.solo-current) {
    background: #e5e8ef !important;
    color: #505b73 !important;
    opacity: 1 !important;
}
.q-card {
    border-radius: 12px;
    box-shadow: 0 2px 6px rgba(20, 36, 72, .09);
}
.q-card.solo-panel {
    background: #ffffff !important;
    border: 1px solid var(--solo-border);
    padding: 20px;
    box-shadow: 0 2px 6px rgba(20, 36, 72, .05);
    color: var(--solo-ink);
}
.q-card.solo-subpanel {
    background: #f4f6fb !important;
    border: 1px solid var(--solo-border);
    box-shadow: none;
}
.solo-section-title {
    font-weight: 700;
    font-size: 1.4rem;
    line-height: 1.3;
    color: var(--solo-ink);
}
.solo-note {
    color: #48566e;
    font-size: .875rem;
    line-height: 1.45;
}
.solo-panel .trip-field {
    box-shadow: none;
    border-radius: 8px;
}
.solo-panel .q-field--outlined .q-field__control {
    border-radius: 8px;
}
.solo-panel .q-field__control {
    min-height: 44px;
}
.solo-panel .q-chip--outline { color: #1649c6 !important; }
.solo-panel .solo-field-action {
    color: var(--solo-blue) !important;
    min-height: 36px;
    border-radius: 8px !important;
}
body .q-btn.solo-primary {
    background-color: #1649c6 !important;
    color: white !important;
    border-radius: 9px !important;
    min-height: 48px;
    font-size: 1rem;
    font-weight: 600;
    box-shadow: none;
}
body .q-btn.solo-primary.solo-wide {
    width: 100%;
}
.solo-map .solo-map-note {
    color: #48566e !important;
    line-height: 1.4;
}
.solo-map .solo-map-frame {
    margin-top: 10px;
}
.solo-login-heading {
    background: #e5ddfc !important;
    border: 1px solid #c4b3ed !important;
    box-shadow: none !important;
    color: var(--solo-ink);
}
.q-dialog .q-card {
    border-radius: 12px;
}
.q-dialog .q-btn:not(.q-btn--round) {
    min-height: 40px;
}
.q-dialog .q-btn[class~="!bg-gray-800"],
.q-dialog .q-btn[class~="!bg-gray-700"] {
    background-color: #1649c6 !important;
    color: white !important;
}
@media (max-width: 767px) {
    .q-card.solo-panel { padding: 14px; }
    body .solo-header .q-btn.solo-nav { min-height: 36px; }
    .solo-panel .solo-location-field {
        flex-wrap: wrap !important;
        padding: 4px;
        gap: 6px;
    }
    .solo-panel .solo-location-field > .q-field {
        flex-basis: 100%;
    }
}
'''
