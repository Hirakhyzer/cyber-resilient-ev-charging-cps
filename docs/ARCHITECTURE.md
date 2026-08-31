# Architecture

The repository separates the EV charging CPS into physical, charging-management, cyber/network, digital-twin, security, resilience and metrics layers. The central closed loop is **Detect → Diagnose → Reconstruct → Reschedule → Recover**.

The physical models are deliberately reduced-order so trust and recovery decisions remain inspectable before higher-fidelity co-simulation is introduced.
