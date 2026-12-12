On the practical
cost of Grover for
AES key recovery
Sarah D.
UK NCSC

Aims
• Assess impact of Grover on AES for near-term quantum hardware.

•

Estimate logical implementation and parallelisation overheads on any hardware.
▪ Logical qubit-cycles.

•

Estimate error correction overheads when using planar surface code.
▪ Surface code cycles and physical qubit count.

This information is exempt under the freedom of Information Act 2000(FOIA) and may be exempt under other UK information legislation. Refer any FOIA queries to ncscinfoleg@ncsc.gov.uk. All material is UK Crown copyright ©.

Grover's algorithm
• Quantum algorithm to solve the unstructured search problem.

• Can be applied to key recovery for AES with key size 𝑘.
• Succeeds with high probability after (𝜋/4) 2𝑘 quantum AES queries.
• For AES-128, Grover takes around 264 quantum AES queries compared
with 2127 classical queries for brute force exhaustion.

This information is exempt under the freedom of Information Act 2000(FOIA) and may be exempt under other UK information legislation. Refer any FOIA queries to ncscinfoleg@ncsc.gov.uk. All material is UK Crown copyright ©.

Grover's algorithm
• However, the square-root speed-up headline neglects significant details:

• The cost of quantum AES implementations.
• The fact that the AES queries must be sequential.
• The overheads from quantum error correction.

This information is exempt under the freedom of Information Act 2000(FOIA) and may be exempt under other UK information legislation. Refer any FOIA queries to ncscinfoleg@ncsc.gov.uk. All material is UK Crown copyright ©.

Oracle implementation
• Different implementations optimise for different metrics.

• We use Jang et al. “Quantum analysis of AES”, IACR ePrint 2022/683:
• Minimises (circuit depth)2 x (number of qubits).
AES Key Size

Depth

Qubits

Depth2 x Qubits

128

731

3428

230.8

192

874

3748

231.4

256

1025

4036

232.0

This information is exempt under the freedom of Information Act 2000(FOIA) and may be exempt under other UK information legislation. Refer any FOIA queries to ncscinfoleg@ncsc.gov.uk. All material is UK Crown copyright ©.

Maximum depth

1μs

Cycle time
200ns

1ns

240

12.7 days

2.55 days

18.3 mins

248

8.92 years

1.78 years

3.26 days

256

2,280 years

457 years

2.28 years

264

585,000 years

117,000 years

585 years

Max depth

This information is exempt under the freedom of Information Act 2000(FOIA) and may be exempt under other UK information legislation. Refer any FOIA queries to ncscinfoleg@ncsc.gov.uk. All material is UK Crown copyright ©.

Parallelisation
• Limiting maximum depth limits number of iterations that can be performed.

• Reducing number of iterations by a factor of S reduces success probability by S2.
• Alternatively, we can split the search space into subsets of size N/S2.
• Either way, S2 quantum processors are needed to cover the same search space.
• Overall costs (compute cost x time taken) have increased by a factor of S.

This information is exempt under the freedom of Information Act 2000(FOIA) and may be exempt under other UK information legislation. Refer any FOIA queries to ncscinfoleg@ncsc.gov.uk. All material is UK Crown copyright ©.

Costing Methodology – When Parallelisation Is Required
1. Calculate number of AES iterations per run from the implementation depth and MAX DEPTH choice.
𝐷𝑚𝑎𝑥
𝑁𝑖𝑡𝑒𝑟 =
𝐷𝐴𝐸𝑆
2. Calculate the number of quantum processors needed, i.e. find 𝑆 such that.
𝑁𝑖𝑡𝑒𝑟 =

𝜋
4

2𝑘/2
𝑆

3. Calculate the total number of logical qubits required.
𝑊𝑡𝑜𝑡 = 𝑆𝑊𝐴𝐸𝑆
4. Calculate the cost in terms of number of logical qubit cycles.
−2
4
𝜋
𝑘
𝐶𝑡𝑜𝑡 = 𝑊𝑡𝑜𝑡 𝐷𝑚𝑎𝑥 = 𝑆𝑊𝐴𝐸𝑆 𝐷𝑚𝑎𝑥 = 𝑘/2 𝑁𝑖𝑡𝑒𝑟
𝑊𝐴𝐸𝑆 𝐷𝑚𝑎𝑥 = 2
4
2 𝜋

2 𝐷2 𝑊
𝐴𝐸𝑆 𝐴𝐸𝑆

𝐷𝑚𝑎𝑥

