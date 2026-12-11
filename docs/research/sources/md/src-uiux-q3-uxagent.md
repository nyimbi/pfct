# UXAgent: A System for Simulating Usability Testing of Web Design with LLM Agents

###### Abstract.

Usability testing is a fundamental research method that user experience (UX) researchers use to evaluate and iterate a web design, but how to evaluate and iterate the usability testing study design itself? Recent advances in Large Language Model-simulated Agent (LLM Agent) research inspired us to design UXAgent to support UX researchers in evaluating and reiterating their usability testing study design before they conduct the real human-subject study. Our system features a Persona Generator module, an LLM Agent module, and a Universal Browser Connector module to automatically generate thousands of simulated users to interactively test the target website. The system also provides an Agent Interview Interface and a Video Replay Interface so that the UX researchers can easily review and analyze the generated qualitative and quantitative log data. Through a heuristic evaluation, five UX researcher participants praised the innovation of our system but also expressed concerns about the future of LLM Agent usage in UX studies.

###### Keywords:

Usability Testing, User Simulation, LLM Agent, Web Testing, UX## 1. Introduction

Usability testing is a fundamental research method for evaluating the user experience (UX) of a new feature or a new webpage design (Shaw, 1996). Typically, the UX researcher (or a UI/UX designer, product manager, etc.) leads the design and execution of a usability testing study: they start with a new feature or web design, and then they need to come up with a UX study design (e.g., A/B testing and the user tasks), recruit participants, execute the study, monitor, and analyze the data. However, the current process of conducting usability testing often faces challenges, especially in the study design stage and the study execution stage (Følstad et al., 2012; Hertzum and Jacobsen, 2003; Kuang et al., 2022; Nørgaard and Hornbæk, 2006). In the study design stage, researchers often focus on collecting early feedback on new feature design to iterate the feature, but the study design itself is unevaluated (Shaw, 1996). If flaws of the study design are revealed until the study execution, the cost is substantial: participants are limited and valuable resources, especially when designing for the less-represented populations (e.g., older adults), so a UX practitioner in a company may not have a second chance to run the study or even little room for early iteration of the study design itself.

To alleviate this issue, researchers have practiced using pilot study sessions (Decker-Maurer, 2012) or empathy-based research methods (Särkelä and Suoranta, 2020): Researchers often conduct a couple of pilot study sessions before the actual usability testing execution to test the validity and expose the flaws of the study design, but these pilot sessions are time-consuming and their data are not considered valid test data (Decker-Maurer, 2012); Researchers sometimes also apply an empathy-based research method that attempts to put themselves in the shoes of their target users, especially when designing and studying for an underrepresented user population (Särkelä and Suoranta, 2020). However, this method is inherently limited: researchers may fail to accurately represent the target population and may unintentionally introduce bias (Wharton et al., 1992). These limitations highlight the need for novel methods and systems that can offer early feedback on the study design as well as on the feature designs to support UX researchers.

With the advancement of Large-Language Models (LLMs), some researchers have prompted LLMs to act as autonomous agents (i.e., LLM Agent) that can perceive the environment and generate human-like actions to interact with the environment (Wang et al., 2024). For example, researchers have successfully empowered LLM Agents to simulate a group of 25 human agents living in a village (Park et al., 2023), replicate participants in a social science study (Park et al., 2024; Schmidgall et al., 2024; Lee et al., [n. d.]; Gurcan, 2024), act as patients and clinicians in a hospital (Li et al., 2024b), and behave as programmers for a software development company (Qian et al., 2024). The LLM agent research advances inspire us that: if we can simulate diverse user behaviors and perspectives with an LLM agent that serves as surrogates for real human subject participants, then these surrogates can interact with real-world web environments and produce rich usability testing data. Such data can support UX researchers to analyze and identify potential flaws in their study design before conducting real user studies, as well as offer UX researchers early feedback for feature designs.

Recently, a few LLM Agent-based systems (e.g., WebAgent (Gur et al., 2023), WebVoyager (He et al., 2024), etc.) have explored simulating human interaction behaviors with a web-based system.
For example, ReAct (Yao et al., 2023) can generate both reasoning and action trace and simulate human customers on WebShop (Yao et al., 2022), a commonly used sandbox environment for e-commerce platforms.
Another example is Computer-Using Agent systems such as OpenAI Operator11
1
https://openai.com/index/introducing-operator/ and Claude’s Computer-use API22
2
https://www.anthropic.com/news/3-5-models-and-computer-use that can complete everyday tasks in computer environments.
However, these systems fall short of our use case: we need an LLM Agent to be able to operate with the real-world and dynamically changing web environments, to think (generate reasons) as human users do, and to interact with the web system within a human-like responsive time interval.
The aforementioned LLM Agent systems either (1) are restricted to a sandbox simulation instead of a real-world complex web system (e.g., ReAct (Yao et al., 2023)), (2) rely on complex and heavy reasoning architectures that hinder real-time responsiveness with the web (e.g., (Ma et al., 2024; He et al., 2024; Gur et al., 2023)), or (3) do not have the reasoning depth so the simulated behavior trace output is too simple in comparison to real-human’s actions (Sodhi et al., 2024).
These challenges call for a new LLM Agent architecture design that can balance the reasoning capabilities with interaction speed when meeting complex and diverse real-world web systems.

In this work, we propose UXAgent, a system that can generate LLM Agents as usability testing participants at scale and run simulated interactions with a given real-world web environment to collect simulated user behavioral data. The UX researcher can define a demographic distribution and use the Persona Generator to generate thousands of personas for the LLM Agents, and then use the Universal Browser Connector module to interact with webpages via Chrome. Inspired by Park et al. (2023) and the Dual Process Theory (Kahneman, 2011; Evans and Stanovich, 2013; Zhang et al., 2025b; Christakopoulou et al., 2024), our UXAgent includes a new LLM Agent architecture to have a two-loop structure to support both in-depth reasoning and real-time response. Our Universal Browser Connector module allows LLM Agents to seamlessly parse and interpret real-world webpages while automatically executing real actions on the webpage without the need for manually pre-defined action spaces. The UXAgent system produces a Simulation Replay and an Agent Interview Interface to allow UX researchers to view the LLM Agents’ interactions with the webpage and conduct qualitative interviews in natural language conversation. Our position is that: LLM Agents are not to replace human participants in UX study but rather, to be more responsible to the human participants — LLM Agents can work together with UX researchers (human-AI collaboration (Wang et al., 2019)) in a simulated pilot study manner to provide the desired early and immediate feedback for UX researchers to further iterate their design before testing with real human participants.

To evaluate our system, we conducted a user study with five UX researchers and asked them to analyze usability testing data (simulation replay, action trace, reasoning trace, and qualitative interview) of 60 LLM Agents interacting with a real-world shopping website, as if they were the study owners. The results suggested that our UX researcher participants felt that despite the generated human behavior data being “not like real humans” because they are “very detailed”, they still find the UXAgent generated-data “very helpful”, which can indeed help them iterate their study design. We conclude our paper by discussing how LLM agents may play an increasingly important role in the future of UX research.

## 2. Related Work

### 2.1. Challenges in Usability Testing

Usability testing is a core component of UX research, used to evaluate how easily users can interact with a product to achieve their goals (Shaw, 1996; Barnum, 2020; Bastien, 2010; Lewis, 2012). It involves observing real users as they navigate through tasks and providing valuable feedback on design effectiveness (Barnum, 2020). This method helps refine products by identifying usability issues, measuring user satisfaction, and improving overall user experience. The key benefits of usability testing include validating design choices, avoiding internal biases, and ensuring the product meets user expectations.

However, UX researchers conducting usability testing on web designs have been facing multiple challenges in the study design stage and the study execution stage (Følstad et al., 2012; Hertzum and Jacobsen, 2003; Kuang et al., 2022; Nørgaard and Hornbæk, 2006). During the study design stage, it is often difficult for researchers to craft appropriate study protocols and gather early feedback to iteratively improve the study design. Recent work proposed by Xie et al. (2024) has explored the use of Large-Language Models (LLMs) to assist in generating components of usability studies, such as user tasks and evaluation criteria. To obtain early feedback on their designs, researchers typically rely on pilot studies, which, while valuable, are time-consuming, costly, and limited in scale. Despite these efforts, there remains a lack of efficient and scalable methods for UX researchers to evaluate and refine study designs before conducting full-scale studies with human participants.

For the study execution stages, a key challenge lies in the high cost and effort required to recruit enough qualified participants. To mitigate these challenges, researchers have begun exploring the use of agents to simulate usability testing (Ren and Kraut, 2014). Prior work has introduced agents in various domains, including GUI testing (Eskonen et al., 2020), game environments (Stahlke et al., 2019; Fernandes et al., 2021), and accessibility testing (Taeb et al., 2024). A particularly notable effort is SimUser (Xiang et al., 2024), which leveraged LLM Agents to simulate usability testing for mobile applications. In their approach, a user agent simulated human interaction, while an application agent represented the mobile app. These two agents interacted during the simulation to generate behavioral data. However, because the application under test was also simulated, their approach was limited in its ability to evaluate real-world interfaces and behaviors. Despite growing interest in agent-based usability testing, the application of agents to real-world web design usability testing remains underexplored—largely due to the complexity of real web environments and the limitations of traditional web automation technologies.

