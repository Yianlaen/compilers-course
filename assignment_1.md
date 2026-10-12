# Compilers Assignment 1

> Yihao Jiang

## Exercise 1

Enumerate them in ascending order of numbers of $b$s.

0 $b$s: $aa$;

1 $b$: $aab$, $aba$, $baa$;

2 $b$s: $abab$, $baab$, ...

So are the 6 required strings: $aa$, $aab$, $aba$, $baa$, $abab$, $baab$.

## Exercise 2

(a) $\varepsilon, a, ab, aba, abac, abaca$

(b) $baca, aca, ca, a$

(c) $aba, bac, aca$

(d) $aaa, aac, aba, abc, aca, baa, bac, bca$

## Exercise 3

(a) $\varepsilon, bc, bca, bcabc, bcabca$

(b) $\varepsilon, bc, bca, bcabc, bcabca, a, abc, abca$

## Exercise 4

(a) $0(0|1)^*1$

(b) $(0|1)^*010(0|1)^*$

(c) $0^*10^*10^*$

## Exercise 5

$$
D \to [0-9] \\
HH \to (0|1)D|2[0-3] \\
MM \to [0-5]D \\
SS \to MM \\
time \to HH:MM(:SS)?
$$

$time$ is the definition for the language.

## Exercise 6

(a)

They are equivalent. For a string $s$ in $L_1$, it must have at least one occurrence of $b$. Pick the rightmost $b$, split the string $s$ into $s_1 + "b" + s_2$, match $s_1$ with $(a|b)^*$, match $b$ with $b$ and match $s_2$ with $a*$, it shows that $s$ is in $L_2$. So $L_1 \subseteq L_2$.

For a string $t$ in $L_2$, pick the leftmost $b$, split it and match them to $a*$, $b$ and $(a|b)*$, then $t$ is in $L_1$, $L_2 \subseteq L_1$.

So they are equivalent.

(b)

They are not equivalent. $abbaab$ is in $L_3$ but not in $L_4$. If it is in $L_4$, then there is a split resulting in 2 parts that the first part matches $(ab)*$ and the second part matches $(ba)*$. But there is no such split, it is not in $L_4$.