This information is exempt under the freedom of Information Act 2000(FOIA) and may be exempt under other UK information legislation. Refer any FOIA queries to ncscinfoleg@ncsc.gov.uk. All material is UK Crown copyright ©.

AES-128 logical costs
• Using logical qubit-cycles accounts for the non-trivial cost of idle qubits.
Max depth

Grover iterations

Parallel instances

Logical qubits

Logical qubit-cycles

240

230.5

266.3

278.1

2118.1

248

238.5

250.3

262.1

2110.1

256

246.5

234.3

246.1

2102.1

264

254.5

218.3

230.1

294.1

∞

263.7

1

212.7

285.9

This information is exempt under the freedom of Information Act 2000(FOIA) and may be exempt under other UK information legislation. Refer any FOIA queries to ncscinfoleg@ncsc.gov.uk. All material is UK Crown copyright ©.

Quantum error correction
• Important to distinguish between perfect logical qubits and noisy physical qubits.

• Logical qubits are built from many physical qubits using quantum error correction.
• The planar surface code is currently the best studied QEC scheme.
• Exponentially suppresses errors as code distance d increase.
• Uses 2d2 – 1 physical qubits to produce one logical qubit.

This information is exempt under the freedom of Information Act 2000(FOIA) and may be exempt under other UK information legislation. Refer any FOIA queries to ncscinfoleg@ncsc.gov.uk. All material is UK Crown copyright ©.

Quantum error correction
• All error correction schemes have quantum gates that cannot be applied directly.

• These can instead be applied by producing “magic states”, which can be
combined with basic gates to produce the desired non-basic gate.
• Creating high accuracy magic states will be done via magic state distillation,
which creates them by combining many lower accuracy states.
• Magic state distillation requires additional quantum hardware, known as magic
state factories or distilleries.
This information is exempt under the freedom of Information Act 2000(FOIA) and may be exempt under other UK information legislation. Refer any FOIA queries to ncscinfoleg@ncsc.gov.uk. All material is UK Crown copyright ©.

AES-128 surface code costs

10-4 physical error
Maximum depth

10-6 physical error

Physical qubits

Surface code
cycles

Physical qubits

Surface code
cycles

240

297.1

2128.7

291.6

2125.0

248

281.7

2120.9

276.7

2117.4

256

266.3

2112.8

262.9

2111.5

264

251.1

2105.3

248.1

2104.2

This information is exempt under the freedom of Information Act 2000(FOIA) and may be exempt under other UK information legislation. Refer any FOIA queries to ncscinfoleg@ncsc.gov.uk. All material is UK Crown copyright ©.

AES-128 overheads
•

Logical implementation:

31 bits

•

Parallelisation:

8 - 32 bits

(depending on maximum depth)

•

Error correction:

6 - 10 bits

(depending on physical error rate)

▪ Distillation:

1 - 3 bits

(included in error correction overhead)

These are not entirely independent: less parallelisation needs more error correction.
This information is exempt under the freedom of Information Act 2000(FOIA) and may be exempt under other UK information legislation. Refer any FOIA queries to ncscinfoleg@ncsc.gov.uk. All material is UK Crown copyright ©.

Potential cost reductions
•

Smaller AES implementations.

•

Faster cycle times.

•

Better physical error rates.

•

More efficient error correcting codes.

This information is exempt under the freedom of Information Act 2000(FOIA) and may be exempt under other UK information legislation. Refer any FOIA queries to ncscinfoleg@ncsc.gov.uk. All material is UK Crown copyright ©.

Conclusions
• The practical security impact of Grover with existing techniques on plausible
near-term quantum hardware is limited.
▪ Bounding the length of time an adversary is prepared to wait introduces
unavoidable overheads from parallelisation.
▪ Error correction adds further overheads, but these are less significant.
▪ Early post-quantum migration efforts should focus on traditional public-key
algorithms.
This information is exempt under the freedom of Information Act 2000(FOIA) and may be exempt under other UK information legislation. Refer any FOIA queries to ncscinfoleg@ncsc.gov.uk. All material is UK Crown copyright ©.

Thank you.

AES-128: Physical qubits

This information is exempt under the freedom of Information Act 2000(FOIA) and may be exempt under other UK information legislation. Refer any FOIA queries to ncscinfoleg@ncsc.gov.uk. All material is UK Crown copyright ©.

AES-128: Surface code cycles

This information is exempt under the freedom of Information Act 2000(FOIA) and may be exempt under other UK information legislation. Refer any FOIA queries to ncscinfoleg@ncsc.gov.uk. All material is UK Crown copyright ©.

