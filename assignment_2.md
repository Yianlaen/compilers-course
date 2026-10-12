# Compilers Assignment 2

> Yihao Jiang

## Exercise 1

### (a)

First draw the expression tree for $(a|bc)^∗ab$.

![](assignment2/diagrams/ex1_expression_tree.png)

Then first construct the NFA for $a|bc$.

![](assignment2/diagrams/ex1_nfa_1.png)

Then apply the Kleene closure to get $(a|bc)^∗$.

![](assignment2/diagrams/ex1_nfa_2.png)

Finally, concatenate with $ab$ to get $(a|bc)^∗ab$.

![](assignment2/diagrams/ex1_nfa_3.png)

And the accepting states are $\{10\}$, the starting state is $0$.

The transition table is:

| NFA state | $a$ | $b$ | $c$ | $\epsilon$ |
|:----------|:----|:----|:----|:-----------|
| $0$ | $\varnothing$ | $\varnothing$ | $\varnothing$ | $\{1,8\}$ |
| $1$ | $\varnothing$ | $\varnothing$ | $\varnothing$ | $\{2,4\}$ |
| $2$ | $\{3\}$ | $\varnothing$ | $\varnothing$ | $\varnothing$ |
| $3$ | $\varnothing$ | $\varnothing$ | $\varnothing$ | $\{7\}$ |
| $4$ | $\varnothing$ | $\{5\}$ | $\varnothing$ | $\varnothing$ |
| $5$ | $\varnothing$ | $\varnothing$ | $\{6\}$ | $\varnothing$ |
| $6$ | $\varnothing$ | $\varnothing$ | $\varnothing$ | $\{7\}$ |
| $7$ | $\varnothing$ | $\varnothing$ | $\varnothing$ | $\{1,8\}$ |
| $8$ | $\{9\}$ | $\varnothing$ | $\varnothing$ | $\varnothing$ |
| $9$ | $\varnothing$ | $\{10\}$ | $\varnothing$ | $\varnothing$ |
| $10$ | $\varnothing$ | $\varnothing$ | $\varnothing$ | $\varnothing$ |

### (b)

$\varepsilon$: No. $\epsilon$-closure of the start state does not include the accepting state.

$bcaab$: Yes. A path is $0, 1, 4, 5, 6, 7, 1, 2, 3, 7, 8, 9, 10$.

$bcaba$: No. To accept $bc$ the path must pass through $6$. Then to accept $a$ the path must pass through $3$ or $9$. Then to accpet $b$ the path must pass through $5$ or $10$. But then there is no way to accept the final $a$.

### (c)

Let $A = \epsilon\text{-closure}(\{0\}) = \{0,1,2,4,8\}$.

And $B = \epsilon\text{-closure}(\operatorname{move}[A,a]) = \epsilon\text{-closure}(\{3,9\}) = \{1,2,3,4,7,8,9\}$.

And $C = \epsilon\text{-closure}(\operatorname{move}[A,b]) = \epsilon\text{-closure}(\{5\}) = \{5\}$.

And $D = \epsilon\text{-closure}(\operatorname{move}[A,c]) = \epsilon\text{-closure}(\varnothing) = \varnothing$.

And $E = \epsilon\text{-closure}(\operatorname{move}[B,b]) = \epsilon\text{-closure}(\{5,10\}) = \{5,10\}$.

And $F = \epsilon\text{-closure}(\operatorname{move}[C,c]) = \epsilon\text{-closure}(\{6\}) = \{1,2,4,6,7,8\}$.

And the accepting states are $\{E\}$, the starting state is $A$.

The transition table is:

| DFA state | NFA state | $a$ | $b$ | $c$ |
|:----------|:-----------|:----|:----|:----|
| $A$ | $\{0,1,2,4,8\}$ | $B$ | $C$ | $D$ |
| $B$ | $\{1,2,3,4,7,8,9\}$ | $B$ | $E$ | $D$ |
| $C$ | $\{5\}$ | $D$ | $D$ | $F$ |
| $D$ | $\varnothing$ | $D$ | $D$ | $D$ |
| $E$ | $\{5,10\}$ | $D$ | $D$ | $F$ |
| $F$ | $\{1,2,4,6,7,8\}$ | $B$ | $C$ | $D$ |

A picture of the DFA is shown below.