### 2.2. Simulation of Human Behavior with LLM

In the field of HCI, recent studies have demonstrated that LLMs possess the capability to simulate human-like behaviors, enabling research on personalized agent behavior. Unlike task-oriented agents, which are typically focused on achieving narrowly defined goals, human agents or role-play agents (Chen et al., 2025) are designed with rich personas that encompass not only their roles and expertise but also their preferences, habits, and subjective viewpoints. For example, Park et al. (2023) created a simulated town inhabited by 25 LLM Agents, each with a unique persona, and showed that these agents could exhibit believable and autonomous human-like interactions. Park et al. (2024) extended this line of work by simulating responses from 1,052 individuals in a social science survey, achieving an accuracy rate of 85%. Similarly, Lu et al. (2025) explored the use of LLM Agents to simulate virtual customers’ shopping behaviors on e-commerce platforms.

LLM Agents have also been applied to study user attitudes toward privacy. For instance, Zhang et al. (2025a); Chen et al. (2024) examined how agents with customizable personas can generate realistic search histories and profile behaviors to explore privacy concerns. In accessibility research, Taeb et al. (2024) proposed AXNav, which uses LLMs to convert manual test instructions into replayable navigation videos for evaluating interface accessibility. These emerging applications inform our approach: we aim to simulate realistic user behavior in web environments for usability testing, leveraging LLM Agents with diverse, persona-driven characteristics.

### 2.3. Reasoning Architecture of LLM Agents

Human cognition is often described as operating through two distinct systems: System 1 and System 2 (Kahneman, 2011). System 1 governs fast, intuitive, emotional, and automatic responses, allowing humans to react quickly with minimal effort. In contrast, System 2 is responsible for slower, more deliberate processes: it involves conscious reasoning, logical analysis, and problem-solving (Kahneman, 2011; Evans and Stanovich, 2013). Inspired by this dual-process theory, researchers have explored a variety of reasoning architectures in LLM Agent systems to balance speed and depth of thought.

For real-time responsiveness, many systems use System 1-style reasoning with single-prompt agents like OpenAI Operator33
3
https://openai.com/index/introducing-operator/ and Claude’s Computer-use API44
4
https://www.anthropic.com/news/3-5-models-and-computer-use, which act on immediate inputs without deeper reflection. However, such agents often fail on complex tasks; for example, Lu et al. (2025) found System 1 alone insufficient for simulating realistic user behavior. To improve reasoning, researchers have introduced System 2-style approaches, such as chain-of-thought (Wei et al., 2023), ReAct (Yao et al., 2023), and reinforcement learning–based fine-tuning (DeepSeek-AI et al., 2025).
These models excel in complex domains like programming and solving olympiad-level math problems (DeepSeek-AI et al., 2025; Sun et al., 2025), but their high computational cost and latency (Zhou et al., 2024a; Hua et al., 2024) limit their usability in real-time applications like interactive usability testing.

More recently, researchers have sought to integrate the strengths of both systems into unified reasoning architectures that can support real-time applications while preserving in-depth reasoning. For instance, Christakopoulou et al. (2024) introduced a talker-reasoner framework for a sleep coaching agent, simulating the interplay between fast reactions and deeper reflections. Similarly, Zhang et al. (2025b) proposed DPT-Agent, which combines System 1 and System 2 thinking for efficient, simultaneous human-AI collaboration in game settings. In particular, DPT-Agent uses System 1 to generate high-level instructions, while System 2 is used to translate those instructions into executable policy code for a finite-state machine. However, extending this approach to the usability study scenario with web environments poses new challenges. Unlike structured game environments, web environments are dynamic and unpredictable – each click can drastically change the context. Agents need to continuously adapt their plans in response to newly observed content. Building on these insights, we propose a two-loop architecture that combines fast, low-latency responses with reflective, high-level reasoning to simulate realistic, goal-directed user behavior in real-world web environments.

### 2.4. LLM Web Agent

Recent advances in LLM-based Web Agents have significantly enhanced the ability of LLMs to assist with web-based tasks.
Early work like WebGPT (Nakano et al., 2022) enabled GPT models to interact with search engines, significantly improving question-answering performance. Subsequent systems, including WebVoyager (He et al., 2024), LASER (Ma et al., 2024), and WebAgent (Gur et al., 2023), extended LLM capabilities to multimodal interaction, complex state space navigation, and long-horizon planning. Claude’s Computer-use API55
5
https://www.anthropic.com/news/3-5-models-and-computer-use further demonstrated precise, general-purpose control over user interfaces beyond web browsers.

These systems highlight the growing potential of LLM Agents to assist in human tasks. However, they primarily focus on task completion efficiency (Yao et al., 2023; Ma et al., 2024), but fail to simulate the diverse and often non-linear behaviors of real users. For instance, in online shopping, these agents tend to follow highly optimized paths to complete a purchase, unlike human users who often take exploratory and inefficient routes (Lu et al., 2025). Despite today’s LLM Web Agents cannot be directly applied to the desired usability testing scenario, they offer a promising foundation.

## 3. UXAgent: LLM-Agent-Based System for Usability Testing

In this project, we propose UXAgent, a system that can generate LLM Agents as usability testing participants at scale and run simulated interactions with a given web environment to collect simulated user behavioral data. The architecture of the UXAgent is illustrated in Figure 1. Our system comprises three key components. The Persona Generator Module generates a large-scale set of diverse personas, which are fed into the LLM Agent. The LLM Agent interacts with a web browser through the Universal Browser Connector Module. The Agent Interview Interface, which can be loaded with an agent’s memory trace, is used to provide more qualitative feedback on the web design.

### 3.1. Persona Generator

To support large-scale simulations with users from diverse backgrounds, our system features a Persona Generator module that automatically creates a wide range of agent personas. Users begin by specifying an example persona (e.g., mid-career professional marketing manager, a full example can be found in Appendix B.1) and a target demographic distribution (e.g. 10% low-income, etc.).

The system uses the input example persona as a seed to generate the desired number of agent personas. It first samples demographic attributes based on the specified distribution and then builds full personas using those attributes. To enhance diversity, the system randomly selects one of the previously generated personas to serve as the example in the LLM prompt for generating each new persona. This prevents repetitive outputs, encourages variation in traits and backgrounds across the generated personas, and allows the system to efficiently generate a rich, demographically balanced set of personas. The prompts used for persona generation are detailed in Appendix A.1.

### 3.2. LLM Agent Architecture for Usability Testing

#### 3.2.1. Reasoning Architecture

Inspired by the Dual Process Theory (Kahneman, 2011; Evans and Stanovich, 2013), we designed the LLM Agent with a two-loop structure comprising a Fast Loop and a Slow Loop (Figure 2). The Fast Loop enables rapid interactions with minimal latency, allowing the agent to promptly respond to changes in the web environment and support real-time simulation. In contrast, the Slow Loop performs in-depth reasoning, generating high-level insights and strategic guidance to ensure that the agent’s behavior aligns with its intent and persona. Each loop consists of modules that retrieve memory pieces from the Memory Stream (Section ) and generate memory pieces to be stored in the Memory Stream. The Perception Module produces observations, the Planning Module generates plans, the Action Module records actions, and the Wondering and Reflection Modules create thoughts.

The Fast Loop and Slow Loop operate in parallel, and share information via the Memory Stream. For example, high-level reflections generated by the Slow Loop can influence subsequent planning and actions in the Fast Loop. This non-blocking, asynchronous architecture allows the agent to reason deeply while still maintaining responsiveness, making it well-suited for real-time simulations in complex web environments.

##### Perception Module

To allow the agent to observe and comprehend the outside environment, we designed the Perception Module. The Perception Module observes the web environment and generates a series of natural-language memories describing the LLM Agent’s observations. Unlike simulated environments, our system interacts with real web pages, and the perception process is designed to mimic how a real human user might visually comprehend a web page. As shown in Figure 3, the module systematically reads the web page from top to bottom, identifying logical segments such as product cards, banners, or search results. Each segment is then transformed into a text-form observation memory piece and stored in the Memory Stream. These observation memories in the Memory Stream are then retrieved and used by other modules to inform subsequent planning, reasoning, and action.

##### Planning Module

To enable real-time decision-making, we designed the Planning Module to mimic human System 1–style rapid cognition by leveraging memory pieces generated by other modules. This module continuously creates and updates short-term plans aligned with the agent’s intent and persona, based on relevant memories (such as observations and reflections) retrieved from the Memory Stream. By relying on precomputed insights rather than performing explicit multi-step reasoning during execution, the Planning Module allows the agent to remain responsive while still benefiting from deeper, strategic thinking in the background.

The module mirrors human planning processes by breaking down tasks into logical, interpretable steps. For example, if the agent’s initial intent is to “buy a sofa,” its plan may involve steps such as searching for sofas, applying filters for delivery date and price, comparing product details, and proceeding to purchase. These plans are continuously refined as new information becomes available through perception and memory updates. The generated plan is then stored as a plan memory piece in the Memory Stream, to be retrieved and used by other modules.

Specifically, the module performs three core functions:

