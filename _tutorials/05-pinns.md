---
title: "PINN Tutorial in PyTorch: Damped Oscillator, Autograd, and Inverse Problems"
subtitle: "What can a network predict after the last observation? Compare three models of a damped oscillator."
description: "Compare three ways to model a damped oscillator, then use PyTorch to estimate frequency and damping from 12 noisy displacements."
image:
  path: /assets/tutorials/05/hero-three-models.png
  width: 1737
  height: 513
image_alt: Data-only neural network, physics-only PINN, and hybrid PINN on a damped oscillator
level: advanced
status: published
order: 5
tags: [pinn, physics, pytorch, autograd, scientific-ml]
notebook: notebooks/05-pinns.ipynb
runtime: "70 min"
duration: "PT70M"
hook: "Can 12 noisy measurements tell us both how fast an oscillator moves through a cycle and how quickly its motion decays?"
related:
  - title: "PyTorch autograd basics"
    url: /tutorials/01-ml-training-basics/
    note: "Start here if torch.autograd.grad feels like a black box."
  - title: "Neural networks as function approximators"
    url: /tutorials/03-neural-networks-intro/
    note: "The same MLP architecture before physics enters the loss."
---

Suppose you observe a damped oscillator for less than half a cycle.
How well can you predict the next turning point?

A physics-informed neural network (PINN) includes a **physics term in
the loss**. Here it penalises deviations from the equation of motion.
The equation alone also admits zero displacement at all times, so the
initial displacement and velocity matter.

```python
# Track derivatives with respect to input time.
t = t.requires_grad_(True)

# Network prediction u(t).
u = model(t)

# First time derivative from autograd.
du_dt = torch.autograd.grad(u, t, torch.ones_like(u),
                            create_graph=True)[0]

# Second time derivative from autograd.
d2u_dt2 = torch.autograd.grad(du_dt, t, torch.ones_like(du_dt),
                              create_graph=True)[0]

# ODE residual for u'' + 2 zeta omega0 u' + omega0^2 u = 0.
residual = d2u_dt2 + 2 * zeta * omega0 * du_dt + omega0**2 * u

# Physics loss: make the residual small at collocation points.
physics_loss = (residual ** 2).mean()
```

