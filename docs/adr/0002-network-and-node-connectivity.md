# ADR 0002: Private Network and Node Connectivity

- Status: Proposed
- Decision class: Implementation profile (network choice)
- Date: 2026-12-16

> This ADR remains Proposed. Its decision class distinguishes product-level design from replaceable implementation choices; it does not override accepted Specifications or make implementation technologies mandatory for PACN.

## Context

Workers may be on a home LAN, remote network or cloud VM. They must communicate without exposing execution services publicly.

## Decision

Use Tailscale as the V1 candidate private overlay, subject to validation on every target OS/device and review of account, ACL and availability requirements.

Workers should initiate outbound authenticated connections to the control plane and poll/claim tasks. The control plane should not require inbound shell access to each Worker.

Use direct LAN access for high-volume local NAS traffic where appropriate. A node that cannot run the overlay may be considered through a narrowly scoped subnet router only after a security review.

## Consequences

Positive:
- Reduces manual VPN, NAT and port-forwarding work.
- Supports remote nodes and cloud access.
- Worker pull model reduces inbound attack surface.

Trade-offs:
- Depends on overlay service/control-plane behavior and client compatibility.
- Network membership is not equivalent to task authorization.
- Relay paths and bandwidth may affect artifact transfer.

## Validation required

- Test Windows, macOS, Raspberry Pi OS/Linux and ECS connectivity.
- Measure LAN and remote throughput/latency.
- Verify sleep/wake and reconnect behavior.
- Define least-privilege ACLs and node identity handling.
- Confirm whether Synology can run a supported client; otherwise use LAN access or a scoped subnet router.