- •
Initial Plan Creation: At initialization, the agent formulates an initial plan based on the persona’s intent. For example, if the intent is “buy a sofa,” the initial plan may involve searching online stores, reviewing search results, and selecting potential products.

- •
Plan Updates: As new observations and memories emerge, the module updates the plan accordingly. For instance, if the agent is browsing search results and finds a sofa that matches the persona’s preferences (e.g., color or size), the plan evolves to include reviewing detailed information and considering a purchase.

- •
Rationale and Next Step: To ensure transparency and interpretability, the module provides a clear rationale for its current decisions and explicitly identifies the next step required to achieve the agent’s intent, ensuring logical progression toward goals.


##### Action Module

The Action Module is responsible for executing the agent’s planned actions in the web environment. It is designed to mimic how humans translate intentions into interface-level interactions. The module takes as input the current environment state, the agent’s persona and intent, the plan generated by the Planning Module, and relevant memories retrieved from the Memory Stream.

From the current step in the plan (e.g., “I’m going to search for massage lotion”), the Action Module generates a corresponding low-level action defined in the predefined action space (see Section 3.3.2) as well as it’s textual description. The generated action is executed using the Web Browser Connector and also stored in the Memory Stream as an action memory piece. For instance, the above plan step may result in an action like breaklines]{type(“massage lotion”, search_input)}.This design enables the agent to perform realistic, human-like interactions with real web environments, such as typing, clicking, navigating, and submitting forms.\par\paragraph{Reflection Module}\label{sec:reflection-module}The Reflection Module simulates human reflective thinking by synthesizing recent memories—including observations, actions, previous plans, and reflections. It generates high-level insights that capture key takeaways, preferences, and strategic recommendations, mimicking how a person would reason in similar situations.These reflection are stored in the Memory Stream as thought memory pieces, informing and guiding future decisions by the agent.\par\paragraph{Wonder Module}\label{sec:wonder-module}Humans frequently engage in spontaneous, unrelated thoughts, allowing their minds to drift beyond the current task. To emulate this behavior, the Wonder Module prompts the agent to generate unrelated, spontaneous thoughts or “wonders” based on the persona and recent memories. Although these thoughts may not directly impact immediate tasks, they enhance realism in simulated user behavior.Generated wonders are stored in the Memory Stream as thought memory pieces, becoming accessible to other modules.\par\subsubsection{Memory Stream}\label{sec:memory-stream}\parThe \textbf{Memory Stream} stores the agent’s memory pieces (including observations, actions, reflections, and spontaneous thoughts) as natural-language descriptions with associated timestamps.It serves as a critical bridge between the Fast Loop and the Slow Loop and enables these two asynchronous loops to exchange information and remain contextually aligned.\parAs memories accumulate, the Memory Stream becomes increasingly lengthy, posing efficiency challenges for memory retrieval.To address this, we implement a retrieval module that prioritizes and retrieves memories relevant to the agent’s current task.Following prior work \cite{parkGenerativeAgentsInteractive2023}, our retrieval mechanism scores memories based on three dimensions: \textbf{importance}, \textbf{relevance}, and \textbf{recency}. The final retrieval score for each memory is calculated as:\ score = (importance ×w_imp + relevance ×w_rel + recency ×w_rec) ×w_type where , , and represent the weights for importance, relevance, and recency, respectively, and is a weight determined by the memory type. Each module uses separate parameter sets to align with their distinct retrieval priorities: modules in the Fast Loop emphasize recency for rapid actions, while modules in the Slow Loop emphasize relevance for deeper reasoning, mirroring human cognitive patterns.

##### Importance

The importance score measures how closely a memory piece aligns with the agent’s original intent. In real-world web environments, users often ignore irrelevant elements like ads or unrelated content. To mimic this behavior and improve simulation efficiency, each memory piece is assigned an importance score by an LLM, helping the agent prioritize task-relevant information (e.g., product listings, prices) over peripheral details. To maintain responsiveness, importance scores are computed only in the Slow Loop; memory pieces without a score are left undefined, and their importance scores are ignored during retrieval.

##### Relevance

The relevance score reflects the semantic similarity between a memory and the current context. Each memory’s natural-language description is transformed into a vector embedding, and its cosine similarity is calculated against a query string generated by the retrieval module.

##### Recency

The recency score prioritizes recently created memory pieces, as they are more likely to be relevant to the agent’s immediate task. Since our agent focuses on short-term, in-session simulation (as opposed to prior work that models long-term behavior) recency plays a critical role in supporting rapid, context-aware decision-making. It is computed using an exponential decay function based on memory timestamps:

where is the timestamp of the memory, is the current time, and is a decay rate constant. A higher makes the agent focus more heavily on the most recent memories, while a lower allows for a broader temporal range. Through empirical trial runs, we set in our implementation.

#### 3.2.2. Data Collected from the LLM Agent

To enable UX researchers to analyze both what the agent did and why—thus supporting comprehensive evaluations of web interfaces from multiple perspectives—UXAgent collects a rich set of behavioral and cognitive data from the LLM agent during each simulation.

This data provides both quantitative and qualitative insights into the agent’s interaction with the web environment (Figure 1). Specifically, it includes:

Action Trace. The system records every action generated by the Action Module in sequence. This trace captures how the agent navigates and manipulates the web interface, including clicks, form submissions, and navigations. It reflects the observable behavior of the agent and can be used for replay, analysis, or visualization of its interaction flow.

Final Session Outcome. Each simulation session concludes with a final action—either completing a task (e.g., purchasing a product) or terminating the session (e.g., closing the browser). This last action serves as the outcome of the session and provides a summary metric for success or task abandonment.

Reasoning Trace. In addition to observable actions, the system captures the agent’s internal reasoning trace, including all memory entries generated by the modules within the Reasoning Architecture. This includes observations, plans, rationales, reflections, and wonders. These memories mimic human participants’ “think-aloud” sessions, provide a window into the agent’s decision-making process, and can be used to gather qualitative feedback from the agent.

### 3.3. Universal Web Connector

We design a Universal Web Connector to enable LLM Agents to interact with real-world web environments. We introduce a simplified HTML format as the agent’s observation space, which preserves visible and semantically meaningful elements (e.g., product lists, buttons, and forms) while removing irrelevant details like CSS and JavaScript, and we define a task-agnostic action space that includes click, type, type_and_submit, clear, back, and terminate actions. These actions are auto-generated from the simplified HTML and executed through Selenium, enabling the agent to interact with the browser in a flexible, human-like manner. To ensure adaptability, we designed the parsing policies to be simple and broadly applicable, allowing them to be easily crafted or extended to accommodate different websites.

#### 3.3.1. Observation Space

The observation space of the Universal Web Connector is structured as a JSON object containing:

- •
url: URL of the current webpage.

- •
page: Simplified HTML representation of the webpage.

- •
clickables: List of clickable elements (e.g., buttons, links).

- •
inputs: List of input elements (e.g., text fields, dropdowns).

- •
error_message: Description of errors encountered, such as interacting with a non-existent element.


The simplified HTML retains only visible and semantically meaningful content—such as textual content, attributes, and essential child elements—while discarding irrelevant data like CSS and JavaScript. Parsing is guided by a user-defined recipe that specifies which tags to include and how to extract text and attributes; child elements are recursively processed using their own sub-recipes. To make real-world web environments interpretable for LLMs, our HTML parser need to address three key challenges: (1) extracting text content from complex and inconsistent structures, (2) preserving semantic meaning while removing nonessential styling, and (3) handling deeply nested HTML trees that often reflect visual layout rather than semantic hierarchy.

To handle the first challenge, which is handling text extraction from web elements, we designed the parser to support three flexible extraction methods, defined in the parsing recipe. The default method retrieves all text within a tag; text_selector uses a CSS selector to target a specific child element; and text_js invokes a JavaScript function to extract more complex or dynamic content. In cases where visual and raw representations differ (e.g., star ratings), the recipe can include a text_format field to inject contextual labels, enabling the LLM Agent to interpret the information more accurately (e.g., converting “4.2” to “Rating: 4.2 out of 5 stars”).

To address the second challenge, which is retaining semantic meaning while removing visual noise, we remove non-essential attributes like style and class by default, while preserving semantic and state-related attributes such as href, role, checked, and selected. Parsing recipes can override tag names for clarity (e.g., converting <div> to <button>) and selectively retain useful attributes using keep_attr or override_attr. Additionally, state values like the text content of input fields or the selected option in a dropdown are extracted and added back to the simplified HTML, ensuring the agent perceives the current state of the interface.

To tackle the third challenge and handle deeply nested and stylistic HTML structures, our parser simplifies or ‘flattens” the HTML structure by removing unnecessary intermediate elements. If the parsing recipe omits a children field, all child elements are removed. When a children field is specified, the parser extracts the corresponding child element from the original HTML and applies the child recipe to it recursively. Additionally, as described in Section 3.3.1, if an add_text field is specified, text content from deeper child elements is extracted and added directly to the parent tag, which is illustrated in figure 4. This simplification reduces the complexity of the HTML presented to the LLM Agent while preserving essential semantic information.

#### 3.3.2. Action Space

To support realistic interaction with web environments, we designed a generalized action space that balances flexibility and human-like behavior. The actions are task-agnostic, automatically generated from the parsed HTML, and can be generalized across different websites. The action space includes:

