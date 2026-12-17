---
layout: post
title: "SynaCAD: the synapse, and what it's for"
subtitle: "An archived idea for an engineering design assistant grounded in mechanics."
description: "The archived OSV 2026 concept behind SynaCAD: an AI design partner for mechanical engineering, grounded in validated solvers rather than LLM plausibility."
date: 2026-04-30
tags: [synacad, vision, mechanics, ai]
---

<div class="word-reel" role="img" aria-label="A CAD that has cognition, intelligence, logic, memory, intent, structure, judgement, and taste.">
  <span class="reel-label">a CAD that has</span>
  <span class="reel-track">
    <span class="reel-word">cognition</span>
    <span class="reel-word">intelligence</span>
    <span class="reel-word">logic</span>
    <span class="reel-word">memory</span>
    <span class="reel-word">intent</span>
    <span class="reel-word">structure</span>
    <span class="reel-word">judgement</span>
    <span class="reel-word">taste</span>
    <span class="reel-word">cognition</span>
  </span>
</div>

## Why "Synapse"?

A synapse is the place where a signal becomes a decision. A neuron alone doesn't think; the *connection*
does. SynaCAD ("Synapse CAD") is the connection between two things that have rarely talked to each other:
the **classical mechanics canon** (Bruhn, Niu, ESDU, Lekhnitskii — a hundred years of structural reasoning)
and **modern generative models** (LLMs that can read your sketch, your photo, your sentence).

It is not "ChatGPT for CAD." It is a working engineer with a textbook open on its lap.

## The vision

> Anyone, anywhere, designing real engineered components from a sentence — and getting back a part that
> a real machine shop can hold tolerances on, with citations from real handbooks for every number.

## How I imagined it working

<div class="flow-diagram" aria-hidden="true">
  <div class="flow-step">
    <div class="flow-icon flow-in">✎</div>
    <p class="flow-label">describe</p>
    <p class="flow-sub">words · sketch · photo · CAD</p>
  </div>
  <div class="flow-arrow">→</div>
  <div class="flow-step">
    <div class="flow-icon flow-mid"><span class="flow-pulse"></span>∫</div>
    <p class="flow-label">solve</p>
    <p class="flow-sub">validated solvers, citations, mechanics</p>
  </div>
  <div class="flow-arrow">→</div>
  <div class="flow-step">
    <div class="flow-icon flow-out">⎙</div>
    <p class="flow-label">deliver</p>
    <p class="flow-sub">drawing · GD&amp;T · g-code · report</p>
  </div>
</div>

## The non-negotiable

I wanted to be able to ask a very simple question about any number in the report: **where did that come from?**

Take a bolted joint. I'd want to see the loads and dimensions the assistant had understood, the handbook reference for the calculation and the assumptions that made it applicable. Then I'd want to run the calculation myself. Getting the same answer twice wouldn't help if we'd picked the wrong method in the first place.

The language model's job would be to interpret the request, suggest a method and explain the result. A solver checked against reference cases would do the arithmetic. The drawing and manufacturing instructions in the diagram were ambitions for the project, not tested outputs.

## Where it landed

I pitched SynaCAD for the 2026 OSV Fellowship. The application was declined on 19 May, and I archived the standalone project.

The question about where a number comes from has stayed with me. In my fracture research, you can now read the [PhAST source code](https://github.com/CEMS-Lab/PhAST) alongside the [solver benchmarks](/research/phast/). That's a separate project, but it's the sort of trail I wanted an engineer to be able to follow.
