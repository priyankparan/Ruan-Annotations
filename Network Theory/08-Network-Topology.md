---
subject: "Network Theory"
topic: 8
status: figures-pending
tags:
  - ec
  - network-theory
---

[[INDEX|← Syllabus]] | [[07-Three-Phase-Circuits|← Previous]] | [[09-Transient-Analysis|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 8. Network Topology

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Network Topology))
    Graph Theory Fundamentals
      Network Graph and Oriented Graph
      Nodes Branches Degree
      Path Loop Connected Graph
      Planar vs Non-Planar Graphs
      Subgraph and Complete Graph
    Trees and Cotrees
      Tree Twigs and Links
      Cotree
      Rank N-1 and Nullity B-N+1
      Fundamental Tree Properties
    Matrices of a Graph
      Complete and Reduced Incidence Matrix A
      Loop and Fundamental Loop Matrix Bf
      Cut-Set and Fundamental Cut-Set Matrix Qf
      Orthogonality Relations ABfT eq 0
    Topological Network Equations
      KCL and KVL in Matrix Form
      Tie-Set Loop Analysis
      Cut-Set Node-Pair Analysis
      Branch and Loop-Node Matrices with Sources
    Graph Duality and Counting Trees
      Dual Graphs and Matrix Duality
      Kirchhoffs Matrix Tree Theorem det AAT
