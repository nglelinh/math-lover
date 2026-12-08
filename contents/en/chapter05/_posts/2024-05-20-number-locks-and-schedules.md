---
layout: post
title: Optional — Number Locks, Shared Beats, and Secret Codes
chapter: '05'
order: 90
owner: Math-Lover Team
lang: en
categories: [chapter05]
lesson_type: optional
modern_apps: true
---

Welcome to **Optional — Number Locks, Shared Beats, and Secret Codes**! In this discovery lesson, we explore key ideas step by step with visual intuition and hands-on puzzles.

## Hook

Two sprites dance in a game. The red one hops every 4 beats. The blue one hops every 6 beats. They start together.

When do they land on the same beat again?

That is the library-visit story from least common multiple — now it is a game clock.

![Two looping events meet at a shared multiple]({{ site.baseurl }}/img/chapter_img/chapter05/90_number_lock.svg)

---

## Objectives

By the end of this optional note, learners can:

- use LCM to find when two repeating events meet
- say, in kid language, why big prime bricks make a number hard to take apart
- connect GCF to “largest shared pack size” in a digital story

---

## What We Already Know

You already break numbers into prime bricks, find greatest common factors, and find least common multiples.

Today those tools show up in repeating animations and in simple “number locks.”

---

## Discovery Puzzle

Red hops on 4, 8, 12, 16, 20…
Blue hops on 6, 12, 18, 24…

Circle every number that appears in both lists. What is the smallest circled number?

If a third sprite hops every 5 beats, will 12 still work for all three?

---

## Core Idea

### Shared beats

The first time two loops meet again is the **least common multiple**.

$$4 = 2 \times 2, \quad 6 = 2 \times 3$$

Keep the most of each brick: $$2 \times 2 \times 3 = 12$$.

### Shared packs

If 12 songs and 18 songs go into folders of the same size, the largest folder that works for both is the **greatest common factor**, 6.

### Why primes feel like locks

A prime has only the boring factor pair $$1 \times p$$. Computers sometimes lock a message by mixing two large primes. You do **not** need the adult details. The kid idea is enough: **a number made from huge prime bricks is annoying to un-bake**, the way 15 un-bakes easily into 3 and 5 but a giant mystery number does not.

Khan Academy’s prime videos and the sieve picture show the same bricks you already used.

---

## Try the Explorer

Change how often each sprite hops.

<div id="apps-prime-lock"></div>

Guided questions:

- If both hops double, what happens to the meet-again beat?
- Can two different pairs share the same meet-again number?

---

## Guided Discovery Activities

### Activity 1: Hand-clap metronome

One person claps every 2 counts, another every 3. Together they meet every 6. That is LCM you can hear.

### Activity 2: Sticker packs

18 moon stickers and 24 star stickers. Largest equal packs with none left over? GCF 6.

### Activity 3: Tiny lock

Pick two small primes, say 5 and 7. The product is 35. List factor pairs of 35. Why are there so few?

---

## Example Walkthrough

Game events: fireworks every 8 seconds, drums every 12 seconds.

$$8 = 2 \times 2 \times 2,\quad 12 = 2 \times 2 \times 3$$

LCM: $$2 \times 2 \times 2 \times 3 = 24$$.

They line up every 24 seconds.

---

## Video tham khảo

Watch a public video that matches this lesson:

- [Prime numbers &#124; Factors and multiples &#124; Pre-Algebra &#124; Khan Academy](https://www.youtube.com/watch?v=mIStB5X4U8M) — Khan Academy, English. **xem trước**. Watch this first for a prime as a number with only two factors; it supports «Optional — Number Locks, Shared Beats, and Secret Codes».
- [LCM: Prime Factorization Method - Math Antics Extras](https://www.youtube.com/watch?v=SXPsfr-Fnu4) — mathantics, English. Watch for finding a least common multiple with prime factors; it supports «Optional — Number Locks, Shared Beats, and Secret Codes».
- [GCF: Greatest Common Factor - Math Antics Extras](https://www.youtube.com/watch?v=CUEOL3_Wm3Y) — mathantics, English. Watch for how to find a greatest common factor; it supports «Optional — Number Locks, Shared Beats, and Secret Codes».

*Videos: YouTube — educational channels; each link checked with oEmbed.*

## Thinking Questions

1. Why is “they meet at 24” better than “they meet sometimes”?
2. If one loop is every 1 beat, when do they meet?
3. Why does 1 refuse to be a prime brick?

---

## Challenge

Three school bells: every 4, 6, and 10 minutes. When do all three ring together again? Show the lists or the prime bricks.

## Practice Puzzles

1. **Easy:** Two lighthouse beacons flash every $$4$$ seconds and $$6$$ seconds. When do they flash together?
<details><summary>Answer</summary>Every lcm(4, 6) = 12 seconds.</details>

2. **Medium:** A 3-digit lock uses digits $$1$$–$$5$$ with repeats allowed. How many codes exist?
<details><summary>Answer</summary>5 × 5 × 5 = 125 codes.</details>

3. **Challenge:** A number leaves remainder $$1$$ when divided by $$2, 3, 4$$ and is larger than $$1$$. What is the smallest such number?
<details><summary>Answer</summary>lcm(2, 3, 4) + 1 = 12 + 1 = 13.</details>