![](assignment2/diagrams/ex1_dfa.png)

### (d)

$\varepsilon$: No. The start state $A$ is not an accepting state.

$bcaab$: Yes. A path is $A,C,F,B,B,E$, ending in the accepting state $E$.

$bcaba$: No. The path is $A,C,F,B,E,D$, ending in the dead state $D$.

## Exercise 2

### (a)

First draw the expression tree for $(1|01^∗0)^∗$.

![](assignment2/diagrams/ex2_expression_tree.png)

Then first construct the NFA for $1^∗$.

![](assignment2/diagrams/ex2_nfa_1.png)

Then concatenate with $0$ on both sides to get $01^∗0$.

![](assignment2/diagrams/ex2_nfa_2.png)

Then construct the NFA for $1|01^∗0$.

![](assignment2/diagrams/ex2_nfa_3.png)

Finally, apply the Kleene closure to get $(1|01^∗0)^∗$.

![](assignment2/diagrams/ex2_nfa_4.png)

And the accepting states are $\{11\}$, the starting state is $0$.

The transition table is:

| NFA state | $0$ | $1$ | $\epsilon$ |
|:----------|:----|:----|:-----------|
| $0$ | $\varnothing$ | $\varnothing$ | $\{1,11\}$ |
| $1$ | $\varnothing$ | $\varnothing$ | $\{2,4\}$ |
| $2$ | $\varnothing$ | $\{3\}$ | $\varnothing$ |
| $3$ | $\varnothing$ | $\varnothing$ | $\{10\}$ |
| $4$ | $\{5\}$ | $\varnothing$ | $\varnothing$ |
| $5$ | $\varnothing$ | $\varnothing$ | $\{6,8\}$ |
| $6$ | $\varnothing$ | $\{7\}$ | $\varnothing$ |
| $7$ | $\varnothing$ | $\varnothing$ | $\{6,8\}$ |
| $8$ | $\{9\}$ | $\varnothing$ | $\varnothing$ |
| $9$ | $\varnothing$ | $\varnothing$ | $\{10\}$ |
| $10$ | $\varnothing$ | $\varnothing$ | $\{1,11\}$ |
| $11$ | $\varnothing$ | $\varnothing$ | $\varnothing$ |

### (b)

$\varepsilon$: Yes. A path is $0,11$.

$1001$: Yes. A path is $0,1,2,3,10,1,4,5,8,9,10,1,2,3,10,11$.

$101$: No. After consuming $101$, the reachable states are $\{6,7,8\}$. This set does not include the accepting state $11$.

### (c)

Let $A = \epsilon\text{-closure}(\{0\}) = \{0,1,2,4,11\}$.

And $B = \epsilon\text{-closure}(\operatorname{move}[A,0]) = \epsilon\text{-closure}(\{5\}) = \{5,6,8\}$.

And $C = \epsilon\text{-closure}(\operatorname{move}[A,1]) = \epsilon\text{-closure}(\{3\}) = \{1,2,3,4,10,11\}$.

And $D = \epsilon\text{-closure}(\operatorname{move}[B,0]) = \epsilon\text{-closure}(\{9\}) = \{1,2,4,9,10,11\}$.

And $E = \epsilon\text{-closure}(\operatorname{move}[B,1]) = \epsilon\text{-closure}(\{7\}) = \{6,7,8\}$.

And the accepting states are $\{A,C,D\}$, the starting state is $A$.

The transition table is:

| DFA state | NFA state | $0$ | $1$ |
|:----------|:-----------|:----|:----|
| $A$ | $\{0,1,2,4,11\}$ | $B$ | $C$ |
| $B$ | $\{5,6,8\}$ | $D$ | $E$ |
| $C$ | $\{1,2,3,4,10,11\}$ | $B$ | $C$ |
| $D$ | $\{1,2,4,9,10,11\}$ | $B$ | $C$ |
| $E$ | $\{6,7,8\}$ | $D$ | $E$ |

A picture of the DFA is shown below.

![](assignment2/diagrams/ex2_dfa.png)

### (d)

$\varepsilon$: Yes. The start state $A$ is an accepting state.

$1001$: Yes. A path is $A,C,B,D,C$, ending in the accepting state $C$.

$101$: No. The path is $A,C,B,E$, ending in the nonaccepting state $E$.
