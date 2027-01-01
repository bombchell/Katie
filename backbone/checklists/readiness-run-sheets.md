# Readiness Run Sheets

Mark every item **Pass / Fixed on site / Fail / N/A** with a note.
Anything broken gets fixed the same day where possible. Every Fail
becomes a finding in the readiness report with a severity:
Show-stopper, Fix before show, Fix on Recovery Day, or Nice to have.

Universal closing steps for every system type:

- [ ] Presets/scenes saved and named clearly
- [ ] Backup/failover path tested, not just present
- [ ] Go/no-go list written and shared
- [ ] Documentation updated (what changed, what remains)
- [ ] Operator walked through the failure playbook

## Stage / esports

- [ ] Signal path: sources -> switcher -> screens/stream, every input
- [ ] Audio chain: mics, playback, comms, stream mix, room mix
- [ ] Cameras: framing, focus, color match, tally, control
- [ ] Switching: transitions, macros, backup switcher path
- [ ] Graphics/playout: lower thirds, replays, sponsor assets loaded
- [ ] Network: show VLAN, bandwidth headroom, redundant uplink
- [ ] Encoder -> ingest -> platform: bitrate, keyframe, latency
- [ ] Failover: backup encoder/stream tested live
- [ ] Power: UPS coverage, circuit load, cable runs taped/labeled
- [ ] Rehearsal pass with show caller and talent positions

## Podcast studio

- [ ] Mics: gain staging, placement, pop/plosive control
- [ ] DSP/interface: routing, processing, headphone mixes per seat
- [ ] Recording: primary + backup recorder, file naming, storage
- [ ] Remote guest: ingest path, mix-minus, echo control, backup call
- [ ] Cameras/lighting: framing per seat, exposure, white balance
- [ ] Room: noise floor, HVAC, reflections, door discipline
- [ ] Presets: per-show scenes saved, one-button start verified
- [ ] Upload/export path tested end to end

## Creator stream

- [ ] OBS/scenes: every scene, source, and transition
- [ ] Audio chain: mic processing, game/desktop mix, alerts, music
- [ ] Camera: framing, lighting, focus, background
- [ ] Encoder settings vs measured upload; bitrate headroom
- [ ] Alerts/overlays/chatbot: triggers tested with test events
- [ ] Failover: backup scene, "be right back" path, reconnect behavior
- [ ] VOD/recording: local record tested, storage space
- [ ] Sponsored segments: assets, links, disclosure placement ready

## Mobile IRL

- [ ] Bonded-cellular encoder: carriers/SIMs active, bonding verified
- [ ] Ingest server: reachable, latency measured, buffer tuned
- [ ] Output protocol: RTMP/RTMPS or SRT to platform, key handling safe
- [ ] Failover: carrier loss simulated; recovery time measured
- [ ] Bitrate ladder vs real route/venue coverage test
- [ ] Audio sync: lip-sync checked at the platform output
- [ ] Camera/gimbal/mic: stabilization, wind handling, monitoring
- [ ] Power: battery plan for full show length plus margin
- [ ] Backup path: phone fallback or recorded cover ready

## Executive event

- [ ] Run-of-show: cues, walk-in music, stingers, confidence monitors
- [ ] Presenters: slide advance, clicker, backup laptop, fonts/media
- [ ] Audio: lav/handheld RF coordination, feedback margins, stream mix
- [ ] Cameras: IMAG + stream framing, switching rehearsal
- [ ] Remote speakers: ingest, return feed, rehearsal completed
- [ ] Stream: encoder, platform, captions, recording, failover
- [ ] Comms: show caller, stage manager, stream operator on one net
- [ ] Contingency: no-show speaker, dead mic, lost feed playbooks

## Meeting room / commissioning

- [ ] Displays/projectors: input switching, scaling, EDID behavior
- [ ] Audio: DSP tuning, AEC, mic coverage, speaker coverage
- [ ] Cameras: presets, tracking, framing for room modes
- [ ] Control: panel UI, macros, scheduling integration
- [ ] Conferencing: Teams/Zoom/Meet join, content share, BYOD path
- [ ] Network: AV VLAN, multicast (AV-over-IP), QoS, IP plan documented
- [ ] Acceptance tests: every source, every mode, signed punch list
- [ ] Handover: as-builts, configs backed up, client training done
