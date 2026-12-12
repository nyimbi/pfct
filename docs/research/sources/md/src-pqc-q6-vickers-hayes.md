# Computer Science > Cryptography and Security

[Submitted on 3 Dec 2026]

# Title:Fewer Guesses, Expensive Guesses: The Practical Impact of Grover's Algorithm on Password Cracking

View PDF HTML (experimental)Abstract:Grover's algorithm is widely regarded as a significant threat to password security because it reduces the complexity of unstructured searches from O(N) to O(sqrt(N)), but does this reduction translate directly into faster password-cracking times? Using Grover's algorithm for password guessing requires the implementation and repeated execution of the password-verification function as a reversible, fault-tolerant quantum circuit. This paper analyses the computational and hardware costs that are often overlooked when evaluating the impact Grover's algorithm has on password security. We review published resource estimates for SHA-256 and related primitives, showing that, due to differences in circuit scope, the reporting of gate and depth metrics, and varying optimisation assumptions, direct comparison is not possible. This paper presents a fault-tolerant resource model used to cost each Grover iteration in physical qubits and wall-clock attack time. Under the hardware assumptions and circuit implementations considered, the earliest crossover at which a Grover-based attack outperforms a single classical GPU occurs at a uniform search-space size of 59.5 bits. For a uniform search space of 2^20 candidates, the expected classical brute-force search time on a single GPU is between 8.7 x 10^5 and 5.6 x 10^7 times shorter than the modelled full-depth Grover runtimes. Applying our model to published query estimates for non-uniform password distributions does not overturn the classical runtime advantage in the scenarios considered. These findings demonstrate that Grover's theoretical reduction in search complexity does not necessarily translate into a practical advantage for password cracking, particularly at search-space sizes relevant to human-chosen passwords.

### Additional Features

### References & Citations

Loading...

# Bibliographic and Citation Tools

Bibliographic Explorer

*(What is the Explorer?)*
Connected Papers

*(What is Connected Papers?)*
Litmaps

*(What is Litmaps?)*
scite Smart Citations

*(What are Smart Citations?)*# Code, Data and Media Associated with this Article

alphaXiv

*(What is alphaXiv?)*
CatalyzeX Code Finder for Papers

*(What is CatalyzeX?)*
DagsHub

*(What is DagsHub?)*
Gotit.pub

*(What is GotitPub?)*
Hugging Face

*(What is Huggingface?)*
ScienceCast

*(What is ScienceCast?)*# Demos

# Recommenders and Search Tools

Influence Flower

*(What are Influence Flowers?)*
CORE Recommender

*(What is CORE?)*# arXivLabs: experimental projects with community collaborators

arXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website.

Both individuals and organizations that work with arXivLabs have embraced and accepted our values of openness, community, excellence, and user data privacy. arXiv is committed to these values and only works with partners that adhere to them.

Have an idea for a project that will add value for arXiv's community? **Learn more about arXivLabs**.