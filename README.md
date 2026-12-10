<a id="top"></a>

<p align="center">
  <img src="./assets/hero.svg" width="100%" alt="Blind 75 Python Edition" />
</p>

<p align="center">
  <a href="#progress"><b>Progress</b></a> &nbsp;·&nbsp;
  <a href="#solved-problems"><b>Solutions</b></a> &nbsp;·&nbsp;
  <a href="#topic-roadmap"><b>Roadmap</b></a> &nbsp;·&nbsp;
  <a href="#workflow"><b>Workflow</b></a> &nbsp;·&nbsp;
  <a href="#principles"><b>Principles</b></a>
</p>

<br />

## Overview

A disciplined engineering log tracking all **75 essential LeetCode problems** solved in clean, idiomatic **Python**.  
The objective goes beyond getting a green *Accepted*—every problem is approached to master underlying algorithmic patterns, derive optimal time and space complexity, and write production-readable code.

> [!TIP]
> **Core Rule:** Derive the brute-force intuition first, identify the bottleneck, then refine to the optimal Big-O solution.

<br />

## Progress

<p align="center">
  <img src="./assets/dashboard.svg" width="100%" alt="Blind 75 Progress Dashboard" />
</p>

<br />

## Solved Problems

| # | Problem | Difficulty | Pattern | Time | Space | Solution |
|:---:|:---|:---:|:---|:---:|:---:|:---:|
| `0001` | **[Two Sum](https://leetcode.com/problems/two-sum/)** | ![Easy](https://img.shields.io/badge/Easy-10B981?style=flat-square) | Arrays & Hashing | `O(n)` | `O(n)` | [View Code →](Arrays/0001-two-sum.py) |
| `0020` | **[Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)** | ![Easy](https://img.shields.io/badge/Easy-10B981?style=flat-square) | Stack | `O(n)` | `O(n)` | [View Code →](Stack/0020-valid-parentheses.py) |
| `0021` | **[Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/)** | ![Easy](https://img.shields.io/badge/Easy-10B981?style=flat-square) | Linked List | `O(n+m)` | `O(1)` | [View Code →](Linked-List/0021-merge-two-sorted-lists.py) |
| `0070` | **[Climbing Stairs](https://leetcode.com/problems/climbing-stairs/)** | ![Easy](https://img.shields.io/badge/Easy-10B981?style=flat-square) | Dynamic Programming | `O(n)` | `O(1)` | [View Code →](Dynamic-Programming/0070-climbing-stairs.py) |

<br />

## Topic Roadmap

| Category | Core Concepts | Progress | Status |
|:---|:---|:---:|:---:|
| **Arrays & Hashing** | Hash maps, frequency tables, prefix products | `1 / 8` | ![Active](https://img.shields.io/badge/Active-38BDF8?style=flat-square) |
| **Two Pointers & Sliding Window** | Pointer convergence, variable window bounds | `0 / 7` | ![Queued](https://img.shields.io/badge/Queued-30363D?style=flat-square) |
| **Stack** | LIFO matching, monotonic structures | `1 / 1` | ![Complete](https://img.shields.io/badge/Complete-10B981?style=flat-square) |
| **Binary Search** | Logarithmic search space reduction | `0 / 2` | ![Queued](https://img.shields.io/badge/Queued-30363D?style=flat-square) |
| **Linked List** | Pointer manipulation, fast & slow runners | `1 / 6` | ![Active](https://img.shields.io/badge/Active-38BDF8?style=flat-square) |
| **Trees & Tries** | DFS/BFS traversals, BST properties, prefix trees | `0 / 14` | ![Queued](https://img.shields.io/badge/Queued-30363D?style=flat-square) |
| **Graphs** | Graph traversal, topological sort, union-find | `0 / 7` | ![Queued](https://img.shields.io/badge/Queued-30363D?style=flat-square) |
| **Dynamic Programming** | Memoization, tabulation, state compression | `1 / 12` | ![Active](https://img.shields.io/badge/Active-38BDF8?style=flat-square) |
| **Heap, Backtracking & Greedy** | Priority queues, decision trees, local optima | `0 / 5` | ![Queued](https://img.shields.io/badge/Queued-30363D?style=flat-square) |
| **Intervals, Math & Bitwise** | Overlap merging, matrix rotation, bit tricks | `0 / 13` | ![Queued](https://img.shields.io/badge/Queued-30363D?style=flat-square) |

<br />

## Workflow

```mermaid
flowchart LR
    A(["01 · Analyze<br/>Constraints & Edges"]) --> B(["02 · Brute Force<br/>Baseline Logic"])
    B --> C(["03 · Optimize<br/>Pattern & Big-O"])
    C --> D(["04 · Implement<br/>Clean Python"])
    D --> E(["05 · Commit<br/>Document Complexity"])

    style A fill:#111722,stroke:#30363D,stroke-width:1.5px,color:#F8FAFC
    style B fill:#111722,stroke:#30363D,stroke-width:1.5px,color:#F8FAFC
    style C fill:#111722,stroke:#38BDF8,stroke-width:1.5px,color:#F8FAFC
    style D fill:#111722,stroke:#10B981,stroke-width:1.5px,color:#F8FAFC
    style E fill:#111722,stroke:#818CF8,stroke-width:1.5px,color:#F8FAFC
```

<details>
<summary><b>Repository Structure</b></summary>
<br />

```text
Blind-75-Python/
├── assets/
│   ├── hero.svg
│   ├── dashboard.svg
│   └── footer.svg
├── Arrays/
│   └── 0001-two-sum.py
├── Stack/
│   └── 0020-valid-parentheses.py
├── Linked-List/
│   └── 0021-merge-two-sorted-lists.py
├── Dynamic-Programming/
│   └── 0070-climbing-stairs.py
└── README.md
```

<sub>Naming convention: <code>&lt;4-digit-id&gt;-&lt;problem-slug&gt;.py</code></sub>

</details>

<br />

## Principles

- **Understand before coding** — map out constraints, edge cases, and dry runs before touching the keyboard.
- **Solve independently first** — build real problem-solving intuition instead of memorizing editorial tricks.
- **Own the trade-offs** — document both Time and Space complexity for every solution committed.
- **Consistency over speed** — preserve clean, original progress rather than rushing through a checklist.

<br />

<p align="center">
  <a href="#top"><sub>↑ Back to top</sub></a>
</p>

<p align="center">
  <img src="./assets/footer.svg" width="100%" alt="Blind 75 Footer" />
</p>
