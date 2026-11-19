# Compilers Assignment 4

> Yihao Jiang

## Exercise 1

### 1. SLR parsing table

The grammar and language are the same as in Assignment 3, Exercise 4. Reuse its FIRST and FOLLOW sets. Add $S'\to S$ as rule 0.

#### FIRST and FOLLOW sets

| Nonterminal | FIRST | FOLLOW |
| --- | --- | --- |
| `S′` | `{id}` | `{$}` |
| `S` | `{id}` | `{$}` |
| `A` | `{id, num, '(', ε}` | `{')'}` |
| `R` | `{',', ε}` | `{')'}` |
| `E` | `{id, num, '('}` | `{')', ','}` |
| `Q` | `{'+', ε}` | `{')', ','}` |
| `T` | `{id, num, '('}` | `{')', ',', '+'}` |

#### Canonical LR(0) collection

Start with $I_0=\operatorname{CLOSURE}(\{S'\to\cdot S\})$. When the dot precedes a nonterminal, add each of its productions with the dot at the start. Repeat until the closure stops growing. To compute $\operatorname{GOTO}(I_i,X)$, move the dot past $X$ in every matching item and take the closure. Repeat GOTO until every nonempty target is in the collection. This gives $I_0,\ldots,I_{20}$.

$$
\begin{aligned}
I_{0} &= \operatorname{CLOSURE}(\{S'\to \cdot\,S\}) \\
&= \{S'\to \cdot\,S,\quad S\to \cdot\,\mathrm{id}\,(\,A\,)\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{1} &= \operatorname{GOTO}(I_{0},S) = \operatorname{CLOSURE}(\{S'\to S\,\cdot\}) = \{S'\to S\,\cdot\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{2} &= \operatorname{GOTO}(I_{0},\mathrm{id}) = \operatorname{CLOSURE}(\{S\to \mathrm{id}\,\cdot\,(\,A\,)\}) = \{S\to \mathrm{id}\,\cdot\,(\,A\,)\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{3} &= \operatorname{GOTO}(I_{2},\texttt{'('}) = \operatorname{CLOSURE}(\{S\to \mathrm{id}\,(\,\cdot\,A\,)\}) \\
&= \{S\to \mathrm{id}\,(\,\cdot\,A\,),\quad A\to \cdot\,E\,R,\quad A\to \cdot,\quad E\to \cdot\,T\,Q, \\
&\phantom{{}=\{}T\to \cdot\,\mathrm{id},\quad T\to \cdot\,\mathrm{num},\quad T\to \cdot\,(\,E\,)\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{4} &= \operatorname{GOTO}(I_{3},A) = \operatorname{CLOSURE}(\{S\to \mathrm{id}\,(\,A\,\cdot\,)\}) = \{S\to \mathrm{id}\,(\,A\,\cdot\,)\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{5} &= \operatorname{GOTO}(I_{3},E) = \operatorname{CLOSURE}(\{A\to E\,\cdot\,R\}) \\
&= \{A\to E\,\cdot\,R,\quad R\to \cdot\,\mathord{,}\,E\,R,\quad R\to \cdot\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{6} &= \operatorname{GOTO}(I_{3},T) = \operatorname{CLOSURE}(\{E\to T\,\cdot\,Q\}) \\
&= \{E\to T\,\cdot\,Q,\quad Q\to \cdot\,+\,T\,Q,\quad Q\to \cdot\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{7} &= \operatorname{GOTO}(I_{3},\mathrm{id}) = \operatorname{CLOSURE}(\{T\to \mathrm{id}\,\cdot\}) = \{T\to \mathrm{id}\,\cdot\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{8} &= \operatorname{GOTO}(I_{3},\mathrm{num}) = \operatorname{CLOSURE}(\{T\to \mathrm{num}\,\cdot\}) = \{T\to \mathrm{num}\,\cdot\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{9} &= \operatorname{GOTO}(I_{3},\texttt{'('}) = \operatorname{CLOSURE}(\{T\to (\,\cdot\,E\,)\}) \\
&= \{E\to \cdot\,T\,Q,\quad T\to \cdot\,\mathrm{id},\quad T\to \cdot\,\mathrm{num},\quad T\to \cdot\,(\,E\,), \\
&\phantom{{}=\{}T\to (\,\cdot\,E\,)\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{10} &= \operatorname{GOTO}(I_{4},\texttt{')'}) = \operatorname{CLOSURE}(\{S\to \mathrm{id}\,(\,A\,)\,\cdot\}) = \{S\to \mathrm{id}\,(\,A\,)\,\cdot\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{11} &= \operatorname{GOTO}(I_{5},R) = \operatorname{CLOSURE}(\{A\to E\,R\,\cdot\}) = \{A\to E\,R\,\cdot\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{12} &= \operatorname{GOTO}(I_{5},\texttt{','}) = \operatorname{CLOSURE}(\{R\to \mathord{,}\,\cdot\,E\,R\}) \\
&= \{R\to \mathord{,}\,\cdot\,E\,R,\quad E\to \cdot\,T\,Q,\quad T\to \cdot\,\mathrm{id},\quad T\to \cdot\,\mathrm{num}, \\
&\phantom{{}=\{}T\to \cdot\,(\,E\,)\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{13} &= \operatorname{GOTO}(I_{6},Q) = \operatorname{CLOSURE}(\{E\to T\,Q\,\cdot\}) = \{E\to T\,Q\,\cdot\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{14} &= \operatorname{GOTO}(I_{6},\texttt{'+'}) = \operatorname{CLOSURE}(\{Q\to +\,\cdot\,T\,Q\}) \\
&= \{Q\to +\,\cdot\,T\,Q,\quad T\to \cdot\,\mathrm{id},\quad T\to \cdot\,\mathrm{num},\quad T\to \cdot\,(\,E\,)\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{15} &= \operatorname{GOTO}(I_{9},E) = \operatorname{CLOSURE}(\{T\to (\,E\,\cdot\,)\}) = \{T\to (\,E\,\cdot\,)\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{16} &= \operatorname{GOTO}(I_{12},E) = \operatorname{CLOSURE}(\{R\to \mathord{,}\,E\,\cdot\,R\}) \\
&= \{R\to \cdot\,\mathord{,}\,E\,R,\quad R\to \mathord{,}\,E\,\cdot\,R,\quad R\to \cdot\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{17} &= \operatorname{GOTO}(I_{14},T) = \operatorname{CLOSURE}(\{Q\to +\,T\,\cdot\,Q\}) \\
&= \{Q\to \cdot\,+\,T\,Q,\quad Q\to +\,T\,\cdot\,Q,\quad Q\to \cdot\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{18} &= \operatorname{GOTO}(I_{15},\texttt{')'}) = \operatorname{CLOSURE}(\{T\to (\,E\,)\,\cdot\}) = \{T\to (\,E\,)\,\cdot\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{19} &= \operatorname{GOTO}(I_{16},R) = \operatorname{CLOSURE}(\{R\to \mathord{,}\,E\,R\,\cdot\}) = \{R\to \mathord{,}\,E\,R\,\cdot\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{20} &= \operatorname{GOTO}(I_{17},Q) = \operatorname{CLOSURE}(\{Q\to +\,T\,Q\,\cdot\}) = \{Q\to +\,T\,Q\,\cdot\}.
\end{aligned}
$$

#### LR(0) GOTO transitions

Row $I_i$, column $X$ gives $j$ when $\operatorname{GOTO}(I_i,X)=I_j$. A blank cell means there is no transition.

| Set | `id` | `num` | `(` | `)` | `,` | `+` | `S` | `A` | `R` | `E` | `Q` | `T` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $I_{0}$ | 2 |  |  |  |  |  | 1 |  |  |  |  |  |
| $I_{1}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{2}$ |  |  | 3 |  |  |  |  |  |  |  |  |  |
| $I_{3}$ | 7 | 8 | 9 |  |  |  |  | 4 |  | 5 |  | 6 |
| $I_{4}$ |  |  |  | 10 |  |  |  |  |  |  |  |  |
| $I_{5}$ |  |  |  |  | 12 |  |  |  | 11 |  |  |  |
| $I_{6}$ |  |  |  |  |  | 14 |  |  |  |  | 13 |  |
| $I_{7}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{8}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{9}$ | 7 | 8 | 9 |  |  |  |  |  |  | 15 |  | 6 |
| $I_{10}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{11}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{12}$ | 7 | 8 | 9 |  |  |  |  |  |  | 16 |  | 6 |
| $I_{13}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{14}$ | 7 | 8 | 9 |  |  |  |  |  |  |  |  | 17 |
| $I_{15}$ |  |  |  | 18 |  |  |  |  |  |  |  |  |
| $I_{16}$ |  |  |  |  | 12 |  |  |  | 19 |  |  |  |
| $I_{17}$ |  |  |  |  |  | 14 |  |  |  |  | 20 |  |
| $I_{18}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{19}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{20}$ |  |  |  |  |  |  |  |  |  |  |  |  |

#### SLR parsing table

First copy the GOTO transitions into the ACTION/GOTO table. For a transition from $I_i$ to $I_j$ on a nonterminal $B$, write $j$ in GOTO[$i,B$]. For a transition on a terminal $a$, write `sj` in ACTION[$i,a$]. For each completed item $A\to\alpha\cdot$ with $A\ne S'$, enter the rule’s reduction under every token in FOLLOW($A$). The completed start rule adds `acc` on `$`. Leave all remaining cells blank.

| Rule | Production | State | FOLLOW set | ACTION |
| --- | --- | --- | --- | --- |
| 0 | `S′ → S` | 1 | `{$}` | `acc` |
| 1 | `S → id ( A )` | 10 | `{$}` | `r1` |
| 2 | `A → E R` | 11 | `{')'}` | `r2` |
| 3 | `A → ε` | 3 | `{')'}` | `r3` |
| 4 | `R → , E R` | 19 | `{')'}` | `r4` |
| 5 | `R → ε` | 5, 16 | `{')'}` | `r5` |
| 6 | `E → T Q` | 13 | `{')', ','}` | `r6` |
| 7 | `Q → + T Q` | 20 | `{')', ','}` | `r7` |
| 8 | `Q → ε` | 6, 17 | `{')', ','}` | `r8` |
| 9 | `T → id` | 7 | `{')', ',', '+'}` | `r9` |
| 10 | `T → num` | 8 | `{')', ',', '+'}` | `r10` |
| 11 | `T → ( E )` | 18 | `{')', ',', '+'}` | `r11` |

| State | `id` | `num` | `(` | `)` | `,` | `+` | `$` | S | A | R | E | Q | T |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | s2 |  |  |  |  |  |  | 1 |  |  |  |  |  |
| 1 |  |  |  |  |  |  | acc |  |  |  |  |  |  |
| 2 |  |  | s3 |  |  |  |  |  |  |  |  |  |  |
| 3 | s7 | s8 | s9 | r3 |  |  |  |  | 4 |  | 5 |  | 6 |
| 4 |  |  |  | s10 |  |  |  |  |  |  |  |  |  |
| 5 |  |  |  | r5 | s12 |  |  |  |  | 11 |  |  |  |
| 6 |  |  |  | r8 | r8 | s14 |  |  |  |  |  | 13 |  |
| 7 |  |  |  | r9 | r9 | r9 |  |  |  |  |  |  |  |
| 8 |  |  |  | r10 | r10 | r10 |  |  |  |  |  |  |  |
| 9 | s7 | s8 | s9 |  |  |  |  |  |  |  | 15 |  | 6 |
| 10 |  |  |  |  |  |  | r1 |  |  |  |  |  |  |
| 11 |  |  |  | r2 |  |  |  |  |  |  |  |  |  |
| 12 | s7 | s8 | s9 |  |  |  |  |  |  |  | 16 |  | 6 |
| 13 |  |  |  | r6 | r6 |  |  |  |  |  |  |  |  |
| 14 | s7 | s8 | s9 |  |  |  |  |  |  |  |  |  | 17 |
| 15 |  |  |  | s18 |  |  |  |  |  |  |  |  |  |
| 16 |  |  |  | r5 | s12 |  |  |  |  | 19 |  |  |  |
| 17 |  |  |  | r8 | r8 | s14 |  |  |  |  |  | 20 |  |
| 18 |  |  |  | r11 | r11 | r11 |  |  |  |  |  |  |  |
| 19 |  |  |  | r4 |  |  |  |  |  |  |  |  |  |
| 20 |  |  |  | r7 | r7 |  |  |  |  |  |  |  |  |

### 2. Is the grammar SLR(1)?

Yes. The grammar is SLR(1) because each SLR ACTION cell contains at most one action.

### 3. SLR parser moves

Yes. The SLR parser accepts the input. Each row shows the configuration before the move. The Symbols column gives the edge labels between consecutive states on the stack. Use the rightmost state and the leftmost remaining token to look up the move in ACTION. A shift consumes that token and pushes the indicated state. A reduction $A\to\beta$ leaves the input in place. Pop one state per symbol in $\beta$ (zero for $\varepsilon$). With $s$ now on top, push $\operatorname{GOTO}[s,A]$. Read the result in the next row. Accept ends the trace.

| Step | State stack | Symbols | Remaining input | Move |
| --- | --- | --- | --- | --- |
| 1 | `0` | ε | `id ( id + num , id ) $` | Shift 2 |
| 2 | `0 2` | `id` | `( id + num , id ) $` | Shift 3 |
| 3 | `0 2 3` | `id (` | `id + num , id ) $` | Shift 7 |
| 4 | `0 2 3 7` | `id ( id` | `+ num , id ) $` | Reduce `T → id` |
| 5 | `0 2 3 6` | `id ( T` | `+ num , id ) $` | Shift 14 |
| 6 | `0 2 3 6 14` | `id ( T +` | `num , id ) $` | Shift 8 |
| 7 | `0 2 3 6 14 8` | `id ( T + num` | `, id ) $` | Reduce `T → num` |
| 8 | `0 2 3 6 14 17` | `id ( T + T` | `, id ) $` | Reduce `Q → ε` |
| 9 | `0 2 3 6 14 17 20` | `id ( T + T Q` | `, id ) $` | Reduce `Q → + T Q` |
| 10 | `0 2 3 6 13` | `id ( T Q` | `, id ) $` | Reduce `E → T Q` |
| 11 | `0 2 3 5` | `id ( E` | `, id ) $` | Shift 12 |
| 12 | `0 2 3 5 12` | `id ( E ,` | `id ) $` | Shift 7 |
| 13 | `0 2 3 5 12 7` | `id ( E , id` | `) $` | Reduce `T → id` |
| 14 | `0 2 3 5 12 6` | `id ( E , T` | `) $` | Reduce `Q → ε` |
| 15 | `0 2 3 5 12 6 13` | `id ( E , T Q` | `) $` | Reduce `E → T Q` |
| 16 | `0 2 3 5 12 16` | `id ( E , E` | `) $` | Reduce `R → ε` |
| 17 | `0 2 3 5 12 16 19` | `id ( E , E R` | `) $` | Reduce `R → , E R` |
| 18 | `0 2 3 5 11` | `id ( E R` | `) $` | Reduce `A → E R` |
| 19 | `0 2 3 4` | `id ( A` | `) $` | Shift 10 |
| 20 | `0 2 3 4 10` | `id ( A )` | `$` | Reduce `S → id ( A )` |
| 21 | `0 1` | `S` | `$` | Accept |

## Exercise 2

### 1. CLR parsing table

#### FIRST and FOLLOW sets

| Nonterminal | FIRST | FOLLOW |
| --- | --- | --- |
| `S′` | `{id}` | `{$}` |
| `S` | `{id}` | `{$}` |
| `A` | `{id, num, '(', ε}` | `{')'}` |
| `R` | `{',', ε}` | `{')'}` |
| `E` | `{id, num, '('}` | `{')', ','}` |
| `Q` | `{'+', ε}` | `{')', ','}` |
| `T` | `{id, num, '('}` | `{')', ',', '+'}` |

#### Canonical LR(1) collection

Start with $I_0=\operatorname{CLOSURE}(\{[S'\to\cdot S,\$]\})$. For each item $[A\to\alpha\cdot B\beta,a]$ and production $B\to\gamma$, add $[B\to\cdot\gamma,b]$ for each $b$ in FIRST($\beta a$). Repeat until the closure stops growing. In GOTO, each item keeps its lookahead when its dot moves. Then take the closure. Adding each new nonempty set gives $I_0,\ldots,I_{30}$. A slash separates lookaheads for the same dotted production.

$$
\begin{aligned}
I_{0} &= \operatorname{CLOSURE}(\{[S'\to \cdot\,S,\,\$]\}) \\
&= \{[S'\to \cdot\,S,\,\$],\quad [S\to \cdot\,\mathrm{id}\,(\,A\,),\,\$]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{1} &= \operatorname{GOTO}(I_{0},S) = \operatorname{CLOSURE}(\{[S'\to S\,\cdot,\,\$]\}) = \{[S'\to S\,\cdot,\,\$]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{2} &= \operatorname{GOTO}(I_{0},\mathrm{id}) = \operatorname{CLOSURE}(\{[S\to \mathrm{id}\,\cdot\,(\,A\,),\,\$]\}) = \{[S\to \mathrm{id}\,\cdot\,(\,A\,),\,\$]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{3} &= \operatorname{GOTO}(I_{2},\texttt{'('}) = \operatorname{CLOSURE}(\{[S\to \mathrm{id}\,(\,\cdot\,A\,),\,\$]\}) \\
&= \{[S\to \mathrm{id}\,(\,\cdot\,A\,),\,\$],\quad [A\to \cdot\,E\,R,\,\texttt{')'}], \\
&\phantom{{}=\{}[A\to \cdot,\,\texttt{')'}],\quad [E\to \cdot\,T\,Q,\,\texttt{')'}/\texttt{','}], \\
&\phantom{{}=\{}[T\to \cdot\,\mathrm{id},\,\texttt{')'}/\texttt{','}/\texttt{'+'}],\quad [T\to \cdot\,\mathrm{num},\,\texttt{')'}/\texttt{','}/\texttt{'+'}], \\
&\phantom{{}=\{}[T\to \cdot\,(\,E\,),\,\texttt{')'}/\texttt{','}/\texttt{'+'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{4} &= \operatorname{GOTO}(I_{3},A) = \operatorname{CLOSURE}(\{[S\to \mathrm{id}\,(\,A\,\cdot\,),\,\$]\}) = \{[S\to \mathrm{id}\,(\,A\,\cdot\,),\,\$]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{5} &= \operatorname{GOTO}(I_{3},E) = \operatorname{CLOSURE}(\{[A\to E\,\cdot\,R,\,\texttt{')'}]\}) \\
&= \{[A\to E\,\cdot\,R,\,\texttt{')'}],\quad [R\to \cdot\,\mathord{,}\,E\,R,\,\texttt{')'}], \\
&\phantom{{}=\{}[R\to \cdot,\,\texttt{')'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{6} &= \operatorname{GOTO}(I_{3},T) = \operatorname{CLOSURE}(\{[E\to T\,\cdot\,Q,\,\texttt{')'}/\texttt{','}]\}) \\
&= \{[E\to T\,\cdot\,Q,\,\texttt{')'}/\texttt{','}],\quad [Q\to \cdot\,+\,T\,Q,\,\texttt{')'}/\texttt{','}], \\
&\phantom{{}=\{}[Q\to \cdot,\,\texttt{')'}/\texttt{','}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{7} &= \operatorname{GOTO}(I_{3},\mathrm{id}) = \operatorname{CLOSURE}(\{[T\to \mathrm{id}\,\cdot,\,\texttt{')'}/\texttt{','}/\texttt{'+'}]\}) = \{[T\to \mathrm{id}\,\cdot,\,\texttt{')'}/\texttt{','}/\texttt{'+'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{8} &= \operatorname{GOTO}(I_{3},\mathrm{num}) = \operatorname{CLOSURE}(\{[T\to \mathrm{num}\,\cdot,\,\texttt{')'}/\texttt{','}/\texttt{'+'}]\}) = \{[T\to \mathrm{num}\,\cdot,\,\texttt{')'}/\texttt{','}/\texttt{'+'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{9} &= \operatorname{GOTO}(I_{3},\texttt{'('}) = \operatorname{CLOSURE}(\{[T\to (\,\cdot\,E\,),\,\texttt{')'}/\texttt{','}/\texttt{'+'}]\}) \\
&= \{[E\to \cdot\,T\,Q,\,\texttt{')'}],\quad [T\to \cdot\,\mathrm{id},\,\texttt{')'}/\texttt{'+'}], \\
&\phantom{{}=\{}[T\to \cdot\,\mathrm{num},\,\texttt{')'}/\texttt{'+'}],\quad [T\to \cdot\,(\,E\,),\,\texttt{')'}/\texttt{'+'}], \\
&\phantom{{}=\{}[T\to (\,\cdot\,E\,),\,\texttt{')'}/\texttt{','}/\texttt{'+'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{10} &= \operatorname{GOTO}(I_{4},\texttt{')'}) = \operatorname{CLOSURE}(\{[S\to \mathrm{id}\,(\,A\,)\,\cdot,\,\$]\}) = \{[S\to \mathrm{id}\,(\,A\,)\,\cdot,\,\$]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{11} &= \operatorname{GOTO}(I_{5},R) = \operatorname{CLOSURE}(\{[A\to E\,R\,\cdot,\,\texttt{')'}]\}) = \{[A\to E\,R\,\cdot,\,\texttt{')'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{12} &= \operatorname{GOTO}(I_{5},\texttt{','}) = \operatorname{CLOSURE}(\{[R\to \mathord{,}\,\cdot\,E\,R,\,\texttt{')'}]\}) \\
&= \{[R\to \mathord{,}\,\cdot\,E\,R,\,\texttt{')'}],\quad [E\to \cdot\,T\,Q,\,\texttt{')'}/\texttt{','}], \\
&\phantom{{}=\{}[T\to \cdot\,\mathrm{id},\,\texttt{')'}/\texttt{','}/\texttt{'+'}],\quad [T\to \cdot\,\mathrm{num},\,\texttt{')'}/\texttt{','}/\texttt{'+'}], \\
&\phantom{{}=\{}[T\to \cdot\,(\,E\,),\,\texttt{')'}/\texttt{','}/\texttt{'+'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{13} &= \operatorname{GOTO}(I_{6},Q) = \operatorname{CLOSURE}(\{[E\to T\,Q\,\cdot,\,\texttt{')'}/\texttt{','}]\}) = \{[E\to T\,Q\,\cdot,\,\texttt{')'}/\texttt{','}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{14} &= \operatorname{GOTO}(I_{6},\texttt{'+'}) = \operatorname{CLOSURE}(\{[Q\to +\,\cdot\,T\,Q,\,\texttt{')'}/\texttt{','}]\}) \\
&= \{[Q\to +\,\cdot\,T\,Q,\,\texttt{')'}/\texttt{','}],\quad [T\to \cdot\,\mathrm{id},\,\texttt{')'}/\texttt{','}/\texttt{'+'}], \\
&\phantom{{}=\{}[T\to \cdot\,\mathrm{num},\,\texttt{')'}/\texttt{','}/\texttt{'+'}],\quad [T\to \cdot\,(\,E\,),\,\texttt{')'}/\texttt{','}/\texttt{'+'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{15} &= \operatorname{GOTO}(I_{9},E) = \operatorname{CLOSURE}(\{[T\to (\,E\,\cdot\,),\,\texttt{')'}/\texttt{','}/\texttt{'+'}]\}) = \{[T\to (\,E\,\cdot\,),\,\texttt{')'}/\texttt{','}/\texttt{'+'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{16} &= \operatorname{GOTO}(I_{9},T) = \operatorname{CLOSURE}(\{[E\to T\,\cdot\,Q,\,\texttt{')'}]\}) \\
&= \{[E\to T\,\cdot\,Q,\,\texttt{')'}],\quad [Q\to \cdot\,+\,T\,Q,\,\texttt{')'}], \\
&\phantom{{}=\{}[Q\to \cdot,\,\texttt{')'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{17} &= \operatorname{GOTO}(I_{9},\mathrm{id}) = \operatorname{CLOSURE}(\{[T\to \mathrm{id}\,\cdot,\,\texttt{')'}/\texttt{'+'}]\}) = \{[T\to \mathrm{id}\,\cdot,\,\texttt{')'}/\texttt{'+'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{18} &= \operatorname{GOTO}(I_{9},\mathrm{num}) = \operatorname{CLOSURE}(\{[T\to \mathrm{num}\,\cdot,\,\texttt{')'}/\texttt{'+'}]\}) = \{[T\to \mathrm{num}\,\cdot,\,\texttt{')'}/\texttt{'+'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{19} &= \operatorname{GOTO}(I_{9},\texttt{'('}) = \operatorname{CLOSURE}(\{[T\to (\,\cdot\,E\,),\,\texttt{')'}/\texttt{'+'}]\}) \\
&= \{[E\to \cdot\,T\,Q,\,\texttt{')'}],\quad [T\to \cdot\,\mathrm{id},\,\texttt{')'}/\texttt{'+'}], \\
&\phantom{{}=\{}[T\to \cdot\,\mathrm{num},\,\texttt{')'}/\texttt{'+'}],\quad [T\to \cdot\,(\,E\,),\,\texttt{')'}/\texttt{'+'}], \\
&\phantom{{}=\{}[T\to (\,\cdot\,E\,),\,\texttt{')'}/\texttt{'+'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{20} &= \operatorname{GOTO}(I_{12},E) = \operatorname{CLOSURE}(\{[R\to \mathord{,}\,E\,\cdot\,R,\,\texttt{')'}]\}) \\
&= \{[R\to \cdot\,\mathord{,}\,E\,R,\,\texttt{')'}],\quad [R\to \mathord{,}\,E\,\cdot\,R,\,\texttt{')'}], \\
&\phantom{{}=\{}[R\to \cdot,\,\texttt{')'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{21} &= \operatorname{GOTO}(I_{14},T) = \operatorname{CLOSURE}(\{[Q\to +\,T\,\cdot\,Q,\,\texttt{')'}/\texttt{','}]\}) \\
&= \{[Q\to \cdot\,+\,T\,Q,\,\texttt{')'}/\texttt{','}],\quad [Q\to +\,T\,\cdot\,Q,\,\texttt{')'}/\texttt{','}], \\
&\phantom{{}=\{}[Q\to \cdot,\,\texttt{')'}/\texttt{','}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{22} &= \operatorname{GOTO}(I_{15},\texttt{')'}) = \operatorname{CLOSURE}(\{[T\to (\,E\,)\,\cdot,\,\texttt{')'}/\texttt{','}/\texttt{'+'}]\}) = \{[T\to (\,E\,)\,\cdot,\,\texttt{')'}/\texttt{','}/\texttt{'+'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{23} &= \operatorname{GOTO}(I_{16},Q) = \operatorname{CLOSURE}(\{[E\to T\,Q\,\cdot,\,\texttt{')'}]\}) = \{[E\to T\,Q\,\cdot,\,\texttt{')'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{24} &= \operatorname{GOTO}(I_{16},\texttt{'+'}) = \operatorname{CLOSURE}(\{[Q\to +\,\cdot\,T\,Q,\,\texttt{')'}]\}) \\
&= \{[Q\to +\,\cdot\,T\,Q,\,\texttt{')'}],\quad [T\to \cdot\,\mathrm{id},\,\texttt{')'}/\texttt{'+'}], \\
&\phantom{{}=\{}[T\to \cdot\,\mathrm{num},\,\texttt{')'}/\texttt{'+'}],\quad [T\to \cdot\,(\,E\,),\,\texttt{')'}/\texttt{'+'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{25} &= \operatorname{GOTO}(I_{19},E) = \operatorname{CLOSURE}(\{[T\to (\,E\,\cdot\,),\,\texttt{')'}/\texttt{'+'}]\}) = \{[T\to (\,E\,\cdot\,),\,\texttt{')'}/\texttt{'+'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{26} &= \operatorname{GOTO}(I_{20},R) = \operatorname{CLOSURE}(\{[R\to \mathord{,}\,E\,R\,\cdot,\,\texttt{')'}]\}) = \{[R\to \mathord{,}\,E\,R\,\cdot,\,\texttt{')'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{27} &= \operatorname{GOTO}(I_{21},Q) = \operatorname{CLOSURE}(\{[Q\to +\,T\,Q\,\cdot,\,\texttt{')'}/\texttt{','}]\}) = \{[Q\to +\,T\,Q\,\cdot,\,\texttt{')'}/\texttt{','}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{28} &= \operatorname{GOTO}(I_{24},T) = \operatorname{CLOSURE}(\{[Q\to +\,T\,\cdot\,Q,\,\texttt{')'}]\}) \\
&= \{[Q\to \cdot\,+\,T\,Q,\,\texttt{')'}],\quad [Q\to +\,T\,\cdot\,Q,\,\texttt{')'}], \\
&\phantom{{}=\{}[Q\to \cdot,\,\texttt{')'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{29} &= \operatorname{GOTO}(I_{25},\texttt{')'}) = \operatorname{CLOSURE}(\{[T\to (\,E\,)\,\cdot,\,\texttt{')'}/\texttt{'+'}]\}) = \{[T\to (\,E\,)\,\cdot,\,\texttt{')'}/\texttt{'+'}]\}.
\end{aligned}
$$

$$
\begin{aligned}
I_{30} &= \operatorname{GOTO}(I_{28},Q) = \operatorname{CLOSURE}(\{[Q\to +\,T\,Q\,\cdot,\,\texttt{')'}]\}) = \{[Q\to +\,T\,Q\,\cdot,\,\texttt{')'}]\}.
\end{aligned}
$$

#### LR(1) GOTO transitions

Row $I_i$, column $X$ gives $j$ when $\operatorname{GOTO}(I_i,X)=I_j$. A blank cell means there is no transition.

| Set | `id` | `num` | `(` | `)` | `,` | `+` | `S` | `A` | `R` | `E` | `Q` | `T` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $I_{0}$ | 2 |  |  |  |  |  | 1 |  |  |  |  |  |
| $I_{1}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{2}$ |  |  | 3 |  |  |  |  |  |  |  |  |  |
| $I_{3}$ | 7 | 8 | 9 |  |  |  |  | 4 |  | 5 |  | 6 |
| $I_{4}$ |  |  |  | 10 |  |  |  |  |  |  |  |  |
| $I_{5}$ |  |  |  |  | 12 |  |  |  | 11 |  |  |  |
| $I_{6}$ |  |  |  |  |  | 14 |  |  |  |  | 13 |  |
| $I_{7}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{8}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{9}$ | 17 | 18 | 19 |  |  |  |  |  |  | 15 |  | 16 |
| $I_{10}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{11}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{12}$ | 7 | 8 | 9 |  |  |  |  |  |  | 20 |  | 6 |
| $I_{13}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{14}$ | 7 | 8 | 9 |  |  |  |  |  |  |  |  | 21 |
| $I_{15}$ |  |  |  | 22 |  |  |  |  |  |  |  |  |
| $I_{16}$ |  |  |  |  |  | 24 |  |  |  |  | 23 |  |
| $I_{17}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{18}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{19}$ | 17 | 18 | 19 |  |  |  |  |  |  | 25 |  | 16 |
| $I_{20}$ |  |  |  |  | 12 |  |  |  | 26 |  |  |  |
| $I_{21}$ |  |  |  |  |  | 14 |  |  |  |  | 27 |  |
| $I_{22}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{23}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{24}$ | 17 | 18 | 19 |  |  |  |  |  |  |  |  | 28 |
| $I_{25}$ |  |  |  | 29 |  |  |  |  |  |  |  |  |
| $I_{26}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{27}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{28}$ |  |  |  |  |  | 24 |  |  |  |  | 30 |  |
| $I_{29}$ |  |  |  |  |  |  |  |  |  |  |  |  |
| $I_{30}$ |  |  |  |  |  |  |  |  |  |  |  |  |

#### CLR parsing table

First copy the GOTO transitions into the ACTION/GOTO table. For a transition from $I_i$ to $I_j$ on a nonterminal $B$, write $j$ in GOTO[$i,B$]. For a transition on a terminal $a$, write `sj` in ACTION[$i,a$]. For each completed item $[A\to\alpha\cdot,a]$ with $A\ne S'$, enter the rule’s reduction under its lookahead $a$. The completed start rule adds `acc` on `$`. Leave all remaining cells blank.

| Rule | Production | State | Lookahead | ACTION |
| --- | --- | --- | --- | --- |
| 0 | `S′ → S` | 1 | `$` | `acc` |
| 1 | `S → id ( A )` | 10 | `$` | `r1` |
| 2 | `A → E R` | 11 | `)` | `r2` |
| 3 | `A → ε` | 3 | `)` | `r3` |
| 4 | `R → , E R` | 26 | `)` | `r4` |
| 5 | `R → ε` | 5, 20 | `)` | `r5` |
| 6 | `E → T Q` | 13 | `)` `,` | `r6` |
|  |  | 23 | `)` | `r6` |
| 7 | `Q → + T Q` | 27 | `)` `,` | `r7` |
|  |  | 30 | `)` | `r7` |
| 8 | `Q → ε` | 6, 21 | `)` `,` | `r8` |
|  |  | 16, 28 | `)` | `r8` |
| 9 | `T → id` | 7 | `)` `,` `+` | `r9` |
|  |  | 17 | `)` `+` | `r9` |
| 10 | `T → num` | 8 | `)` `,` `+` | `r10` |
|  |  | 18 | `)` `+` | `r10` |
| 11 | `T → ( E )` | 22 | `)` `,` `+` | `r11` |
|  |  | 29 | `)` `+` | `r11` |

| State | `id` | `num` | `(` | `)` | `,` | `+` | `$` | S | A | R | E | Q | T |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | s2 |  |  |  |  |  |  | 1 |  |  |  |  |  |
| 1 |  |  |  |  |  |  | acc |  |  |  |  |  |  |
| 2 |  |  | s3 |  |  |  |  |  |  |  |  |  |  |
| 3 | s7 | s8 | s9 | r3 |  |  |  |  | 4 |  | 5 |  | 6 |
| 4 |  |  |  | s10 |  |  |  |  |  |  |  |  |  |
| 5 |  |  |  | r5 | s12 |  |  |  |  | 11 |  |  |  |
| 6 |  |  |  | r8 | r8 | s14 |  |  |  |  |  | 13 |  |
| 7 |  |  |  | r9 | r9 | r9 |  |  |  |  |  |  |  |
| 8 |  |  |  | r10 | r10 | r10 |  |  |  |  |  |  |  |
| 9 | s17 | s18 | s19 |  |  |  |  |  |  |  | 15 |  | 16 |
| 10 |  |  |  |  |  |  | r1 |  |  |  |  |  |  |
| 11 |  |  |  | r2 |  |  |  |  |  |  |  |  |  |
| 12 | s7 | s8 | s9 |  |  |  |  |  |  |  | 20 |  | 6 |
| 13 |  |  |  | r6 | r6 |  |  |  |  |  |  |  |  |
| 14 | s7 | s8 | s9 |  |  |  |  |  |  |  |  |  | 21 |
| 15 |  |  |  | s22 |  |  |  |  |  |  |  |  |  |
| 16 |  |  |  | r8 |  | s24 |  |  |  |  |  | 23 |  |
| 17 |  |  |  | r9 |  | r9 |  |  |  |  |  |  |  |
| 18 |  |  |  | r10 |  | r10 |  |  |  |  |  |  |  |
| 19 | s17 | s18 | s19 |  |  |  |  |  |  |  | 25 |  | 16 |
| 20 |  |  |  | r5 | s12 |  |  |  |  | 26 |  |  |  |
| 21 |  |  |  | r8 | r8 | s14 |  |  |  |  |  | 27 |  |
| 22 |  |  |  | r11 | r11 | r11 |  |  |  |  |  |  |  |
| 23 |  |  |  | r6 |  |  |  |  |  |  |  |  |  |
| 24 | s17 | s18 | s19 |  |  |  |  |  |  |  |  |  | 28 |
| 25 |  |  |  | s29 |  |  |  |  |  |  |  |  |  |
| 26 |  |  |  | r4 |  |  |  |  |  |  |  |  |  |
| 27 |  |  |  | r7 | r7 |  |  |  |  |  |  |  |  |
| 28 |  |  |  | r8 |  | s24 |  |  |  |  |  | 30 |  |
| 29 |  |  |  | r11 |  | r11 |  |  |  |  |  |  |  |
| 30 |  |  |  | r7 |  |  |  |  |  |  |  |  |  |

### 2. Is the grammar LR(1)?

Yes. The grammar is LR(1) because each CLR ACTION cell contains at most one action.

### 3. CLR parser moves

Yes. The CLR parser accepts the input. Each row shows the configuration before the move. The Symbols column gives the edge labels between consecutive states on the stack. Use the rightmost state and the leftmost remaining token to look up the move in ACTION. A shift consumes that token and pushes the indicated state. A reduction $A\to\beta$ leaves the input in place. Pop one state per symbol in $\beta$ (zero for $\varepsilon$). With $s$ now on top, push $\operatorname{GOTO}[s,A]$. Read the result in the next row. Accept ends the trace.

| Step | State stack | Symbols | Remaining input | Move |
| --- | --- | --- | --- | --- |
| 1 | `0` | ε | `id ( id + num , id ) $` | Shift 2 |
| 2 | `0 2` | `id` | `( id + num , id ) $` | Shift 3 |
| 3 | `0 2 3` | `id (` | `id + num , id ) $` | Shift 7 |
| 4 | `0 2 3 7` | `id ( id` | `+ num , id ) $` | Reduce `T → id` |
| 5 | `0 2 3 6` | `id ( T` | `+ num , id ) $` | Shift 14 |
| 6 | `0 2 3 6 14` | `id ( T +` | `num , id ) $` | Shift 8 |
| 7 | `0 2 3 6 14 8` | `id ( T + num` | `, id ) $` | Reduce `T → num` |
| 8 | `0 2 3 6 14 21` | `id ( T + T` | `, id ) $` | Reduce `Q → ε` |
| 9 | `0 2 3 6 14 21 27` | `id ( T + T Q` | `, id ) $` | Reduce `Q → + T Q` |
| 10 | `0 2 3 6 13` | `id ( T Q` | `, id ) $` | Reduce `E → T Q` |
| 11 | `0 2 3 5` | `id ( E` | `, id ) $` | Shift 12 |
| 12 | `0 2 3 5 12` | `id ( E ,` | `id ) $` | Shift 7 |
| 13 | `0 2 3 5 12 7` | `id ( E , id` | `) $` | Reduce `T → id` |
| 14 | `0 2 3 5 12 6` | `id ( E , T` | `) $` | Reduce `Q → ε` |
| 15 | `0 2 3 5 12 6 13` | `id ( E , T Q` | `) $` | Reduce `E → T Q` |
| 16 | `0 2 3 5 12 20` | `id ( E , E` | `) $` | Reduce `R → ε` |
| 17 | `0 2 3 5 12 20 26` | `id ( E , E R` | `) $` | Reduce `R → , E R` |
| 18 | `0 2 3 5 11` | `id ( E R` | `) $` | Reduce `A → E R` |
| 19 | `0 2 3 4` | `id ( A` | `) $` | Shift 10 |
| 20 | `0 2 3 4 10` | `id ( A )` | `$` | Reduce `S → id ( A )` |
| 21 | `0 1` | `S` | `$` | Accept |

## Appendix

I gave Codex the procedure and used it to carry out the calculations.

The four code blocks form one Python 3 program. Run them in order to reproduce the item sets, transitions, parsing tables, conflict checks, and moves in both exercises.

### Grammar and FIRST sets

The list index is the rule number. An empty tuple represents an empty production. The order in SYMBOLS determines how new states are numbered.

```python
from collections import defaultdict, deque
from dataclasses import dataclass


RULES = [
    ("S′", ("S",)),
    ("S", ("id", "(", "A", ")")),
    ("A", ("E", "R")),
    ("A", ()),
    ("R", (",", "E", "R")),
    ("R", ()),
    ("E", ("T", "Q")),
    ("Q", ("+", "T", "Q")),
    ("Q", ()),
    ("T", ("id",)),
    ("T", ("num",)),
    ("T", ("(", "E", ")")),
]
HEADS = ("S", "A", "R", "E", "Q", "T")
TERMINALS = ("id", "num", "(", ")", ",", "+", "$")
SYMBOLS = HEADS + TERMINALS[:-1]
INPUT = "id ( id + num , id )".split() + ["$"]


def first_of(sequence, first):
    result = set()
    for symbol in sequence:
        result.update(first[symbol] - {"ε"})
        if "ε" not in first[symbol]:
            return result
    return result | {"ε"}
```

### FIRST, FOLLOW, and closure

FIRST and FOLLOW grow until no set changes. An item stores the rule number, dot position, and lookahead. SLR uses None for the lookahead.

```python
def first_follow():
    first = {symbol: {symbol} for symbol in TERMINALS}
    first.update({head: set() for head, _ in RULES})
    follow = {head: set() for head, _ in RULES}
    follow["S′"].add("$")
    changed = True
    while changed:
        changed = False
        for head, body in RULES:
            new = first_of(body, first) - first[head]
            first[head].update(new)
            changed |= bool(new)
    changed = True
    while changed:
        changed = False
        for head, body in RULES:
            for i, symbol in enumerate(body):
                if symbol in follow:
                    suffix = first_of(body[i + 1:], first)
                    new = suffix - {"ε"}
                    if "ε" in suffix:
                        new.update(follow[head])
                    changed |= bool(new - follow[symbol])
                    follow[symbol].update(new)
    return first, follow


def closure(kernel, first):
    items = set(kernel)
    pending = deque(items)
    while pending:
        rule, dot, look = pending.popleft()
        body = RULES[rule][1]
        if dot == len(body) or body[dot] not in HEADS:
            continue
        # None denotes an LR(0) item. LR(1) uses one item per lookahead.
        looks = {None} if look is None else first_of(body[dot + 1:] + (look,), first)
        for i, (head, _) in enumerate(RULES):
            if head == body[dot]:
                for token in looks:
                    item = (i, 0, token)
                    if item not in items:
                        items.add(item)
                        pending.append(item)
    return frozenset(items)
```

### Canonical collection and parsing tables

Group the items by the symbol after the dot. Advance each dot and take closure to get the GOTO target. Store all actions for each cell so that conflicts remain visible.

```python
@dataclass
class Parser:
    states: list
    edges: dict
    origins: list
    actions: dict


def construct(canonical):
    first, follow = first_follow()
    start = closure([(0, 0, "$" if canonical else None)], first)
    states = [start]
    numbers = {start: 0}
    edges = {}
    origins = [None]
    actions = defaultdict(set)
    for i, items in enumerate(states):
        kernels = defaultdict(set)
        for rule, dot, look in items:
            head, body = RULES[rule]
            if dot < len(body):
                kernels[body[dot]].add((rule, dot + 1, look))
            elif rule == 0:
                actions[i, "$"].add("acc")
            else:
                for token in ({look} if canonical else follow[head]):
                    actions[i, token].add(f"r{rule}")
        for symbol in SYMBOLS:
            if symbol not in kernels:
                continue
            target = closure(kernels[symbol], first)
            if target not in numbers:
                numbers[target] = len(states)
                states.append(target)
                origins.append((i, symbol))
            j = numbers[target]
            edges[i, symbol] = j
            if symbol in TERMINALS:
                actions[i, symbol].add(f"s{j}")
    return Parser(states, edges, origins, actions)
```

### Parser moves and output

A shift consumes one token. A reduction pops one state for each symbol on the right-hand side. The loop prints the stack, its grammar symbols, the remaining input, and the action before each move.

```python
def parse(parser, tokens):
    stack = [0]
    pos = 0
    trace = []
    while True:
        choices = parser.actions.get((stack[-1], tokens[pos]), set())
        if len(choices) != 1:
            raise ValueError(f"State {stack[-1]}, token {tokens[pos]}, actions {choices}")
        action, = choices
        trace.append((tuple(stack), tuple(tokens[pos:]), action))
        if action == "acc":
            assert pos == len(tokens) - 1
            return trace
        if action.startswith("s"):
            stack.append(int(action[1:]))
            pos += 1
        else:
            head, body = RULES[int(action[1:])]
            if body:
                del stack[-len(body):]
            stack.append(parser.edges[stack[-1], head])


def dotted(rule, dot):
    head, body = RULES[rule]
    return f"{head} → " + " ".join((*body[:dot], "·", *body[dot:]))


for canonical in (False, True):
    parser = construct(canonical)
    print("CLR" if canonical else "SLR")
    first, follow = first_follow()
    for head in ("S′", *HEADS):
        print(head, "FIRST", sorted(first[head]), "FOLLOW", sorted(follow[head]))
    for i, items in enumerate(parser.states):
        print("State", i, "from", parser.origins[i] or "start")
        for rule, dot, look in sorted(items):
            print(" ", dotted(rule, dot), look or "")
    for (i, symbol), j in sorted(parser.edges.items()):
        print("GOTO", i, symbol, j)
    for (i, token), choices in sorted(parser.actions.items()):
        print("ACTION", i, token, sorted(choices))
        assert len(choices) == 1, (i, token, choices)
    for stack, remaining, action in parse(parser, INPUT):
        symbols = [parser.origins[state][1] for state in stack[1:]]
        print(stack, symbols, remaining, action)
```
