Given a small key space, shift cipers can be attacked using brute force for semantic correctness.
However, automated verification of semantic correctness is rather difficult.

To solve this issue, we can use the relative frequency of each letter in a standard (English) text.
Given the frequency of each letter $p_{1}, ..., p_{26}$ of the English alphabet and the frequency $q_{1}, ..., q_{26}$ of each letter in the encrypted text,
we can calculate the square sum $S = \sum_{i=0}^{25} p_i^2$.

In an ideal scenario, the square sum equals the sum of products of frequencies $C_j = \sum_{i=0}^{25} p_iq_{i+j\space mod\space 26} \approx \sum_{i=0}^{25} p_ip_i = S$ for $j \in \{0,...,25\}$.
The resulting key $k$ will be the closest $C_k$ to $S$.
