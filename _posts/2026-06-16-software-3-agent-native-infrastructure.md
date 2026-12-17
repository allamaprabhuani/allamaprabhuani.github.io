---
layout: post
title: "Software 3.0: The Case for Agent-Native Infrastructure"
subtitle: "Why tools, documentation and verifiable actions matter when software agents help us work."
date: 2026-06-16
tags: [software-engineering, AI, infrastructure]
---

Most software is still built for humans clicking through screens.

Our docs say things like *"go to this URL, click this button, open this settings panel."* But increasingly, the user is not the human directly. **The user is the human's agent.**

This fundamentally changes what we are building. We are entering the era of what Andrej Karpathy calls *Software 3.0*. If Software 1.0 was humans writing explicit code, and Software 2.0 was neural networks learning into weights, Software 3.0 is humans programming LLMs through prompts, context, tools, and instructions. The context window itself is the new program.

### What I want an agent to check

Take a task from my corner of computational mechanics: “Make this fracture simulation faster.”

Suppose the agent comes back with a shorter run time. My first question is whether we're still solving the same problem. Did we use the same mesh, load steps and solver tolerances? Did the reaction force change? Did the crack take a different path?

For a [PhAST](/research/phast/) benchmark, I'd give the agent a much smaller first job: run the reference case and the proposed change on the same hardware, then put the two force–displacement curves side by side. If the curves agree but the crack goes round the other side of a hole, I still want to know.

### Sensors and actuators

I find it useful to borrow two words from engineering. A *sensor* tells you what's happening. An *actuator* lets you change something. In this example, the command that launches the solver is an actuator. The recorded forces, crack paths and timings are the sensors.

That distinction changes what I'd put in a repository:

- A command that reproduces the reference run, with the inputs written down.
- Results in a format a script can compare, with units and solver settings attached.
- A check that reports where the runs disagree, not just whether both finished.
- A separate place for trial runs so the agent can't overwrite the reference it is supposed to match.

### What a passing test buys me

A green tick next to “the solver ran” answers a different question from “the crack followed the same path”. I can delegate the comparison once I've decided what to measure and how much disagreement matters. Deciding whether that's a good test of the mechanics is still my job.
