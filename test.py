from carbontracker.tracker import CarbonTracker
import time

tracker = CarbonTracker(epochs=3)

for epoch in range(3):
    tracker.epoch_start()
    time.sleep(2)
    tracker.epoch_end()

tracker.stop()