```

---

## 8.1 Graph Theory Fundamentals

**Network topology** (linear graph theory applied to circuits) separates the **geometric interconnection structure** of an electrical network from the specific electrical nature ($R, L, C$, or sources) of its elements. By representing every two-terminal element as a simple line segment (**branch**) and every junction as a point (**node**), graph theory provides systematic matrix formulations for KCL and KVL capable of solving arbitrarily large planar or non-planar networks on digital computers.

### 8.1.1 Network graph and oriented graph

* **Linear Graph ($\mathcal{G}$):** Obtained from an electrical network by replacing every passive or active two-terminal branch with a simple line segment (edge) and every connection point with a dot (vertex/node), while deactivating independent sources conceptually (ideal voltage sources become short circuits merging their end nodes; ideal current sources become open circuits removed from the graph) or retaining general composite branches.
* **Oriented (Directed) Graph:** A graph in which every branch $k$ ($k = 1, 2, \dots, B$) is assigned an arbitrary reference **orientation arrow** indicating the assumed positive direction of branch current $i_k$ and positive voltage drop $v_k$ (tail = `+`, head = `-` under the passive sign convention).

### 8.1.2 Nodes, branches, degree of a node

* **Nodes ($N$):** Total number of vertices in the graph.
* **Branches ($B$):** Total number of edges in the graph.
* **Degree of a Node ($d_i$):** The number of branches incident to (touching) node $i$. A self-loop (a branch starting and ending at the same node) contributes $2$ to the node's degree. By the **Handshaking Lemma**, the sum of degrees of all $N$ nodes equals twice the total number of branches:
  $$\sum_{i=1}^{N} d_i = 2B$$

### 8.1.3 Path, loop, and connected graph

* **Path:** An alternating sequence of distinct nodes and branches connecting a starting node to an ending node without traversing any node or branch more than once.
* **Loop (Circuit / Closed Path):** A closed path in which the starting node and ending node coincide, and every intermediate node along the path has degree $2$ within the subgraph.
* **Connected Graph:** A graph in which there exists at least one path between **every pair of nodes**. A graph consisting of $P$ separate isolated components has $P$ connected parts ($P = 1$ for a connected graph).

### 8.1.4 Planar and non-planar graphs

* **Planar Graph:** A graph that can be drawn on a flat two-dimensional plane such that **no two branches cross each other** except at common nodes.
* **Non-Planar Graph:** A graph that cannot be drawn in a plane without branch crossings. By **Kuratowski's Theorem**, a graph is non-planar if and only if it contains a subgraph homeomorphic to either the **complete 5-node graph ($K_5$)** or the **complete bipartite utility graph ($K_{3,3}$)**. Non-planar networks cannot use mesh analysis and do not possess planar dual graphs.


![Figure 8.6](./assets/Figure-8.6.png)
> *Figure 8.6: Comparison of planar graphs versus Kuratowski's fundamental non-planar graphs $K_5$ (complete 5-vertex graph) and $K_{3,3}$ (utility graph).*

### 8.1.5 Subgraph and complete graph

* **Subgraph ($\mathcal{G}_s$):** A subset of nodes and branches belonging to a parent graph $\mathcal{G}$ ($\mathcal{G}_s \subseteq \mathcal{G}$). A **proper subgraph** contains strictly fewer branches or nodes than $\mathcal{G}$.
* **Complete Graph ($K_N$):** A simple graph with $N$ nodes in which **every pair of distinct nodes is connected by exactly one branch**, containing $B = \binom{N}{2} = \frac{N(N-1)}{2}$ branches, with every node having degree $N - 1$.

![Figure 8.1](./assets/Figure-8.1.png)
> *Figure 8.1: (a) An electrical network and its corresponding oriented linear graph ($N = 4, B = 6$), and (b) Kuratowski's two fundamental non-planar graphs: the complete graph $K_5$ and the bipartite graph $K_{3,3}$.*

---

## 8.2 Trees and Cotrees

### 8.2.1 Tree, twigs, and links

For a connected graph $\mathcal{G}$ with $N$ nodes and $B$ branches:
* **Tree ($\mathcal{T}$):** A connected subgraph of $\mathcal{G}$ that contains **all $N$ nodes** of $\mathcal{G}$ but contains **no closed loops**.
* **Twigs (Tree Branches):** The branches belonging to a chosen tree $\mathcal{T}$. Every tree of a connected $N$-node graph contains **exactly $N - 1$ twigs**.
* **Links (Chords):** The remaining branches of $\mathcal{G}$ that are **not** part of the chosen tree $\mathcal{T}$.

### 8.2.2 Cotree

* **Cotree ($\overline{\mathcal{T}}$):** The complement of a tree $\mathcal{T}$ in $\mathcal{G}$—consisting of all $B - (N - 1) = B - N + 1$ **links** (and their incident nodes). A cotree is generally *not* connected and *may* contain loops.

### 8.2.3 Number of trees in a graph

A single connected graph generally possesses **many distinct valid trees** (for instance, a complete graph $K_N$ has $N^{N-2}$ distinct spanning trees by Cayley's formula: $3$ trees for $K_3$, $16$ trees for $K_4$, and $125$ trees for $K_5$).


![Figure 8.7](./assets/Figure-8.7.png)
> *Figure 8.7: Complete enumeration of all spanning trees of a 4-node connected graph alongside its cotree links.*

### 8.2.4 Rank of a graph and number of twigs and links

For a general graph with $N$ nodes, $B$ branches, and $P$ separate connected parts ($P = 1$ for a connected graph):
1. **Rank ($R$) = Number of Twigs ($T$) = Number of Independent KCL (Cut-Set) Equations:**
   $$R = T = N - P \qquad (= N - 1 \text{ for a connected graph})$$
2. **Nullity ($M$ / Cyclomatic Number) = Number of Links ($L$) = Number of Independent KVL (Tie-Set / Loop) Equations:**
   $$M = L = B - R = B - N + P \qquad (= B - N + 1 \text{ for a connected graph})$$

Notice that $T + L = (N - 1) + (B - N + 1) = B$, partitioning all $B$ branches into two disjoint sets.

### 8.2.5 Fundamental tree properties

1. There is a **unique simple path** between any two nodes in a tree $\mathcal{T}$.
2. Adding **any single link** from the cotree $\overline{\mathcal{T}}$ to a tree $\mathcal{T}$ creates **exactly one unique closed loop** (called a **fundamental loop** or **tie-set**) formed by that single link plus a unique path of twigs.
3. Removing **any single twig** from a tree $\mathcal{T}$ disconnects the tree into two disjoint node subsets, defining a **unique fundamental cut-set** consisting of that single twig plus a unique set of links.

![Figure 8.2](./assets/Figure-8.2.png)
> *Figure 8.2: Decomposition of a 4-node, 6-branch oriented graph into a chosen spanning tree $\mathcal{T}$ ($N - 1 = 3$ solid twigs) and its complementary cotree $\overline{\mathcal{T}}$ ($B - N + 1 = 3$ dashed links).*

---

## 8.3 Matrices of a Graph

Three fundamental topological incidence matrices translate the geometric connectivity of an oriented graph into linear algebra.

### 8.3.1 Incidence matrix

The **Complete (All-Node) Incidence Matrix** $\mathbf{A}_a = [a_{ij}]$ is an $N \times B$ matrix (rows = all $N$ nodes, columns = all $B$ branches) whose entries are defined by branch orientation relative to node $i$:

$$
a_{ij} = \begin{cases}
+1, & \text{if branch } j \text{ is incident to node } i \text{ and oriented } \mathbf{away\ from} \text{ (leaving) node } i \\
-1, & \text{if branch } j \text{ is incident to node } i \text{ and oriented } \mathbf{toward} \text{ (entering) node } i \\
0, & \text{if branch } j \text{ is not incident to node } i
\end{cases}
$$

* **Column Sum Property:** Every column of $\mathbf{A}_a$ has **exactly one $+1$ and one $-1$** (with all other entries $0$), so the sum of every column is identically $0$. Hence, the $N$ rows of $\mathbf{A}_a$ are linearly dependent, and $\operatorname{rank}(\mathbf{A}_a) = N - 1$.

### 8.3.2 Reduced incidence matrix

Deleting any single row (corresponding to the chosen **reference / ground node**) from $\mathbf{A}_a$ yields the $(N - 1) \times B$ **Reduced Incidence Matrix** $\mathbf{A}$, which has full row rank $N - 1$:
* Partitioning the columns of $\mathbf{A}$ into $(N - 1)$ **twigs** ($\mathbf{A}_t$) followed by $(B - N + 1)$ **links** ($\mathbf{A}_\ell$) writes $\mathbf{A} = \begin{bmatrix} \mathbf{A}_t & \mathbf{A}_\ell \end{bmatrix}$, where the $(N - 1) \times (N - 1)$ twig submatrix $\mathbf{A}_t$ is **always nonsingular** ($\det \mathbf{A}_t = \pm 1$).


![Figure 8.8](./assets/Figure-8.8.png)
> *Figure 8.8: Oriented network graph with labeled nodes and branches alongside its complete node-branch incidence matrix $\\mathbf{A}$ and reduced incidence matrix $\\mathbf{A}_r$.*

### 8.3.3 Loop (circuit) matrix

For a graph with $K$ total possible loops, the **Complete Loop Matrix** $\mathbf{B}_a = [b_{ij}]$ ($K \times B$) assigns each loop $i$ an arbitrary orientation and sets $b_{ij} = +1$ if branch $j$ is in loop $i$ with the same orientation, $-1$ if opposite, and $0$ if absent.

### 8.3.4 Fundamental loop matrix (tie-set)

Selecting a specific tree $\mathcal{T}$ with $L = B - N + 1$ links defines $L$ **fundamental loops (tie-sets)**, where each fundamental loop $i$ is formed by **link $i$ alone** plus the unique twig path closing that loop, and takes its orientation from **link $i$**:

$$
b_{ij} = \begin{cases}
+1, & \text{if branch } j \text{ is in fundamental loop } i \text{ with the } \mathbf{same} \text{ orientation as link } i \\
-1, & \text{if branch } j \text{ is in fundamental loop } i \text{ with } \mathbf{opposite} \text{ orientation to link } i \\
0, & \text{if branch } j \text{ is not in fundamental loop } i
\end{cases}
$$

Ordering the $B$ columns as **$T$ twigs first, followed by $L$ links**, the $(B - N + 1) \times B$ **Fundamental Loop (Tie-Set) Matrix** $\mathbf{B}_f$ partitions cleanly with an identity submatrix $\mathbf{U}_L$ under the links:

$$
\mathbf{B}_f = \begin{bmatrix} \mathbf{B}_{ft} & \mathbf{U}_L \end{bmatrix}
$$

where $\mathbf{B}_{ft}$ is $L \times T$ and $\mathbf{U}_L$ is the $L \times L$ identity matrix.

### 8.3.5 Cut-set matrix

A **cut-set** is a minimal set of branches whose removal from a connected graph divides the graph into **two separate disconnected parts** (increasing the number of connected components from $1$ to $2$), such that restoring any single removed branch reconnects the graph. Every cut-set carries an orientation pointing from one separated node group to the other.

### 8.3.6 Fundamental cut-set matrix

Selecting a tree $\mathcal{T}$ with $T = N - 1$ twigs defines $T$ **fundamental cut-sets (f-cut-sets)**, where each f-cut-set $i$ contains **exactly one twig $i$** plus the unique set of links bridging the two node groups separated by cutting twig $i$, and takes its orientation from **twig $i$**:

$$
q_{ij} = \begin{cases}
+1, & \text{if branch } j \text{ is in f-cut-set } i \text{ with the } \mathbf{same} \text{ orientation as twig } i \\
-1, & \text{if branch } j \text{ is in f-cut-set } i \text{ with } \mathbf{opposite} \text{ orientation to twig } i \\
0, & \text{if branch } j \text{ is not in f-cut-set } i
\end{cases}
$$

Ordering the $B$ columns as **$T$ twigs first, followed by $L$ links**, the $(N - 1) \times B$ **Fundamental Cut-Set Matrix** $\mathbf{Q}_f$ partitions cleanly with an identity submatrix $\mathbf{U}_T$ under the twigs:

$$
\mathbf{Q}_f = \begin{bmatrix} \mathbf{U}_T & \mathbf{Q}_{f\ell} \end{bmatrix}
$$

where $\mathbf{U}_T$ is the $T \times T$ identity matrix and $\mathbf{Q}_{f\ell}$ is $T \times L$.

![Figure 8.3](./assets/Figure-8.3.png)
> *Figure 8.3: Construction of (a) a fundamental loop (tie-set) defined by a single link plus twigs, and (b) a fundamental cut-set defined by cutting a single twig plus bridging links.*

### 8.3.7 Relationships among the three matrices

When all three matrices ($\mathbf{A}, \mathbf{B}_f, \mathbf{Q}_f$) use the **exact same column ordering** ($T$ twigs followed by $L$ links):

1. **Orthogonality of Incidence and Loop Matrices:**
   $$\mathbf{A}\,\mathbf{B}_f^T = \mathbf{0} \qquad \Longleftrightarrow \qquad \mathbf{B}_f\,\mathbf{A}^T = \mathbf{0}$$
   *(Expanding* $\begin{bmatrix} \mathbf{A}_t & \mathbf{A}_\ell \end{bmatrix} \begin{bmatrix} \mathbf{B}_{ft}^T \\ \mathbf{U}_L \end{bmatrix} = \mathbf{A}_t \mathbf{B}_{ft}^T + \mathbf{A}_\ell = \mathbf{0}$ *gives* $\mathbf{B}_{ft} = -(\mathbf{A}_t^{-1}\mathbf{A}_\ell)^T$*.)*
2. **Orthogonality of Cut-Set and Loop Matrices:**
   $$\mathbf{Q}_f\,\mathbf{B}_f^T = \mathbf{0} \qquad \Longleftrightarrow \qquad \mathbf{B}_f\,\mathbf{Q}_f^T = \mathbf{0}$$
   Expanding $\begin{bmatrix} \mathbf{U}_T & \mathbf{Q}_{f\ell} \end{bmatrix} \begin{bmatrix} \mathbf{B}_{ft}^T \\ \mathbf{U}_L \end{bmatrix} = \mathbf{B}_{ft}^T + \mathbf{Q}_{f\ell} = \mathbf{0}$ reveals a remarkable direct identity between the non-identity submatrices:
   $$\mathbf{Q}_{f\ell} = -\mathbf{B}_{ft}^T \qquad \Longleftrightarrow \qquad \mathbf{B}_{ft} = -\mathbf{Q}_{f\ell}^T$$
3. **Relation Between Fundamental Cut-Set Matrix and Reduced Incidence Matrix:**
   $$\mathbf{Q}_f = \mathbf{A}_t^{-1}\mathbf{A} = \begin{bmatrix} \mathbf{U}_T & \mathbf{A}_t^{-1}\mathbf{A}_\ell \end{bmatrix}$$

> [!important] Key Fact
> Knowing **either** $\mathbf{B}_f = [\mathbf{B}_{ft}\ \ \mathbf{U}_L]$ **or** $\mathbf{Q}_f = [\mathbf{U}_T\ \ \mathbf{Q}_{f\ell}]$ immediately gives the other without inspecting the graph again, simply by transposing and negating the off-diagonal block: $\mathbf{Q}_{f\ell} = -\mathbf{B}_{ft}^T$!

---

## 8.4 Network Equations from Topology

Let $\mathbf{v}_b$ ($B \times 1$) and $\mathbf{i}_b$ ($B \times 1$) denote the vectors of all $B$ branch voltages and branch currents, $\mathbf{e}_n$ ($(N-1) \times 1$) denote node-to-reference voltages, $\mathbf{v}_t$ ($T \times 1$) denote twig voltages, and $\mathbf{i}_\ell$ ($L \times 1$) denote link (loop) currents.

### 8.4.1 KCL and KVL in matrix form

* **Kirchhoff's Current Law (KCL):**
  1. In terms of reduced incidence matrix $\mathbf{A}$: $\mathbf{A}\,\mathbf{i}_b = \mathbf{0}$
  2. In terms of fundamental cut-set matrix $\mathbf{Q}_f$: $\mathbf{Q}_f\,\mathbf{i}_b = \mathbf{0}$
  3. Expressing all $B$ branch currents in terms of the $L$ independent **link currents** $\mathbf{i}_\ell$:
     $$\mathbf{i}_b = \mathbf{B}_f^T\,\mathbf{i}_\ell$$
* **Kirchhoff's Voltage Law (KVL):**
  1. In terms of fundamental loop matrix $\mathbf{B}_f$: $\mathbf{B}_f\,\mathbf{v}_b = \mathbf{0}$
  2. Expressing all $B$ branch voltages in terms of the $(N-1)$ **node voltages** $\mathbf{e}_n$:
     $$\mathbf{v}_b = \mathbf{A}^T\,\mathbf{e}_n$$
  3. Expressing all $B$ branch voltages in terms of the $T$ independent **twig voltages** $\mathbf{v}_t$:
     $$\mathbf{v}_b = \mathbf{Q}_f^T\,\mathbf{v}_t$$

### 8.4.2 Tie-set analysis (loop analysis)

**Derivation of the Loop Impedance Matrix Equation:**
Consider a general branch $k$ modeled in Thévenin form with passive impedance $Z_k$ in series with an independent voltage source $V_{sk}$ (or current source converted/included via source vectors $\mathbf{V}_s, \mathbf{I}_s$). The branch voltage-current constitutive relation in matrix form is:

$$\mathbf{v}_b = \mathbf{Z}_b\,\mathbf{i}_b + \mathbf{V}_s - \mathbf{Z}_b\,\mathbf{I}_s$$

Premultiplying both sides by the fundamental loop matrix $\mathbf{B}_f$ and applying KVL ($\mathbf{B}_f\,\mathbf{v}_b = \mathbf{0}$):

$$\mathbf{0} = \mathbf{B}_f\,\mathbf{Z}_b\,\mathbf{i}_b + \mathbf{B}_f(\mathbf{V}_s - \mathbf{Z}_b\,\mathbf{I}_s)$$

Substituting $\mathbf{i}_b = \mathbf{B}_f^T\,\mathbf{i}_\ell$ yields the general **Tie-Set (Fundamental Loop) Matrix Equation**:

$$\big(\mathbf{B}_f\,\mathbf{Z}_b\,\mathbf{B}_f^T\big)\mathbf{i}_\ell = \mathbf{B}_f(\mathbf{Z}_b\,\mathbf{I}_s - \mathbf{V}_s) \qquad \Longleftrightarrow \qquad \mathbf{Z}_{\text{loop}}\,\mathbf{i}_\ell = \mathbf{E}_{\text{loop}}$$

where $\mathbf{Z}_{\text{loop}} = \mathbf{B}_f\,\mathbf{Z}_b\,\mathbf{B}_f^T$ is the $L \times L$ **loop impedance matrix**.

### 8.4.3 Cut-set analysis (node-pair analysis)

**Derivation of the Cut-Set Admittance Matrix Equation:**
Write the branch current-voltage relation in Norton admittance form:

$$\mathbf{i}_b = \mathbf{Y}_b\,\mathbf{v}_b + \mathbf{I}_s - \mathbf{Y}_b\,\mathbf{V}_s$$

Premultiplying both sides by the fundamental cut-set matrix $\mathbf{Q}_f$ and applying KCL ($\mathbf{Q}_f\,\mathbf{i}_b = \mathbf{0}$):

$$\mathbf{0} = \mathbf{Q}_f\,\mathbf{Y}_b\,\mathbf{v}_b + \mathbf{Q}_f(\mathbf{I}_s - \mathbf{Y}_b\,\mathbf{V}_s)$$

Substituting $\mathbf{v}_b = \mathbf{Q}_f^T\,\mathbf{v}_t$ yields the general **Fundamental Cut-Set (Node-Pair) Matrix Equation**:

$$\big(\mathbf{Q}_f\,\mathbf{Y}_b\,\mathbf{Q}_f^T\big)\mathbf{v}_t = \mathbf{Q}_f(\mathbf{Y}_b\,\mathbf{V}_s - \mathbf{I}_s) \qquad \Longleftrightarrow \qquad \mathbf{Y}_{\text{cut}}\,\mathbf{v}_t = \mathbf{J}_{\text{cut}}$$

where $\mathbf{Y}_{\text{cut}} = \mathbf{Q}_f\,\mathbf{Y}_b\,\mathbf{Q}_f^T$ is the $T \times T$ **cut-set admittance matrix** (and replacing $\mathbf{Q}_f \to \mathbf{A}$ and $\mathbf{v}_t \to \mathbf{e}_n$ yields the standard **nodal admittance matrix equation** $(\mathbf{A}\,\mathbf{Y}_b\,\mathbf{A}^T)\mathbf{e}_n = \mathbf{A}(\mathbf{Y}_b\,\mathbf{V}_s - \mathbf{I}_s)$).


![Figure 8.4](./assets/Figure-8.4.png)
> *Figure 8.4: Oriented network graph partitioned into tree twigs (solid) and cotree links (dashed) illustrating fundamental tie-set loop currents and fundamental cut-set node-pair voltages.*

### 8.4.4 Branch impedance and admittance matrices

* **Branch Impedance Matrix ($\mathbf{Z}_b$):** A $B \times B$ diagonal matrix $\operatorname{diag}(Z_1, Z_2, \dots, Z_B)$ for uncoupled branches (containing off-diagonal terms $\pm j\omega M_{jk}$ when mutual inductance exists between branches $j$ and $k$).
* **Branch Admittance Matrix ($\mathbf{Y}_b$):** The $B \times B$ inverse $\mathbf{Y}_b = \mathbf{Z}_b^{-1} = \operatorname{diag}(Y_1, Y_2, \dots, Y_B)$.

### 8.4.5 Loop impedance matrix and node admittance matrix

| Matrix Formulation | Topological Matrix Used | System Matrix | Unknown Vector ($1 \times 1$) | Matrix Size |
| :--- | :--- | :--- | :--- | :--- |
| **Tie-Set (Loop) Analysis** | Fundamental Loop $\mathbf{B}_f$ | $\mathbf{Z}_{\text{loop}} = \mathbf{B}_f\,\mathbf{Z}_b\,\mathbf{B}_f^T$ | Link currents $\mathbf{i}_\ell$ | $(B - N + 1) \times (B - N + 1)$ |
| **Cut-Set Analysis** | Fundamental Cut-Set $\mathbf{Q}_f$ | $\mathbf{Y}_{\text{cut}} = \mathbf{Q}_f\,\mathbf{Y}_b\,\mathbf{Q}_f^T$ | Twig voltages $\mathbf{v}_t$ | $(N - 1) \times (N - 1)$ |
| **Nodal Analysis** | Reduced Incidence $\mathbf{A}$ | $\mathbf{Y}_{\text{node}} = \mathbf{A}\,\mathbf{Y}_b\,\mathbf{A}^T$ | Node voltages $\mathbf{e}_n$ | $(N - 1) \times (N - 1)$ |

*(When all passive elements are bilateral with no dependent sources, $\mathbf{Z}_b$ and $\mathbf{Y}_b$ are symmetric, guaranteeing that $\mathbf{Z}_{\text{loop}}$, $\mathbf{Y}_{\text{cut}}$, and $\mathbf{Y}_{\text{node}}$ are all symmetric matrices.)*

### 8.4.6 Networks with sources

In automated topological analysis, ideal independent voltage sources are placed in **twigs** (so their twig voltages are immediately known, reducing the number of unknown twig variables in cut-set analysis) and ideal independent current sources are placed in **links** (so their link currents are immediately known, reducing the number of unknown link currents in tie-set analysis)—forming a **proper tree**.

---

## 8.5 Duality in Graph Theory

### 8.5.1 Dual graphs

Two planar connected graphs $\mathcal{G}$ (with $N$ nodes, $B$ branches, and $M = B - N + 1$ meshes) and $\mathcal{G}^*$ (with $N^*$ nodes, $B^*$ branches, and $M^*$ meshes) are **topological duals** if:

$$B^* = B, \qquad N^* = M + 1 = B - N + 2, \qquad M^* = N - 1$$

Every mesh of $\mathcal{G}$ corresponds one-to-one with a non-reference node of $\mathcal{G}^*$, every twig of a tree $\mathcal{T}$ in $\mathcal{G}$ corresponds to a **link** of the dual cotree $\overline{\mathcal{T}^*}$ in $\mathcal{G}^*$, and every link of $\overline{\mathcal{T}}$ in $\mathcal{G}$ corresponds to a **twig** of $\mathcal{T}^*$ in $\mathcal{G}^*$.


![Figure 8.5](./assets/Figure-8.5.png)
> *Figure 8.5: Graphical construction of a dual graph from a planar network graph by placing vertices inside each mesh and an outer reference vertex, then drawing dual branches across each original edge.*

### 8.5.2 Duality relations among matrices

With consistent branch numbering between planar dual graphs $\mathcal{G}$ and $\mathcal{G}^*$:

$$\mathbf{A}^* = \mathbf{B}_{\text{mesh}}, \qquad \mathbf{B}_f^* = \mathbf{Q}_f, \qquad \mathbf{Q}_f^* = \mathbf{B}_f$$

Consequently, the tie-set equations of $\mathcal{G}$ ($\mathbf{B}_f \mathbf{Z}_b \mathbf{B}_f^T \mathbf{i}_\ell = \mathbf{E}_{\text{loop}}$) map identically into the cut-set equations of $\mathcal{G}^*$ ($\mathbf{Q}_f^* \mathbf{Y}_b^* {\mathbf{Q}_f^*}^T \mathbf{v}_t^* = \mathbf{J}_{\text{cut}}^*$).

---

## 8.6 Counting Trees

Determining the exact number of distinct spanning trees $\tau(\mathcal{G})$ in a connected graph is a classical topological problem solved directly using the reduced incidence matrix.

### 8.6.1 Counting using Kirchhoff's matrix tree theorem

* **Kirchhoff's Matrix-Tree Theorem (1847):** For any connected graph $\mathcal{G}$ with $N$ nodes and $(N - 1) \times B$ reduced incidence matrix $\mathbf{A}$, the total number of distinct spanning trees $\tau(\mathcal{G})$ equals the determinant of the $(N - 1) \times (N - 1)$ matrix product $\mathbf{A}\,\mathbf{A}^T$:
  $$\tau(\mathcal{G}) = \det\big(\mathbf{A}\,\mathbf{A}^T\big)$$
  *(Note: The $(N-1) \times (N-1)$ matrix $\mathbf{L}_{\text{red}} = \mathbf{A}\,\mathbf{A}^T$ is the **reduced graph Laplacian matrix**, whose diagonal entry $(i, i)$ equals the degree $d_i$ of node $i$, and whose off-diagonal entry $(i, j)$ equals minus the number of parallel branches connecting nodes $i$ and $j$!)*

### 8.6.2 Counting using the incidence matrix

**Proof via the Binet-Cauchy Theorem:**
By the **Binet-Cauchy theorem** for multiplying an $(N - 1) \times B$ matrix $\mathbf{A}$ by a $B \times (N - 1)$ matrix $\mathbf{A}^T$, $\det(\mathbf{A}\,\mathbf{A}^T)$ equals the sum of the squares of the determinants of all $\binom{B}{N - 1}$ square $(N - 1) \times (N - 1)$ submatrices $\mathbf{A}_k$ formed by selecting $(N - 1)$ columns of $\mathbf{A}$:

$$\det\big(\mathbf{A}\,\mathbf{A}^T\big) = \sum_{k=1}^{\binom{B}{N-1}} \big(\det \mathbf{A}_k\big)^2$$

Because $\mathbf{A}$ is a **totally unimodular** node-branch incidence matrix:
* If the selected $(N - 1)$ branches form a **valid spanning tree**, then $\det \mathbf{A}_k = \pm 1 \implies (\det \mathbf{A}_k)^2 = 1$.
* If the selected $(N - 1)$ branches contain a **closed loop** (not a tree), the columns of $\mathbf{A}_k$ are linearly dependent, so $\det \mathbf{A}_k = 0 \implies (\det \mathbf{A}_k)^2 = 0$.

Summing over all combinations of $(N - 1)$ branches therefore counts **every valid spanning tree exactly once**!

---

[[INDEX|← Syllabus]] | [[07-Three-Phase-Circuits|← Previous]] | [[09-Transient-Analysis|Next →]]