---
layout: post
title: "Optional — The Mystery Box Is a Game Score"
chapter: '03'
order: 90
owner: Math-Lover Team
lang: en
categories: [chapter03]
lesson_type: optional
modern_apps: true
---

Welcome to **Optional — The Mystery Box Is a Game Score**! In this discovery lesson, we explore key ideas step by step with visual intuition and hands-on puzzles.

## Hook

In the mystery-box lesson, a letter hid a number: $$n + 3 = 7$$.

In a coding game, a box labeled **score** hides a number too. Catch a star, and the box changes. That is the same idea — a name that remembers a value.

![Balance scale for hidden numbers]({{ site.baseurl }}/img/generated/balance-scale.svg)
---

## Objectives

By the end of this optional note, learners can:

- treat a game **score** or **lives** box as a variable
- update the box with +1 or −1 and say the new value
- see why programmers pick names instead of rewriting every number

---

## What We Already Know

You already solved $$n + 5 = 12$$ by asking “what number makes this true?”

Today the number can change while you play, but the *name* stays the same.

![A score box that remembers a changing number]({{ site.baseurl }}/img/chapter_img/chapter03/90_score_variable.svg)

---

## Discovery Puzzle

A cat has `lives = 3`.

It bumps a cactus: lives become 2.
It finds a heart: lives become 3 again.

Which thing changed — the name, or the number inside?

If someone writes `lives + 1 = 4`, what is `lives` now?

---

## Core Idea

A **variable** is a labeled box. In algebra the label might be $$n$$. In [Scratch](https://scratch.mit.edu/) the official tutorial calls it a variable that can hold a score or a word.

When you catch a star:

$$\text{score} \leftarrow \text{score} + 1$$

Read that as “put the old score plus one back into the same box.”

Harvard’s [CS50 Scratch notes](https://cs50.harvard.edu/scratch/notes/7/) use the same picture: make a variable, set it, then change it.

You do not need adult machine-learning words. You only need: **name, value, change**.

A second common box is `x` or `y` for where a sprite stands on the screen. Move right, and `x` grows. That is still the mystery-box habit: the letter stays, the number updates. If two sprites each have their own `score`, the names look the same but the boxes are different — like two envelopes both labeled “stars.”

---

## Try the Explorer

Catch stars and miss clouds. Watch the box.

<div id="apps-variable-box"></div>

Guided questions:

- After three stars, what equation is true: $$\text{score} = ?$$
- If score is 4 and you want 7, what change do you need?

---

## Guided Discovery Activities

### Activity 1: Paper scoreboard

Write `score` on an envelope. Put 0 inside. Each time a sock lands in a basket, replace the paper with a new number. The envelope name never changes.

### Activity 2: Scratch peek

Open Scratch, click **Variables → Make a Variable**, name it `score`. The orange blocks “set score to 0” and “change score by 1” are algebra you can click.

### Activity 3: Two boxes

Make `stars` and `clouds`. If stars = 5 and clouds = 2, what is stars − clouds? Two mystery boxes at once.

---

## Example Walkthrough

Start: $$\text{score} = 0$$.

Three stars: $$0 + 1 + 1 + 1 = 3$$.

One miss: $$3 - 1 = 2$$.

The sentence “score is 2” is the same kind of sentence as “$$n = 2$$.”

---

## Video tham khảo

Watch a public video that matches this lesson:

- [What Are Variables and Lists in Scratch? (Part 1)&#124; Tutorial](https://www.youtube.com/watch?v=kRJ37shzFp0) — Scratch Team, English. **xem trước**. Watch this first for variables and lists that store a changeable value; it supports «Optional — The Mystery Box Is a Game Score».
- [Algebra Basics: What Is Algebra? - Math Antics](https://www.youtube.com/watch?v=NybHckSEQBI) — mathantics, English. Watch for algebra as a letter standing for an unknown number; it supports «Optional — The Mystery Box Is a Game Score».
- [How to Make a Jumping Game in Scratch &#124; Tutorial](https://www.youtube.com/watch?v=1jHvXakt1qw) — Scratch Team, English. Watch for using values that change while building a game; it supports «Optional — The Mystery Box Is a Game Score».

*Videos: YouTube — educational channels; each link checked with oEmbed.*

## Thinking Questions

1. Why is a name useful if the number keeps changing?
2. Could two different names hold the same number? Give a game example.
3. What happens if you forget to set score back to 0 at the start?

---

## Challenge

A jumping game starts with `score = 0` and `level = 1`. Every 5 stars, level increases by 1. After 12 stars, what is level? Use a table, not a guess.

## Practice Puzzles

1. **Easy:** In a game, `score = coins * 10`. If you collect $$7$$ coins, what is `score`?
<details><summary>Answer</summary>7 × 10 = 70.</details>

2. **Medium:** Your player starts with `lives = 3`. You lose $$1$$ life, then find a bonus `+2` lives. What is `lives` now?
<details><summary>Answer</summary>3 − 1 + 2 = 4 lives.</details>

3. **Challenge:** If `total = 5 * stars + 20` and `total = 45`, how many `stars` did you collect?
<details><summary>Answer</summary>5 * stars = 45 − 20 = 25 → stars = 5.</details>

