# Compilers Assignment 3

> Yihao Jiang

I have used Codex to generate graphs. I wrote the proof myself.

## Exercise 1

### (a)

Let $G$ have terminals $\{a,b,c\}$, nonterminals $\{S,A,B\}$, start symbol $S$, and productions:

$$
\begin{aligned}
S &\to AB \\
A &\to aA \mid a \\
B &\to bBc \mid \varepsilon
\end{aligned}
$$

$$
L(A)=\{a^m\mid m\geq 1\},\qquad L(B)=\{b^n c^n\mid n\geq 0\}.
$$

Since $S\to AB$,

$$
L(G)=L(A)L(B)=\{a^m b^n c^n\mid m\geq 1,\ n\geq 0\}.
$$

### (b)

The leftmost derivation is:

$$
S \Rightarrow AB \Rightarrow aAB \Rightarrow aaB
\Rightarrow aabBc \Rightarrow aabbBcc \Rightarrow aabbcc.
$$

The rightmost derivation is:

$$
S \Rightarrow AB \Rightarrow AbBc \Rightarrow AbbBcc
\Rightarrow Abbcc \Rightarrow aAbbcc \Rightarrow aabbcc.
$$

### (c)

The parse tree is shown below.

![](assignment3/diagrams/ex1_parse_tree.png){width=65%}

## Exercise 2

The two parse trees are shown below.

In the first tree, $else$ belongs to the inner $if$.

![](assignment3/diagrams/ex2_else_inner.png){width=85%}

In the second tree, $else$ belongs to the outer $if$.

![](assignment3/diagrams/ex2_else_outer.png){width=95%}

## Exercise 3

Let $S$ be the start symbol, with productions:

$$
S \to 0S0 \mid 1S1 \mid 0 \mid 1.
$$

Let $s$ be a string derived from $S$, if $s$ is of length 1, it is trivially a palindrome of odd length. If not, it is 2 characters longer than the last derivation step, and the 2 characters are the same. With induction it can be shown that $s$ is a palindrome of odd length.

Let $t_{1,\dots,2n+1}$ be a palindrome of odd length. $t_{n+1}$ can be trivially derived from $S$. And $t_{k,\dots,2n+2-k}$ can be derived from $S$ if $t_{k+1,\dots,2n+1-k}$ can. With induction it can be shown that $t$ can be derived from $S$.

So $S$ can derive all palindromes of odd length.

## Exercise 4

### (a)

The nonterminals are $\{S,A,R,E,Q,T\}$. The FIRST and FOLLOW sets are:

| Nonterminal | FIRST | FOLLOW |
|:------------|:------|:-------|
| $S$ | $\{\mathrm{id}\}$ | $\{\$\}$ |
| $A$ | $\{\mathrm{id},\mathrm{num},(,\varepsilon\}$ | $\{)\}$ |
| $R$ | $\{\texttt{,},\varepsilon\}$ | $\{)\}$ |
| $E$ | $\{\mathrm{id},\mathrm{num},(\}$ | $\{\texttt{,},)\}$ |
| $Q$ | $\{+,\varepsilon\}$ | $\{\texttt{,},)\}$ |
| $T$ | $\{\mathrm{id},\mathrm{num},(\}$ | $\{+,\texttt{,},)\}$ |

After computing FIRST, compute the FOLLOW sets in the order $S, A, R, E, Q, T$.

### (b)

The predictive parsing table is shown below. A dash means an error entry.

| Head | $\mathrm{id}$ | $\mathrm{num}$ | $($ | $)$ | $\texttt{,}$ | $+$ | $\$$ |
|:------------|:------------|:------------|:------------|:------------|:------------|:------------|:------------|
| $S$ | $S\to\mathrm{id}(A)$ | — | — | — | — | — | — |
| $A$ | $A\to ER$ | $A\to ER$ | $A\to ER$ | $A\to\varepsilon$ | — | — | — |
| $R$ | — | — | — | $R\to\varepsilon$ | $R\to\texttt{,}\ ER$ | — | — |
| $E$ | $E\to TQ$ | $E\to TQ$ | $E\to TQ$ | — | — | — | — |
| $Q$ | — | — | — | $Q\to\varepsilon$ | $Q\to\varepsilon$ | $Q\to+TQ$ | — |
| $T$ | $T\to\mathrm{id}$ | $T\to\mathrm{num}$ | $T\to(E)$ | — | — | — | — |

The grammar is LL(1).

### (c)

The stack is written from top to bottom, left to right. Each row gives the stack and remaining input before the action. The end marker is $\$$.

| Step | Stack (top first) | Remaining input | Action |
|:-----|:------------------|:----------------|:-------|
| 1 | `S $` | `id ( id + num , id ) $` | `S → id ( A )` |
| 2 | `id ( A ) $` | `id ( id + num , id ) $` | `Match id` |
| 3 | `( A ) $` | `( id + num , id ) $` | `Match (` |
| 4 | `A ) $` | `id + num , id ) $` | `A → E R` |
| 5 | `E R ) $` | `id + num , id ) $` | `E → T Q` |
| 6 | `T Q R ) $` | `id + num , id ) $` | `T → id` |
| 7 | `id Q R ) $` | `id + num , id ) $` | `Match id` |
| 8 | `Q R ) $` | `+ num , id ) $` | `Q → + T Q` |
| 9 | `+ T Q R ) $` | `+ num , id ) $` | `Match +` |
| 10 | `T Q R ) $` | `num , id ) $` | `T → num` |
| 11 | `num Q R ) $` | `num , id ) $` | `Match num` |
| 12 | `Q R ) $` | `, id ) $` | `Q → ε` |
| 13 | `R ) $` | `, id ) $` | `R → , E R` |
| 14 | `, E R ) $` | `, id ) $` | `Match ,` |
| 15 | `E R ) $` | `id ) $` | `E → T Q` |
| 16 | `T Q R ) $` | `id ) $` | `T → id` |
| 17 | `id Q R ) $` | `id ) $` | `Match id` |
| 18 | `Q R ) $` | `) $` | `Q → ε` |
| 19 | `R ) $` | `) $` | `R → ε` |
| 20 | `) $` | `) $` | `Match )` |
| 21 | `$` | `$` | `Accept` |

The input is accepted. No conflicts occur during parsing.