- •
click: Performs a mouse click on the specified target element.

- •
type: Enters text into a target input field.

- •
type_and_submit: Types text and immediately submits the form, simulating a user pressing Enter. This action improves speed for common tasks such as search.

- •
clear: Clears text from an input field.

- •
back: Navigates back to the previous page.

- •
terminate: Ends the browsing session, simulating a user closing the browser.


These actions are selected to mirror common user behaviors while maintaining general applicability across different web interfaces. To support accurate element targeting, each interactive HTML element is assigned a unique name attribute in the observation space. This name is generated by traversing the element’s parent tree. For example, a button named add_to_cart within a parent div labeled product would have the fully qualified name product.add_to_cart. This hierarchical naming strategy helps the agent reason about elements in a context-aware manner and improves precision in executing actions.

### 3.4. Simulation Replay and Agent Interview Interfaces

After a simulation session, the simulated action traces can be loaded into the Simulation Replay Interface (Figure 6). The interface replays the agent’s actions step by step within the original web environment. To improve interpretability, the interface highlights the target element interacted with by the agent at each step. UX researchers can pause the replay at any time to inspect page details and better understand the agent’s behavior.

The UX researchers can also select and load an LLM-Agent’s persona, action traces, and reasoning traces into the Agent Interview Interface to interview the agent and collect qualitative feedback. UX researchers can first select a persona from the persona selection page, after which the corresponding memory is loaded into the interface. Then, on the chat page shown in Figure 5, users can conduct a natural language conversation with the agent to ask follow-up questions, uncover decision rationales, complete surveys like system usability scores, or gather feedback on the user experience.

UX researchers often ask participants for feedback on new feature designs or prototypes after they have explored the current system. To support this, we enable image uploads within the chat, allowing researchers to present design mockups or prototypes and collect early feedback—even before the new feature is implemented.

## 4. Case Study: Using UXAgent as Usability Testing Simulation in Online Shopping Scenario

As shopping is a common and highly personalized daily activity that naturally elicits diverse user behaviors, we chose it as the target scenario to validate the effectiveness of UXAgent.
In our evaluation study, we used WebArena (Zhou et al., 2024b) as our target environment.
WebArena is a publicly available open-source online shopping environment, widely used in many web agent studies.
We chose WebArena as our experiment platform because it works similarly to Amazon.com and is widely used by various research projects (Su et al., 2024; Yang et al., 2024).
To demonstrate the adaptability of our system to real-world complex web environments, we also deployed our agent in Amazon.com and Google Flights 66
6
https://www.google.com/travel/flights (Figure 7).

| ID | Age | Gender | YoE | UX Familiarity |
|---|---|---|---|---|
| P1 | 20-30 | female | 3 | 5 |
| P2 | 20-30 | female | 6 | 5 |
| P3 | 20-30 | male | 1 | 3 |
| P4 | 20-30 | female | 3 | 4 |
| P5 | 20-30 | female | 2 | 4 |

### 4.1. LLM Agent’s Usability Testing Task and Its Simulated Study Results

In our study, we used the Persona Generator Module to create 60 agent personas, ensuring a uniform distribution across gender groups (male, female, and non-binary) and income brackets ($0-$30k, $30k-$58k, $58k-$94k, $94k-$153k, and $153k-). Each persona was used to run one simulation session using UXAgent on the WebArena platform (Zhou et al., 2024b).

Each LLM Agent was given the same initial intent: “buy a jacket.” Agents were free to explore the WebArena shopping environment and either complete a purchase or terminate the session if they could not find a suitable item. During each session, our system recorded the full simulation result, including the agent’s reasoning and action traces, a video replay of the session, and the final outcome (purchase or quit). Out of the 60 sessions, 45 agents completed a purchase, with an average spending of $57.50. Across all agents, the average length of the action trace was 9.26 steps. In our system, each step took approximately 8 seconds to generate. For comparison, System 1-only systems such as Claude’s Computer-Use typically require around 6 seconds per step, while System 2-only systems like Generative Agents (Park et al., 2023) take about 15 seconds per step.

Examples of the generated data are shown in appendix B.

### 4.2. User Study Procedure

After generating 60 simulated sessions using UXAgent, we recruited five UX researchers to participate in a heuristic evaluation study. The detailed demographics and experience levels of these participants are summarized in Table 1. These participants had self-reported UX experience ranging from 1 to 6 years (M = 3, SD = 1.87), and most rated themselves as “very familiar” with usability analysis on a 5-point scale (M = 4.2, SD = 0.83). Each participant was asked to analyze the simulation results as if they were the researcher responsible for evaluating a new shopping website. To complete this task, they used both the Simulation Replay Interface and the Agent Interview Interface to examine agent behavior, review reasoning traces, and gather qualitative insights through chat-based interviews.

Specifically, before the study, each participant is instructed to first finish a pre-study survey and then receive a brief introduction to the study tasks. In the 40-minute study, participants were tasked with conducting a user study to measure customer shopping behavior on a website. Specifically, they were required to analyze simulation data generated by UXAgent, with the goal of improving the design of the user study. Participants were instructed to freely navigate through various types of data while thinking aloud. Participants were provided with three different types of data generated by UXAgent, including 1) agent’s action trace, 2) reasoning trace, and 3) final outcome. To assist in this process, participants used the Simulation Replay Interface to review action traces and examine how each LLM Agent interacted with the web environment. They were also invited to use the Agent Interview Interface to “interview” a simulated agent via a chatbot pre-loaded with the agent’s memory and reasoning traces. Any questions regarding the tasks or the data from the participants were addressed before proceeding.

After completing the data analysis, participants filled out a Likert scale survey to assess the system’s efficiency, trustworthiness, satisfaction, and helpfulness, following methodologies from prior work on LLM-generated data (Kuang et al., 2023). Participants were also asked to answer “For each type of data generated, is it helpful for designing your study?” We then conducted a semi-structured post-study interview, asking participants to share their perceptions of the different data types and how the simulated results could provide insights on the design of future user studies. We also gathered suggestions for system improvements. A screenshot of our user study can be found in Figure 6. Each session lasted approximately 40 minutes, was video-recorded, and the transcriptions were analyzed using an inductive process (Thomas, 2006).

### 4.3. User Study Study Findings

#### 4.3.1. How Did UX Researchers Use Our UXAgent System?

Participants followed four categories of analysis paradigm when analyzing data generated by UXAgent: 1) gaining trust in the data, 2) making sense of the data, 3) proposing hypotheses and detailed observations, and 4) drawing conclusions.

##### Gaining trust of data

When participants had access to all types of data generated by UXAgent, their predominant response was to examine each data type to ensure its trustworthiness. Most participants only proceeded with deeper analysis after confirming the data’s trustworthiness. However, some participants began to analyze the data early on without fully verifying their trustworthiness and encountered challenges at later stages.

##### Making sense of data

Once trust was established, they moved on to the sense-making phase, where they tried to interpret the data and understand the relationships between different variables. For example, participants calculated the average price and number of actions among different groups in a google sheet. P4 was misled by the persona names presented to them and was trying to analyze the different shopping behaviors of LLM Agents with different names that are randomly generated: “Most of the Jakes? There’s only one Jake here that didn’t buy it, but most Jakes here bought it.” This suggests a better understanding of how the data is generated is necessary for future adoption of such data.

##### Proposing hypotheses and detailed observations

Participants then made hypotheses on the experiment result and made detailed observations to verify their hypothesis. Most participants noticed agents of non-binary genders have a lower purchase rate than male and female agents. P4 hypothesized that maybe this is due to product availability, as there are not many unisex products. They then checked the raw action log and noticed that a non-binary user searched for a “unisex jacket,” clicked into a “women’s jacket,” and ended up purchasing nothing, which proved their hypothesis. This proves that the UXAgent system is able to help gather early feedback on the system feature design.

##### Drawing Conclusions

Participants then discussed what they found during the analysis of the simulated result. They organized the findings in a document and discussed how they were going to revise and iterate their study design after the simulation. P4 suggested that they will move quickly, iterate the study design, and re-run the simulation study to test the new design: “Since it’s really quick and easy, I think it could encourage people to do a lot more iterative design.” P1 identified a flaw in the current study design, that is only the number of actions was being collected, and proposed improvements to include “more details about the actions / number of actions that could be categorized.” This indicates that UXAgent can effectively support early feedback collection for iteration of the study design

#### 4.3.2. Participants’ Perceptions and Concerns of UXAgent

##### Participant have mixed feelings of simulated data from UXAgent

Table 2 shows participants’ perceived usage of LLM Agents generated human behavior data. Notably, although the generated data may not seem very realistic (M=3, SD=0.71), participants still found the data presented by UXAgent to be very helpful (M=3.4, SD=0.89). This perceived helpfulness was also seen as an expansion of the pilot user study design, with P1 mentioning:

[P1] It’s very hard to find pilot study of 60 participants or even just five or ten. So I think in this way I can conduct my pilot study with the large language model agent.


