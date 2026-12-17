# 1 second * DEMO_SPEED = time speed, so with 60 it means 1 second = 1 min
DEMO_SPEED = 60
MIN_ETA_MINUTES = 15 # min eta for demo purposes

GRACE_MINUTES = 5 # How long the shuttle waits at the pickup stop (real time, DEMO_SPEED does not apply)

STATUS_EVENT_MINUTES = 8 # Simulated minutes into the ETA before the status update is shown to user
DELAY_MINUTES = 20 # Arrival time delay when status update is shown

# The status update (delay) only happens on this trip
STATUS_EVENT_PICKUP = 'Brotman Hall'
STATUS_EVENT_DESTINATION = 'Hillside Commons'