The setup: pick a problem with a known exact solution, give yourself a
small window of noisy data, then watch three models behave very
differently when you ask them to predict the future. The damped-oscillator
worked example below is directly inspired by Ben Moseley's
[introductory PINN tutorial](https://benmoseley.blog/my-research/so-what-is-a-physics-informed-neural-network/);
the structure and core demo are his — go read the original.

<figure class="tutorial-fig">
  <img src="{{ '/assets/tutorials/05/hero-three-models.png' | relative_url }}"
       alt="Three side-by-side panels comparing a data-only NN, a physics-only PINN, and a hybrid PINN extrapolating a damped oscillator">
  <figcaption>All three networks have the same architecture. The data-only model uses the 12 measurements, the physics-only model uses the equation and initial conditions, and the hybrid uses both sources of information.</figcaption>
</figure>

## Try it before you read it

Slide through training epochs and watch the **hybrid PINN** find the
oscillation. The yellow region is where it has data; everything to the
right lies beyond the measurements but still within the physics training interval.

<div class="tutorial-interactive">
  <iframe src="{{ '/assets/tutorials/05/training-interactive.html' | relative_url }}"
          loading="lazy"
          title="Interactive PINN training"></iframe>
</div>

## The setup

The figures use $$\omega_0 = 2\pi$$, about one cycle over $$[0,1]$$.
The notebook uses $$\omega_0 = 4\pi$$, about two cycles, so its plots
will differ. Both use $$\zeta = 0.05$$ and 12 noisy observations in
$$[0,0.4]$$. We can check predictions against the exact solution over
the full interval.

<figure class="tutorial-fig">
  <img src="{{ '/assets/tutorials/05/setup.png' | relative_url }}"
       alt="The damped oscillator with the 12 noisy data points and the training window highlighted">
  <figcaption>The red dots are the observations. The blue curve is the exact solution, including the unobserved interval after 0.4.</figcaption>
</figure>

## The extrapolation tax

In this example the data-only prediction drifts away from the exact
solution after the observations end. Compare the errors near the next
turning point. Does adding measurements to the physics loss help there?

Why does the data-only NN fail outside the training window? It is only
penalised on $$t \in [0,0.4]$$. Beyond that interval, the prediction is
just the continuation implied by the learned weights and activation
functions; there is no loss term telling it to obey the oscillator equation.

The physics loss changes that. Even where there are no observations, the
network is penalised if $$u(t)$$, $$u'(t)$$, and $$u''(t)$$ do not satisfy
the ODE. It is still a neural approximation, but it is constrained by the
differential equation rather than only by the observed data.

<figure class="tutorial-fig">
  <img src="{{ '/assets/tutorials/05/error-comparison.png' | relative_url }}"
       alt="Absolute error over time for the three networks on a logarithmic scale">
  <figcaption>Lower values mean smaller absolute errors. Compare the curves before and after the last observation at 0.4.</figcaption>
</figure>

## Watch the hybrid learn

<figure class="tutorial-fig">
  <img src="{{ '/assets/tutorials/05/training-evolution.gif' | relative_url }}"
       alt="Animated GIF of the hybrid PINN converging over training epochs">
  <figcaption>Hybrid PINN over 5 000 Adam steps. One frame every 120 epochs. Starts random, finds the data, then the physics term pulls the rest of the curve into shape.</figcaption>
</figure>

## What's in here

- The damped-harmonic-oscillator ODE, with the exact solution for ground truth
- A 12-point noisy dataset that only covers the *easy* part of the trajectory
- Three models, same architecture: **NN (data only)**, **PINN (physics only)**, **hybrid (data + physics)**
- Using `torch.autograd.grad` twice to evaluate the oscillator residual
- Soft initial conditions and loss balancing
- A direct inverse fit of the natural angular frequency and damping ratio
- A pointer at **neural operators** — what comes when one trained model needs to solve a *family* of problems

## Estimating frequency and damping from displacement

In the forward problem we know the coefficients and predict motion.
Now we observe motion and ask which coefficients explain it.

Run sections 1, 2 and 7 of the [notebook](/notebooks/05-pinns.html#inverse-fit).
This example uses the notebook's $$4\pi$$ oscillator, not the $$2\pi$$
oscillator shown above. We take 12 equally spaced displacements over
$$[0,0.4]$$ and add independent Gaussian noise with standard deviation
0.02 (NumPy seed 0).

We assume no forcing, known initial conditions $$u(0)=1$$ and
$$u'(0)=0$$, and an underdamped oscillator. Because we know the exact
solution, we can differentiate it directly. **This is a least-squares
fit of two coefficients, not an inverse PINN.** L-BFGS minimises the mean
squared difference between predicted and observed displacements.

| Quantity | Start | Ground truth | Estimate |
| :--- | ---: | ---: | ---: |
| Natural angular frequency $$\omega_0$$ | 10 | 12.5664 | 12.5749 |
| Damping ratio $$\zeta$$ | 0.10 | 0.0500 | 0.0513 |

The displacement RMSE on the fitted observations fell from **0.345116
to 0.023663**. The relative error was below 0.1% for frequency and about
2.6% for damping. This single fit does not establish uniqueness or
predictive accuracy on new measurements.

<details>
<summary>PyTorch fit using the observations from notebook section 2</summary>

```python
# Run sections 1 and 2 first. No network training is needed.
t_obs = torch.from_numpy(t_data_np).double()
y_obs = torch.from_numpy(u_data_np).double()
start = torch.tensor([10.0, 0.10], dtype=torch.float64)
raw = torch.stack([start[0].log(), start[1].logit()]).requires_grad_()

def coefficients():
    return raw[0].exp(), raw[1].sigmoid()

def mse():
    omega, zeta = coefficients()
    decay = zeta * omega
    wd = omega * torch.sqrt(1 - zeta**2)
    phase = wd * t_obs
    pred = torch.exp(-decay * t_obs) * (
        phase.cos() + decay / wd * phase.sin()
    )
    return (pred - y_obs).square().mean()

solver = torch.optim.LBFGS([raw], max_iter=80, line_search_fn="strong_wolfe",
                           tolerance_grad=1e-10, tolerance_change=1e-14)

def closure():
    solver.zero_grad()
    loss = mse()
    loss.backward()
    return loss

before = mse().sqrt().item()
solver.step(closure)
with torch.no_grad():
    print("parameter   start    truth      fit    abs error")
    for name, initial, truth, fit in zip(
        ["omega0", "zeta"], start, [OMEGA0, ZETA], coefficients()
    ):
        print(f"{name:9} {initial:7.4f} {truth:8.4f} {fit:8.4f} {abs(fit-truth):10.4f}")
    print(f"Observation RMSE: {before:.6f} -> {mse().sqrt():.6f}")
```

</details>

Try changing only the initial frequency. Does the optimiser reach the
same minimum?

In [PhAST](/research/phast/), the unknown is fracture toughness $$G_c$$.
We again compare predicted and measured displacements, but differentiate
through a numerical fracture solver instead of an exact solution.

## Where to go after PINNs

This PINN takes only time as input, so changing the oscillator requires
a new fit. Neural operators instead learn a map from inputs such as a
forcing function to a solution field. These references introduce that
idea; the notebook does not train an operator.

- [**DeepONet**](https://arxiv.org/abs/1910.03193) (Lu &amp; Karniadakis, 2019)
- [**Fourier Neural Operator (FNO)**](https://arxiv.org/abs/2010.08895)
  (Li, Anandkumar et al., 2020)
- [Siddhartha Mishra's CIRM lecture series](https://www.youtube.com/watch?v=5CnctvgyssU)
  derives the theory from scratch — the recommended next watch after this
  tutorial.

## Prerequisites

- [Tutorial 03](/tutorials/03-neural-networks-intro/) — the PyTorch
  training loop
- Some familiarity with ODEs / PDEs — knowing what a damped oscillator
  describes is enough; PDE experience is a bonus, not required

## References

1. Raissi, Perdikaris &amp; Karniadakis (2019). **Physics-informed neural networks.** *J. Comp. Physics* 378. [doi:10.1016/j.jcp.2018.10.045](https://doi.org/10.1016/j.jcp.2018.10.045)
2. Moseley (2021). **So, what is a physics-informed neural network?** [benmoseley.blog](https://benmoseley.blog/my-research/so-what-is-a-physics-informed-neural-network/) — the tutorial this notebook's damped-oscillator demo is built around.
3. Krishnapriyan et al. (2021). **Characterizing possible failure modes in PINNs.** [arXiv:2109.01050](https://arxiv.org/abs/2109.01050)
4. Lu, Jin et al. (2021). **DeepONet.** *Nat Machine Intelligence* 3. [arXiv:1910.03193](https://arxiv.org/abs/1910.03193)
5. Mishra (2024). **Learning operators — CIRM lecture series.** [YouTube](https://www.youtube.com/watch?v=5CnctvgyssU) — recommended next watch.

## End of series

That's all five tutorials. [Back to the series →](/tutorials/)