Participants believed that the simulation results were insightful (M=3.6, SD=0.89) and trustworthy (M=3.6, SD=1.52), sparking an interest in further investigation—an uncommon occurrence in smaller-scale pilot studies. Furthermore, the large-scale data allows them to see things from others’ perspectives. Participants especially liked the ability to talk with the agent in the Agent Interview Interface (M=4.8, SD=0.45) and collect information that one may never be able to get from real human participants, as P4 mentioned: “I think it could help me to kind of brainstorm.” The final outcome and statistics (M=4.6, SD=0.55) and the agents’ action trace (M=4.2, SD=0.84) were also rated as helpful by the participants.

Participants mentioned that the raw reasoning trace is hard to read and analyze. P2 mentioned that “If you can present the thoughts in a better way … probably like a highlight or summary.” We believe this is due to the noisy nature of all unprocessed raw data, and we further discuss the possible use of this data in Section 5.1.

##### Concerns about model bias and data bias

Participants are concerned about the potential biases introduced by the data generated by LLM Agents. In our study, we identified two types of bias that are key concerns for participants when it comes to LLMs. 1) Data Representation Bias is where the decisions made by the agents may be influenced by biases present in the real-world data they were trained on, as stated by P2: “because we do feel like the LLM has sort of stereotyping that. My feeling female will buy more male will buy less things” . 2) Algorithmic Decision Bias, which is introduced in the pre-training and finetuning stage of the LLM could distract the study design, as P1 commented, “it could be bias or it could disturb my study design”(P1) .

##### Perceived unrealistic human behavior

Participants have varied opinions about whether certain types of the LLM’s simulated data are realistic. Human users usually quickly skim and disregard unimportant webpage elements like ads or irrelevant results. Our agent mirrors this behavior by assigning varying “importance” scores to each memory in its memory stream. However, as the importance score is not shown to our participants, participants reported that the memory stream is “of too much detail” and “not realistic”. Despite the fact that the presented memory stream may not be a full mimic of real human behavior, participants still showed their love in having these data, as these are still something they cannot collect from experiments with real human participants and can provide additional insights.

## 5. Discussion

### 5.1. Design Considerations for LLM Agent Systems in User Study

The shift towards using LLM to assist UX research has demonstrated immense potential. Our work UXAgent demonstrated that LLM Agents can support user studies with faster design iterations through user behavior simulation, reducing costs and improving the quality of study design (Decker-Maurer, 2012). We outline several design considerations to guide the development of future systems involving AI-simulated agents in user studies.

##### Generate high-level insights from raw data

Future systems should support automatic generation of high-level insights from raw memory data. Although participants found the agents’ memory streams valuable, the unstructured and verbose nature of this raw data made analysis challenging. As P2 suggested: “If you can present the thoughts in a better way, like not just right now for each agent, probably like a highlight or summary.” This indicates a need for intelligent summarization features that can help users extract key behavioral patterns, motivations, and anomalies across simulated participants, reducing cognitive load and improving interpretability.

##### Integration with existing analysis tools

In our study, generated data was presented using text files and spreadsheets due to time constraints. Participants found analysis data in this format difficult and erroneous. For example, P2 incorrectly sorted the document by only sorting one column, which led to erroneous conclusions.

Given that the analysis of usability data is already supported by a variety of established tools (Gao et al., 2024; Gebreegziabher et al., 2023; Zhang et al., 2023), we believe that future LLM-agent-based systems should be designed to interoperate with these existing platforms. This includes outputting data in formats that are directly compatible with popular tools for both qualitative coding and quantitative analysis. Such interoperability would make simulated usability testing more accessible for UX researchers.

### 5.2. Potential Downstream Application for LLM Agent Systems

In this work, we explored the use of LLM Agents to simulate human participants in the context of usability testing. However, the underlying capabilities of these agents—such as reasoning, goal-driven behavior, and interaction with web environments—open the door to a variety of downstream applications beyond UX research.

##### Digital Twin for End-User Task Automation

LLM Agents can serve as “digital twins”, acting on behalf of users to complete tasks in web environments. For example, in online shopping scenarios, a future system could allow users to specify their preferences and intents (e.g., budget, brand, or product features), and delegate the search, comparison, and purchase decisions to a personalized agent. This application would enable users to offload routine decision-making while still aligning outcomes with their goals.

##### Evaluation of Existing AI Systems

Simulated users can also serve as proxies for evaluating existing AI systems, such as recommender systems and search engines. Unlike traditional evaluation methods that rely on historical interaction logs or static benchmarks, LLM Agents can dynamically engage with system outputs, simulate realistic user behavior, and provide feedback. By assigning diverse personas to the agents, researchers can examine how users with different goals, preferences, or constraints interact with AI systems. This simulation-based approach offers a richer, more nuanced perspective on system performance, fairness, and user alignment across varied use cases.

##### Simulating A/B Testing with Behavioral Feedback

LLM Agents can be deployed to simulate A/B tests for different interface and model variants, not only measuring which version performs better in terms of task success but also collecting rich behavioral data and simulated feedback. This enables researchers to evaluate both the quantitative and qualitative impact of design changes before allocating real A/B testing resources, potentially reducing iteration cycles and development costs.

### 5.3. Resolving Risk and Privacy Conerns

While LLM-assisted UX study systems offer substantial benefits for user studies, they also introduce significant risks and concerns, particularly around privacy and ethical use (Li et al., 2024a; Shao et al., 2024). A notable concern about sensitive data might arise in applying LLM Agents in user studies in fields such as healthcare (Peris et al., 2023). Our participants viewed data from LLM Agents as supplementary rather than definitive, which is consistent with prior findings that LLMs cannot fully replace human subjects in psychological experiments (Cui et al., 2024). This preference reflects their ability to detect biases, limiting acceptance of LLMs as accurate representations of outcomes (Schmidt et al., 2024).

Another critical issue is the risk of researchers misusing AI-generated data (Peris et al., 2023). Some may be tempted to use this simulated data as a substitute for actual human participant data, potentially bypassing real user studies altogether. This could lead to flawed conclusions, as the AI-generated data, while useful for simulations, cannot fully replicate the complexity of real human behavior. We believe that addressing these risks requires a clear understanding of the limitations of LLM-generated data and establishing rigorous ethical guidelines and robust privacy safeguards to ensure responsible and effective integration of LLM in UX research.

### 5.4. Limitations and Future Works

There are several limitations in our work. First, the limited number of participants in our heuristic evaluation may not fully capture the diversity of user experiences or the generalizability of the findings. A larger scale of rigorous user testing in the future will help us further explore the effectiveness of UXAgent. Also, our current work focuses only on the qualitative analysis of the participants’ perspectives toward LLM Agent simulation, but not on quantitative evaluations of the LLM Agents’ versus real humans’ shopping behaviors. It is crucial to conduct a systematic analysis comparing LLM-generated simulations with real human participants in order to further understand how UX researchers could benefit from using such agents. Furthermore, our current system and agent design only process semantic or textual information (i.e. HTML) available on the webpage, while visual elements such as images and visual layout information are excluded during parsing. Incorporating Multimodal LLMs (MLLMs) to interpret and utilize both textual and visual information could enable the system to better understand page context, enhancing its adaptability in real-world scenarios where visual cues and layout are also critical for effective user interaction modeling.

Our current results confirm the effectiveness of UXAgent in web-related user research, as well as the potential of LLMs in simulating user behavior to assist rapid iteration of user research. In the future, this work could be expanded to encompass a broader range of user research contexts beyond web applications. This might include adaptation to UI/UX design in desktop, mobile, or mixed-reality environments, where LLM Agents could simulate user interactions in complex, multi-modal interfaces. Also, we only tested giving the agents an explicit intention of “buy a jacket”. Experimenting with other intents, such as window shopping, can also help understand the ability and limits of LLM Agent. Additionally, the action space of the agent is currently limited to basic actions such as “click” and “type”. Supporting other types of actions, such as “read”, “scroll” and “mouse hover” can allow the experimenter to collect more information useful to their study.

## 6. Conclusion

In this work, we designed UXAgent, a system enabling researchers to conduct simulated user studies, thereby facilitating iterative refinement of their UX study designs. By providing action traces, reasoning logs, and final session outcomes, the system supports iterative refinement of both UX study designs and feature designs. Our evaluation study suggests that UXAgent helps researchers identify potential flaws in study procedures and gain early insights into how users might perceive and interact with proposed features, and thus reduces risk before involving real human participants. Our study is the first step towards a promising future of designing LLM agents to collaborate with UX researchers to achieve “human-AI collaboration” in the field of UX research.

## References

