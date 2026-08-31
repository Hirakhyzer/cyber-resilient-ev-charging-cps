# Trust and State Reconstruction

Each EV telemetry source has a trust score that decays under persistent anomaly evidence and slowly recovers. When trust falls below a configured threshold, SOC is reconstructed primarily from the digital twin instead of the reported value. The scheduler can then derate low-trust sources rather than immediately stopping all charging.
