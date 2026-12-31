---
layout: post
title: Optional — Character Creators and Password Length
chapter: '09'
order: 90
owner: Math-Lover Team
lang: en
categories: [chapter09]
lesson_type: optional
modern_apps: true
---

Welcome to **Optional — Character Creators and Password Length**! In this discovery lesson, we explore key ideas step by step with visual intuition and hands-on puzzles.

## Hook

A game lets you pick **2 hats**, **3 shirts**, and **2 shoes**.

How many characters can you make?

If you pick at random, you might skip one pair. Systematic counting — hat first, then shirt, then shoes — finds every outfit once.

![Hats times shirts makes a grid of outfits]({{ site.baseurl }}/img/chapter_img/chapter09/90_character_combos.svg)

---

## Objectives

By the end of this optional note, learners can:

- multiply choices in a character creator
- see why a longer password list is longer, without scary security talk
- use a table or tree so nothing is missed

---

## What We Already Know

You already count with lists, “or” addition, “and” multiplication, and tree diagrams.

Today those tools dress up as game menus and short door-codes.

![Dice — each face is one choice]({{ site.baseurl }}/img/generated/dice-chance.svg)
---

## Discovery Puzzle

Hats: A, B. Shirts: 1, 2, 3.

List every pair. How many?

Now add shoes: red or blue. Do you add 2, or multiply by 2? Why?

---

## Core Idea

When choices happen **in a row**, multiply.

$$2 \times 3 \times 2 = 12$$

Khan Academy’s colour-code example uses the same “fill each slot” picture.

### Password length, plainly

A door code with 3 digits, each 0–9, has 10 choices per slot:

$$10 \times 10 \times 10 = 1000$$

Four digits:

$$10 \times 10 \times 10 \times 10 = 10000$$

Longer codes make a longer list. That is why grown-ups ask for longer passwords — not because of mysterious adult machines, but because **more slots mean more outfits**. We do not study breaking codes here. We only count.

Scratch character costumes work the same way: pick a look, then a backdrop, then a sound. Each extra menu multiplies the show.

If the menu says “pick soup **or** salad” (one dish only), you **add**. If it says “pick soup **and then** a drink,” you **multiply**. That is the same or/and rule from the core Chapter 9 lessons, now printed on a game screen.

---

## Try the Explorer

Slide hat, shirt, and shoe counts.

<div id="apps-combo-count"></div>

Guided questions:

- Which change grows the total faster: +1 hat or +1 shoe when the others are already large?
- If two shirts are the same colour, did you double-count?

---

## Guided Discovery Activities

### Activity 1: Paper dolls

Cut 2 hats and 3 shirts. Glue every pair on a grid. Check 6.

### Activity 2: Ice-cream menu

2 cones and 4 scoops. Tree: cone first. How many sundaes?

### Activity 3: Short family code

Invent a 2-shape code using ○ and △ only. List all 4 codes. Then add a third slot. How many now?

---

## Example Walkthrough

Avatar menu: 4 hairs × 2 glasses × 3 pets.

$$4 \times 2 \times 3 = 24$$.

If glasses are optional (wear / not wear), that is still 2 choices in that slot.

---

## Video tham khảo

Watch a public video that matches this lesson:

- [Example: Ways to arrange colors &#124; Probability and combinatorics &#124; Precalculus &#124; Khan Academy](https://www.youtube.com/watch?v=oQpKtm5TtxU) — Khan Academy, English. **xem trước**. Watch this first for counting arrangements when order matters; it supports «Optional — Character Creators and Password Length».
- [Basic multiplication &#124; Multiplication and division &#124; Arithmetic &#124; Khan Academy](https://www.youtube.com/watch?v=mvOkMYCygps) — Khan Academy, English. Watch for basic multiplication; it supports «Optional — Character Creators and Password Length».
- [How to Make a Jumping Game in Scratch &#124; Tutorial](https://www.youtube.com/watch?v=1jHvXakt1qw) — Scratch Team, English. Watch for using values that change while building a game; it supports «Optional — Character Creators and Password Length».

*Videos: YouTube — educational channels; each link checked with oEmbed.*

## Thinking Questions

1. When do you add menus (this **or** that) instead of multiplying?
2. Why does a table beat a messy brain list?
3. If order does not matter (a team of two friends), why is $$3 \times 2$$ too big?

---

## Challenge

A music app lets you pick 3 beats and 2 melodies and then shuffle **on or off**. How many different setups? Draw the tree.

## Practice Puzzles

1. **Easy:** A game character has $$3$$ hair styles, $$4$$ outfits, and $$2$$ hats. How many looks are possible?
<details><summary>Answer</summary>3 × 4 × 2 = 24 looks.</details>

2. **Medium:** A 2-letter PIN uses letters `A, B, C, D` with repeats allowed. How many PINs exist?
<details><summary>Answer</summary>4 × 4 = 16 PINs.</details>

3. **Challenge:** How many ways can $$3$$ players win Gold, Silver, and Bronze out of $$6$$ finalists?
<details><summary>Answer</summary>6 × 5 × 4 = 120 ways.</details>