- Barnum (2020)
Carol M Barnum.
2020.
*Usability Testing Essentials: Ready, Set… Test!*Morgan Kaufmann. - Bastien (2010)
J.M. Christian Bastien.
2010.
Usability Testing: A Review of Some Methodological
and Technical Aspects of the Method.
*International Journal of Medical Informatics*79, 4 (April 2010), e18–e23. https://doi.org/10.1016/j.ijmedinf.2008.12.004 - Chen et al. (2024)
Chaoran Chen, Weijun Li,
Wenxin Song, Yanfang Ye,
Yaxing Yao, and Toby Jia-Jun Li.
2024.
An Empathy-Based Sandbox Approach to Bridge
the Privacy Gap among Attitudes, Goals, Knowledge, and
Behaviors. In
*Proceedings of the CHI Conference on Human Factors in Computing Systems**(CHI ’24)*. Association for Computing Machinery, New York, NY, USA, 1–28. https://doi.org/10.1145/3613904.3642363 - Chen et al. (2025)
Chaoran Chen, Bingsheng
Yao, Ruishi Zou, Wenyue Hua,
Weimin Lyu, Toby Jia-Jun Li, and
Dakuo Wang. 2025.
Towards a Design Guideline for RPA Evaluation: A
Survey of Large Language Model-Based Role-Playing Agents.
*arXiv preprint arXiv:2502.13012*(2025). - Christakopoulou et al. (2024) Konstantina Christakopoulou, Shibl Mourad, and Maja Matarić. 2024. Agents Thinking Fast and Slow: A Talker-Reasoner Architecture. https://doi.org/10.48550/arXiv.2410.08328 arXiv:2410.08328 [cs]
- Cui et al. (2024)
Ziyan Cui, Ning Li, and
Huaikang Zhou. 2024.
Can AI Replace Human Subjects? A Large-Scale
Replication of Psychological Experiments with LLMs.
*arXiv preprint arXiv:2409.00128*(2024). - Decker-Maurer (2012)
Heidi Decker-Maurer.
2012.
Method Madness: A Usability Testing Pilot Research
Case Study.
*Commun. Des. Q. Rev*13, 1 (March 2012), 14–18. https://doi.org/10.1145/2424837.2424839 - DeepSeek-AI et al. (2025) DeepSeek-AI, Daya Guo, Dejian Yang, Haowei Zhang, Junxiao Song, Ruoyu Zhang, Runxin Xu, Qihao Zhu, Shirong Ma, Peiyi Wang, Xiao Bi, Xiaokang Zhang, Xingkai Yu, Yu Wu, Z. F. Wu, Zhibin Gou, Zhihong Shao, Zhuoshu Li, Ziyi Gao, Aixin Liu, Bing Xue, Bingxuan Wang, Bochao Wu, Bei Feng, Chengda Lu, Chenggang Zhao, Chengqi Deng, Chenyu Zhang, Chong Ruan, Damai Dai, Deli Chen, Dongjie Ji, Erhang Li, Fangyun Lin, Fucong Dai, Fuli Luo, Guangbo Hao, Guanting Chen, Guowei Li, H. Zhang, Han Bao, Hanwei Xu, Haocheng Wang, Honghui Ding, Huajian Xin, Huazuo Gao, Hui Qu, Hui Li, Jianzhong Guo, Jiashi Li, Jiawei Wang, Jingchang Chen, Jingyang Yuan, Junjie Qiu, Junlong Li, J. L. Cai, Jiaqi Ni, Jian Liang, Jin Chen, Kai Dong, Kai Hu, Kaige Gao, Kang Guan, Kexin Huang, Kuai Yu, Lean Wang, Lecong Zhang, Liang Zhao, Litong Wang, Liyue Zhang, Lei Xu, Leyi Xia, Mingchuan Zhang, Minghua Zhang, Minghui Tang, Meng Li, Miaojun Wang, Mingming Li, Ning Tian, Panpan Huang, Peng Zhang, Qiancheng Wang, Qinyu Chen, Qiushi Du, Ruiqi Ge, Ruisong Zhang, Ruizhe Pan, Runji Wang, R. J. Chen, R. L. Jin, Ruyi Chen, Shanghao Lu, Shangyan Zhou, Shanhuang Chen, Shengfeng Ye, Shiyu Wang, Shuiping Yu, Shunfeng Zhou, Shuting Pan, S. S. Li, Shuang Zhou, Shaoqing Wu, Shengfeng Ye, Tao Yun, Tian Pei, Tianyu Sun, T. Wang, Wangding Zeng, Wanjia Zhao, Wen Liu, Wenfeng Liang, Wenjun Gao, Wenqin Yu, Wentao Zhang, W. L. Xiao, Wei An, Xiaodong Liu, Xiaohan Wang, Xiaokang Chen, Xiaotao Nie, Xin Cheng, Xin Liu, Xin Xie, Xingchao Liu, Xinyu Yang, Xinyuan Li, Xuecheng Su, Xuheng Lin, X. Q. Li, Xiangyue Jin, Xiaojin Shen, Xiaosha Chen, Xiaowen Sun, Xiaoxiang Wang, Xinnan Song, Xinyi Zhou, Xianzu Wang, Xinxia Shan, Y. K. Li, Y. Q. Wang, Y. X. Wei, Yang Zhang, Yanhong Xu, Yao Li, Yao Zhao, Yaofeng Sun, Yaohui Wang, Yi Yu, Yichao Zhang, Yifan Shi, Yiliang Xiong, Ying He, Yishi Piao, Yisong Wang, Yixuan Tan, Yiyang Ma, Yiyuan Liu, Yongqiang Guo, Yuan Ou, Yuduan Wang, Yue Gong, Yuheng Zou, Yujia He, Yunfan Xiong, Yuxiang Luo, Yuxiang You, Yuxuan Liu, Yuyang Zhou, Y. X. Zhu, Yanhong Xu, Yanping Huang, Yaohui Li, Yi Zheng, Yuchen Zhu, Yunxian Ma, Ying Tang, Yukun Zha, Yuting Yan, Z. Z. Ren, Zehui Ren, Zhangli Sha, Zhe Fu, Zhean Xu, Zhenda Xie, Zhengyan Zhang, Zhewen Hao, Zhicheng Ma, Zhigang Yan, Zhiyu Wu, Zihui Gu, Zijia Zhu, Zijun Liu, Zilin Li, Ziwei Xie, Ziyang Song, Zizheng Pan, Zhen Huang, Zhipeng Xu, Zhongyu Zhang, and Zhen Zhang. 2025. DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning. https://doi.org/10.48550/arXiv.2501.12948 arXiv:2501.12948 [cs]
- Eskonen et al. (2020)
Juha Eskonen, Julen
Kahles, and Joel Reijonen.
2020.
Automating GUI Testing with Image-Based Deep
Reinforcement Learning. In
*2020 IEEE International Conference on Autonomic Computing and Self-Organizing Systems (ACSOS)*. 160–167. https://doi.org/10.1109/ACSOS49614.2020.00038 - Evans and Stanovich (2013)
Jonathan St B. T. Evans and
Keith E. Stanovich. 2013.
Dual-Process Theories of Higher Cognition:
Advancing the Debate.
*Perspectives on Psychological Science: A Journal of the Association for Psychological Science*8, 3 (May 2013), 223–241. https://doi.org/10.1177/1745691612460685 - Fernandes et al. (2021)
Pedro M. Fernandes, Manuel
Lopes, and Rui Prada. 2021.
Agents for Automated User Experience Testing.
In
*2021 IEEE International Conference on Software Testing, Verification and Validation Workshops (ICSTW)*. 247–253. https://doi.org/10.1109/ICSTW52544.2021.00049 - Følstad et al. (2012)
Asbjørn Følstad,
Effie Law, and Kasper Hornbæk.
2012.
Analysis in Practical Usability Evaluation: A
Survey Study. In
*Proceedings of the SIGCHI Conference on Human Factors in Computing Systems**(CHI ’12)*. Association for Computing Machinery, New York, NY, USA, 2127–2136. https://doi.org/10.1145/2207676.2208365 - Gao et al. (2024) Jie Gao, Yuchen Guo, Gionnieve Lim, Tianqin Zhang, Zheng Zhang, Toby Jia-Jun Li, and Simon Tangi Perrault. 2024. CollabCoder: A Lower-barrier, Rigorous Workflow for Inductive Collaborative Qualitative Analysis with Large Language Models. arXiv:2304.07366 [cs] http://arxiv.org/abs/2304.07366
- Gebreegziabher et al. (2023)
Simret Araya Gebreegziabher,
Zheng Zhang, Xiaohang Tang,
Yihao Meng, Elena L. Glassman, and
Toby Jia-Jun Li. 2023.
PaTAT: Human-AI Collaborative Qualitative
Coding with Explainable Interactive Rule Synthesis. In
*Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems**(CHI ’23)*. Association for Computing Machinery, New York, NY, USA, 1–19. https://doi.org/10.1145/3544548.3581352 - Gur et al. (2023)
Izzeddin Gur, Hiroki
Furuta, Austin V. Huang, Mustafa
Safdari, Yutaka Matsuo, Douglas Eck,
and Aleksandra Faust. 2023.
A Real-World WebAgent with Planning, Long
Context Understanding, and Program Synthesis. In
*The Twelfth International Conference on Learning Representations*. https://openreview.net/forum?id=9JQtrumvg8 - Gurcan (2024) Onder Gurcan. 2024. LLM-Augmented Agent-Based Modelling for Social Simulations: Challenges and Opportunities. https://doi.org/10.48550/arXiv.2405.06700 arXiv:2405.06700 [physics]
- He et al. (2024) Hongliang He, Wenlin Yao, Kaixin Ma, Wenhao Yu, Yong Dai, Hongming Zhang, Zhenzhong Lan, and Dong Yu. 2024. WebVoyager: Building an End-to-End Web Agent with Large Multimodal Models. arXiv:2401.13919 [cs] http://arxiv.org/abs/2401.13919
- Hertzum and Jacobsen (2003)
Morten Hertzum and
Niels Ebbe Jacobsen. 2003.
The Evaluator Effect: A Chilling Fact About
Usability Evaluation Methods.
*International Journal of Human-Computer Interaction*(Feb. 2003). https://doi.org/10.1207/S15327590IJHC1501_14 - Hua et al. (2024) Wenyue Hua, Mengting Wan, Shashank Vadrevu, Ryan Nadel, Yongfeng Zhang, and Chi Wang. 2024. Interactive Speculative Planning: Enhance Agent Efficiency through Co-design of System and User Interface. https://doi.org/10.48550/arXiv.2410.00079 arXiv:2410.00079 [cs]
- Kahneman (2011)
Daniel Kahneman.
2011.
Thinking, fast and slow.
*Farrar, Straus and Giroux*(2011). - Kuang et al. (2023)
Emily Kuang, Ehsan
Jahangirzadeh Soure, Mingming Fan, Jian
Zhao, and Kristen Shinohara.
2023.
Collaboration with Conversational AI Assistants
for UX Evaluation: Questions and How to Ask Them (Voice
vs. Text). In
*Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems**(CHI ’23)*. Association for Computing Machinery, New York, NY, USA, 1–15. https://doi.org/10.1145/3544548.3581247 - Kuang et al. (2022)
Emily Kuang, Xiaofu Jin,
and Mingming Fan. 2022.
“Merging Results Is No Easy Task”: An
International Survey Study of Collaborative Data Analysis Practices Among
UX Practitioners. In
*Proceedings of the 2022 CHI Conference on Human Factors in Computing Systems**(CHI ’22)*. Association for Computing Machinery, New York, NY, USA, 1–16. https://doi.org/10.1145/3491102.3517647 - Lee et al. ([n. d.]) Kyuwon Lee, Simone Paci, Jeongmin Park, Hye Young You, and Sylvan Zheng. [n. d.]. Applications of GPT in Political Science Research. ([n. d.]).
- Lewis (2012)
James R Lewis.
2012.
Usability Testing.
*Handbook of human factors and ergonomics*(2012), 1267–1312. https://doi.org/10.1002/9781118131350.ch46 - Li et al. (2024b) Junkai Li, Siyu Wang, Meng Zhang, Weitao Li, Yunghwei Lai, Xinhui Kang, Weizhi Ma, and Yang Liu. 2024b. Agent Hospital: A Simulacrum of Hospital with Evolvable Medical Agents. https://doi.org/10.48550/arXiv.2405.02957 arXiv:2405.02957 [cs]
- Li et al. (2024a) Tianshi Li, Sauvik Das, Hao-Ping Lee, Dakuo Wang, Bingsheng Yao, and Zhiping Zhang. 2024a. Human-Centered Privacy Research in the Age of Large Language Models. https://doi.org/10.48550/arXiv.2402.01994 arXiv:2402.01994 [cs]
- Lu et al. (2025) Yuxuan Lu, Jing Huang, Yan Han, Bennet Bei, Yaochen Xie, Dakuo Wang, Jessie Wang, and Qi He. 2025. Beyond Believability: Accurate Human Behavior Simulation with Fine-Tuned LLMs. https://doi.org/10.48550/arXiv.2503.20749 arXiv:2503.20749 [cs]
- Ma et al. (2024) Kaixin Ma, Hongming Zhang, Hongwei Wang, Xiaoman Pan, Wenhao Yu, and Dong Yu. 2024. LASER: LLM Agent with State-Space Exploration for Web Navigation. https://doi.org/10.48550/arXiv.2309.08172 arXiv:2309.08172 [cs]
- Nakano et al. (2022) Reiichiro Nakano, Jacob Hilton, Suchir Balaji, Jeff Wu, Long Ouyang, Christina Kim, Christopher Hesse, Shantanu Jain, Vineet Kosaraju, William Saunders, Xu Jiang, Karl Cobbe, Tyna Eloundou, Gretchen Krueger, Kevin Button, Matthew Knight, Benjamin Chess, and John Schulman. 2022. WebGPT: Browser-assisted Question-Answering with Human Feedback. https://doi.org/10.48550/arXiv.2112.09332 arXiv:2112.09332 [cs]
- Nørgaard and Hornbæk (2006)
Mie Nørgaard and
Kasper Hornbæk. 2006.
What Do Usability Evaluators Do in Practice? An
Explorative Study of Think-Aloud Testing. In
*Proceedings of the 6th Conference on Designing Interactive Systems**(DIS ’06)*. Association for Computing Machinery, New York, NY, USA, 209–218. https://doi.org/10.1145/1142405.1142439 - Park et al. (2023)
Joon Sung Park, Joseph
O’Brien, Carrie Jun Cai, Meredith Ringel
Morris, Percy Liang, and Michael S.
Bernstein. 2023.
Generative Agents: Interactive Simulacra of
Human Behavior. In
*Proceedings of the 36th Annual ACM Symposium on User Interface Software and Technology**(UIST ’23)*. Association for Computing Machinery, New York, NY, USA, 1–22. https://doi.org/10.1145/3586183.3606763 - Park et al. (2024) Joon Sung Park, Carolyn Q. Zou, Aaron Shaw, Benjamin Mako Hill, Carrie Cai, Meredith Ringel Morris, Robb Willer, Percy Liang, and Michael S. Bernstein. 2024. Generative Agent Simulations of 1,000 People. https://doi.org/10.48550/arXiv.2411.10109 arXiv:2411.10109 [cs]
- Peris et al. (2023)
Charith Peris, Christophe
Dupuy, Jimit Majmudar, Rahil Parikh,
Sami Smaili, Richard Zemel, and
Rahul Gupta. 2023.
Privacy in the Time of Language Models. In
*Proceedings of the Sixteenth ACM International Conference on Web Search and Data Mining**(WSDM ’23)*. Association for Computing Machinery, New York, NY, USA, 1291–1292. https://doi.org/10.1145/3539597.3575792 - Qian et al. (2024) Chen Qian, Wei Liu, Hongzhang Liu, Nuo Chen, Yufan Dang, Jiahao Li, Cheng Yang, Weize Chen, Yusheng Su, Xin Cong, Juyuan Xu, Dahai Li, Zhiyuan Liu, and Maosong Sun. 2024. ChatDev: Communicative Agents for Software Development. https://doi.org/10.48550/arXiv.2307.07924 arXiv:2307.07924 [cs]
- Ren and Kraut (2014)
Yuqing Ren and Robert E
Kraut. 2014.
Agent based modeling to inform the design of
multiuser systems.
In
*Ways of Knowing in HCI*. Springer, 395–419. - Särkelä and Suoranta (2020)
Elina Särkelä and
Juha Suoranta. 2020.
The Method of Empathy-Based Stories as a
Tool for Research and Teaching.
*The Qualitative Report*25, 2 (Feb. 2020), 399–415. https://doi.org/10.46743/2160-3715/2020.4124 - Schmidgall et al. (2024) Samuel Schmidgall, Rojin Ziaei, Carl Harris, Eduardo Reis, Jeffrey Jopling, and Michael Moor. 2024. AgentClinic: A Multimodal Agent Benchmark to Evaluate AI in Simulated Clinical Environments. arXiv:2405.07960 [cs] http://arxiv.org/abs/2405.07960
- Schmidt et al. (2024)
Albrecht Schmidt, Passant
Elagroudy, Fiona Draxler, Frauke
Kreuter, and Robin Welsch.
2024.
Simulating the Human in HCD with
ChatGPT: Redesigning Interaction Design with AI.
*interactions*31, 1 (Jan. 2024), 24–31. https://doi.org/10.1145/3637436 - Shao et al. (2024) Yijia Shao, Tianshi Li, Weiyan Shi, Yanchen Liu, and Diyi Yang. 2024. PrivacyLens: Evaluating Privacy Norm Awareness of Language Models in Action. https://doi.org/10.48550/arXiv.2409.00138 arXiv:2409.00138 [cs]
- Shaw (1996)
Debora Shaw.
1996.
Handbook of Usability Testing: How to Plan,
Design, and Conduct Effective Tests.
*Journal of the American Society for Information Science*47, 3 (March 1996), 258–259. https://doi.org/10.1002/(SICI)1097-4571(199603)47:3{$<$}258::AID-ASI18{$>$}3.0.CO;2-# - Sodhi et al. (2024) Paloma Sodhi, S. R. K. Branavan, Yoav Artzi, and Ryan McDonald. 2024. SteP: Stacked LLM Policies for Web Actions. https://doi.org/10.48550/arXiv.2310.03720 arXiv:2310.03720 [cs]
- Stahlke et al. (2019)
Samantha . Stahlke, Atiya
Nova, and Pejman Mirza-Babaei.
2019.
Artificial Playfulness: A Tool for
Automated Agent-Based Playtesting. In
*Extended Abstracts of the 2019 CHI Conference on Human Factors in Computing Systems**(CHI EA ’19)*. Association for Computing Machinery, New York, NY, USA, 1–6. https://doi.org/10.1145/3290607.3313039 - Su et al. (2024)
Hongjin Su, Ruoxi Sun,
Jinsung Yoon, Pengcheng Yin,
Tao Yu, and Sercan O. Arik.
2024.
Learn-by-Interact: A Data-Centric Framework For
Self-Adaptive Agents in Realistic Environments. In
*The Thirteenth International Conference on Learning Representations*. https://openreview.net/forum?id=3UKOzGWCVY - Sun et al. (2025) Haoxiang Sun, Yingqian Min, Zhipeng Chen, Wayne Xin Zhao, Zheng Liu, Zhongyuan Wang, Lei Fang, and Ji-Rong Wen. 2025. Challenging the Boundaries of Reasoning: An Olympiad-Level Math Benchmark for Large Language Models. https://doi.org/10.48550/arXiv.2503.21380 arXiv:2503.21380 [cs]
- Taeb et al. (2024)
Maryam Taeb, Amanda
Swearngin, Eldon Schoop, Ruijia Cheng,
Yue Jiang, and Jeffrey Nichols.
2024.
AXNav: Replaying Accessibility Tests from
Natural Language. In
*Proceedings of the 2024 CHI Conference on Human Factors in Computing Systems**(CHI ’24)*. Association for Computing Machinery, New York, NY, USA, 1–16. https://doi.org/10.1145/3613904.3642777 - Thomas (2006)
David R. Thomas.
2006.
A General Inductive Approach for Analyzing
Qualitative Evaluation Data.
*American Journal of Evaluation*27, 2 (2006), 237–246. https://doi.org/10.1177/1098214005283748 arXiv:https://doi.org/10.1177/1098214005283748 - Wang et al. (2019)
Dakuo Wang, Justin D.
Weisz, Michael Muller, Parikshit Ram,
Werner Geyer, Casey Dugan,
Yla Tausczik, Horst Samulowitz, and
Alexander Gray. 2019.
Human-AI Collaboration in Data Science:
Exploring Data Scientists’ Perceptions of Automated AI.
*Proceedings of the ACM on Human-Computer Interaction*3, CSCW (Nov. 2019), 1–24. https://doi.org/10.1145/3359313 arXiv:1909.02309 [cs] - Wang et al. (2024)
Lei Wang, Chen Ma,
Xueyang Feng, Zeyu Zhang,
Hao Yang, Jingsen Zhang,
Zhiyuan Chen, Jiakai Tang,
Xu Chen, Yankai Lin,
Wayne Xin Zhao, Zhewei Wei, and
Ji-Rong Wen. 2024.
A Survey on Large Language Model Based
Autonomous Agents.
*Frontiers of Computer Science*18, 6 (Dec. 2024), 186345. https://doi.org/10.1007/s11704-024-40231-1 arXiv:2308.11432 [cs] - Wei et al. (2023) Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Brian Ichter, Fei Xia, Ed Chi, Quoc Le, and Denny Zhou. 2023. Chain-of-Thought Prompting Elicits Reasoning in Large Language Models. https://doi.org/10.48550/arXiv.2201.11903 arXiv:2201.11903 [cs]
- Wharton et al. (1992)
Cathleen Wharton, Janice
Bradford, Robin Jeffries, and Marita
Franzke. 1992.
Applying Cognitive Walkthroughs to More Complex
User Interfaces: Experiences, Issues, and Recommendations. In
*Proceedings of the SIGCHI Conference on Human Factors in Computing Systems - CHI ’92*. ACM Press, Monterey, California, United States, 381–388. https://doi.org/10.1145/142750.142864 - Xiang et al. (2024)
Wei Xiang, Hanfei Zhu,
Suqi Lou, Xinli Chen,
Zhenghua Pan, Yuping Jin,
Shi Chen, and Lingyun Sun.
2024.
SimUser: Generating Usability Feedback by
Simulating Various Users Interacting with Mobile Applications. In
*Proceedings of the CHI Conference on Human Factors in Computing Systems**(CHI ’24)*. Association for Computing Machinery, New York, NY, USA, 1–17. https://doi.org/10.1145/3613904.3642481 - Xie et al. (2024) Chengxing Xie, Canyu Chen, Feiran Jia, Ziyu Ye, Shiyang Lai, Kai Shu, Jindong Gu, Adel Bibi, Ziniu Hu, David Jurgens, James Evans, Philip Torr, Bernard Ghanem, and Guohao Li. 2024. Can Large Language Model Agents Simulate Human Trust Behavior? https://doi.org/10.48550/arXiv.2402.04559 arXiv:2402.04559 [cs]
- Yang et al. (2024) Ke Yang, Yao Liu, Sapana Chaudhary, Rasool Fakoor, Pratik Chaudhari, George Karypis, and Huzefa Rangwala. 2024. AgentOccam: A Simple Yet Strong Baseline for LLM-Based Web Agents. https://doi.org/10.48550/arXiv.2410.13825 arXiv:2410.13825 [cs]
- Yao et al. (2022)
Shunyu Yao, Howard Chen,
John Yang, and Karthik R. Narasimhan.
2022.
WebShop: Towards Scalable Real-World Web
Interaction with Grounded Language Agents. In
*Advances in Neural Information Processing Systems*. https://openreview.net/forum?id=R9KnuFlvnU - Yao et al. (2023) Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao. 2023. ReAct: Synergizing Reasoning and Acting in Language Models. https://doi.org/10.48550/arXiv.2210.03629 arXiv:2210.03629 [cs]
- Zhang et al. (2025b) Shao Zhang, Xihuai Wang, Wenhao Zhang, Chaoran Li, Junru Song, Tingyu Li, Lin Qiu, Xuezhi Cao, Xunliang Cai, Wen Yao, Weinan Zhang, Xinbing Wang, and Ying Wen. 2025b. Leveraging Dual Process Theory in Language Agent Framework for Real-time Simultaneous Human-AI Collaboration. https://doi.org/10.48550/arXiv.2502.11882 arXiv:2502.11882 [cs]
- Zhang et al. (2025a) Zhiping Zhang, Bingcan Guo, and Tianshi Li. 2025a. Privacy Leakage Overshadowed by Views of AI: A Study on Human Oversight of Privacy in Language Model Agent. https://doi.org/10.48550/arXiv.2411.01344 arXiv:2411.01344 [cs]
- Zhang et al. (2023)
Zheng Zhang, Zheng Ning,
Chenliang Xu, Yapeng Tian, and
Toby Jia-Jun Li. 2023.
PEANUT: A Human-AI Collaborative Tool for
Annotating Audio-Visual Data. In
*Proceedings of the 36th Annual ACM Symposium on User Interface Software and Technology**(UIST ’23)*. ACM, San Francisco CA USA, 1–18. https://doi.org/10.1145/3586183.3606776 - Zhou et al. (2024b) Shuyan Zhou, Frank F. Xu, Hao Zhu, Xuhui Zhou, Robert Lo, Abishek Sridhar, Xianyi Cheng, Tianyue Ou, Yonatan Bisk, Daniel Fried, Uri Alon, and Graham Neubig. 2024b. WebArena: A Realistic Web Environment for Building Autonomous Agents. arXiv:2307.13854 [cs] http://arxiv.org/abs/2307.13854
- Zhou et al. (2024a) Zixuan Zhou, Xuefei Ning, Ke Hong, Tianyu Fu, Jiaming Xu, Shiyao Li, Yuming Lou, Luning Wang, Zhihang Yuan, Xiuhong Li, Shengen Yan, Guohao Dai, Xiao-Ping Zhang, Yuhan Dong, and Yu Wang. 2024a. A Survey on Efficient Inference for Large Language Models. https://doi.org/10.48550/arXiv.2404.14294 arXiv:2404.14294 [cs]

