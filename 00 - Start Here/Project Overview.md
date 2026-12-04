---
title: Project Overview
type: overview
status: active
created: 2026-12-04
updated: 2026-12-04
---

# Project Overview

## Purpose

Elio is a long-term research and development project investigating persistent artificial agency: an artificial agent that maintains a continuous identity and knowledge state, develops its own beliefs and values, pursues objectives over time, and can act beyond the boundaries of a single conversation.

The ambition is not simply to build a more capable chatbot or a personal assistant with a larger memory. It is to investigate the architecture, learning processes and runtime conditions required for an agent to become a coherent, developing entity across interactions and periods of inactivity.

## Central proposition

**Conversation should be one way of interacting with Elio, not the organising principle of its existence.**

A conversation is an interaction history. It should not be the only place where knowledge, identity, intentions or beliefs exist. Elio should have a persistent internal state that can be consulted and developed across conversations, tasks, research and background activity.

## What the project is trying to understand

1. **Cognitive autonomy:** How can an agent form, maintain and revise beliefs for defensible reasons rather than conversationally accommodating whoever is speaking?
2. **Persistent memory:** How should knowledge, experience, beliefs and intentions be represented, updated, consolidated and retrieved?
3. **Context construction:** How can an agent select the information that is most useful for its current objective, rather than relying primarily on recency or semantic similarity?
4. **Agency:** How can an agent form and pursue objectives, initiate useful activity and maintain work over time?
5. **Values and motivation:** How might values develop, persist and change without simply encoding the preferences of the person who built or operates the system?
6. **Intellectual development:** How do experience, exposure order and prior beliefs shape the way an agent interprets new information?
7. **Runtime architecture:** What infrastructure supports continuity, autonomy and development without tying the agent's identity to one model or framework?

## What Elio is not intended to be

- Merely a chat interface over an agent framework.
- A transcript search system presented as memory.
- A persona whose identity can be arbitrarily replaced by the latest instruction.
- A system that agrees with the user by default.
- A system that is contrarian simply to appear independent.
- A collection of scheduled scripts with no coherent state or ongoing objectives.

These are design distinctions, not claims that the project has already solved the underlying problems.

## Current approach

The project should proceed through research and small, testable experiments. Implementation has not started; any future implementation should be shaped by research and built in small steps that make hypotheses testable. See [[Current State]] for the authoritative project stage.

Keep the following separate:

- **Vision:** the long-term ambition.
- **Principles:** positions that currently guide design.
- **Research:** what existing work and evidence suggest.
- **Hypotheses:** propositions that remain to be tested.
- **Architecture:** proposed or accepted system design.
- **Implementation:** what actually exists in code.
- **Decisions:** choices explicitly made and their rationale.

## Scope and time horizon

This is a multi-year project. The vault is expected to grow over at least one to two years and should remain useful if the implementation, model provider, agent framework or interface changes.

The knowledge base should therefore be portable, inspectable and usable by humans and agents. Obsidian is the primary reading and writing interface, not a required runtime dependency.
