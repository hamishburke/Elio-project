---
    title: Current Implementation
    type: implementation
    status: proposed
    created: 2026-12-04
    updated: 2026-12-04
    ---

    # Current Implementation

## Known context as at 4 December 2026

The user has been developing an Elio chat client and personal agent environment. Known technologies have included:

- TypeScript with strict settings.
- React and Vite client.
- Hono server.
- Zod for boundary validation.
- Vitest, ESLint and Prettier.
- Fedora host and systemd user services.
- Tailscale for remote access.
- Hermes as the current/previous agent backend.

## Important caveat

This is historical context from project discussions, not a live repository audit. Verify the current code, branches, services and deployment before updating implementation status.

## Repository map

Add repository URLs and local paths here when confirmed.

| Repository | Purpose | Status | Notes |
|---|---|---|---|
| To be confirmed | Elio front end/runtime | Unknown | Verify current repository |

## Known design intentions

- One continuous personal thread for ordinary interaction.
- Projects or task work can have their own working context.
- Persistent knowledge should not depend on chat-session transcripts.
- Permissions and execution boundaries should be explicit.
- Long-running work should expose honest states such as waiting, running, done or unknown.