## Appendix A Prompt

### A.1. Persona Generation

| Participant ID | Trustworthy | Realistic | Helpful | Insightful | Clear | Easy to Comprehend |
|---|---|---|---|---|---|---|
| P1 | 4 | 3 | 4 | 4 | 5 | 5 |
| P2 | 5 | 4 | 3 | 4 | 5 | 4 |
| P3 | 1 | 2 | 2 | 2 | 1 | 2 |
| P4 | 4 | 3 | 4 | 4 | 5 | 5 |
| P5 | 4 | 3 | 4 | 4 | 4 | 4 |
| Average | 3.6 | 3.0 | 3.4 | 3.6 | 4.0 | 4.0 |
| Std Dev | 1.52 | 0.71 | 0.89 | 0.89 | 1.73 | 1.22 |

| Participant ID | Action Trace | Simulation Replay | Reasoning Trace | Final Outcome | Agent Interview Interface |
|---|---|---|---|---|---|
| P1 | 4 | 2 | 4 | 4 | 5 |
| P2 | 3 | 2 | 3 | 4 | 5 |
| P3 | 5 | 2 | 4 | 5 | 4 |
| P4 | 5 | 3 | 2 | 5 | 5 |
| P5 | 4 | 5 | 4 | 5 | 5 |
| Average | 4.2 | 2.8 | 3.4 | 4.6 | 4.8 |
| Std Dev | 0.84 | 1.3 | 0.89 | 0.55 | 0.45 |

### A.2. Perceive Module

### A.3. Planning Module

### A.4. Action Module

### A.5. Reflection Module

### A.6. Wonder Module

## Appendix B Example Data

### B.1. Persona

### B.2. Action Trace

### B.3. Reasoning Trace

This example is filtered for readability.