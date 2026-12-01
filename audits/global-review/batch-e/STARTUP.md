# Chapter 19 startup and playback

P-E recorded a 30-second timeout waiting for a range input in the particle lab. The earlier fixture had reached its waiting step. That stack trace does not contain the browser error list, an event timeline, or process telemetry. The original log is preserved verbatim. The unchanged P-E retry passed.

The current development gate ran the same generated-reader test with its existing assertions and deadlines. A separate diagnostic inspected document readiness and all nine lab range inputs, four within the particle lab. It checked both the same inlined-script fixture shape and the actual HTTP route, then sought to time two and required the original six highlighted trajectories. This succeeded in all eight combinations. The route and fixture use the scientific helpers before the lab bootstrap. No persistent missing-control problem was reproduced. Contention or another transient initialization delay is possible. The available evidence does not establish the cause of the original timeout.

The Chapter 15 and Chapter 19 navigation check started playback, advanced time, checked pause on a synthetic hidden-page event, resumed, then used keyboard navigation to revisit the chapter. The new page initialized with its timer stopped at zero in all eight cases. The protocol distinguishes the synthetic event from an OS-level background test.
