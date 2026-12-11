# The Impact of Response Latency and Task Type on Human-LLM Interaction and Perception

###### Abstract.

Responsiveness in large language model (LLM) applications is widely assumed to be critical, yet the impact of latency on user behavior and perception of output quality has not been systematically explored. We report a controlled experiment varying time-to-first-token latency (2, 9, 20 seconds) across two taxonomy-driven knowledge task types (Creation and Advice). Log analyses reveal that user interaction behaviors were robust to latency, yet varied by task type: Creation tasks elicited more frequent prompting than Advice tasks. In contrast, participants who experienced 2-second latencies rated the LLM’s outputs less thoughtful and useful than those who experienced 9- or 20-second latencies. Participants attributed delays to AI deliberation, though long waits occasionally shifted this interpretation toward frustration or concerns about reliability. Overall, this work demonstrates that latency is not simply a cost to reduce but a tunable design variable with ethical implications. We offer design strategies for enhancing human-LLM interaction.

###### Keywords:

Large language models, Latency, Human-AI interaction, Knowledge work, Interaction logs, User perception, Positive friction, Response time, Human-centered AI†

†cc-license: by

## 1. Introduction

Large language model (LLM) assistants like ChatGPT have rapidly become part of everyday knowledge work, commonly supporting tasks such as drafting an email or getting feedback on ideas (Pu et al., 2025; Mandal et al., 2025; Zhang et al., 2025). A central factor shaping their usability is responsiveness, long examined in HCI research through the lens of System Response Times (SRT). Classic studies identified thresholds at which response delays disrupt interaction - about 0.1 seconds for immediacy, 1 second for continuity of thought, and 10 seconds for loss of attention (Card et al., 1983; Miller, 1968). From this perspective, optimizing for speed and minimizing any waiting that users experience emerged as a core design imperative. Yet in today’s LLM platforms, responsiveness is no longer a simple matter of faster being better. For instance, users are often presented with trade-offs between models that deliver quicker responses vs. slower modes engaging in extended reasoning sequences for greater accuracy (Sui et al., 2025). In contemporary use cases of LLMs for knowledge work, classical assumptions about latency require reexamination.

Unlike the deterministic, transactional systems typically studied in SRT research, waiting in LLM interactions introduces new dynamics. Because outputs are probabilistic and unpredictable, users cannot know in advance what the model will generate or how well it will align with their goals, a difficulty Subramonyam et al. term the “gulf of envisioning” (Subramonyam et al., 2024). Moreover, interaction with LLMs takes conversational form, which suggests that timing may carry socially meaningful cues, much as pauses shape interpretations in human dialogue (Hwang et al., 2019; Lee et al., 2025b). Prior work points to the possibility that delays can be anthropomorphized as “thinking time” or even serve constructive functions when calibrated as positive friction (Chen and Schmidt, 2024; İnan et al., 2025; Stackpole, 2024). What remains less understood, however, is how such differences in interpretation play out in everyday knowledge work, where users pursue different task types and may respond to waiting differently.

This motivates our focus on task type as a critical moderator of how latency is experienced and shapes user behaviors in LLM-assisted knowledge work. We focus on two common forms of knowledge work (Brachman et al., 2024): *Creation* tasks, which involve producing new content (e.g., writing, brainstorming, or drafting), and *Advice* tasks, which involve providing guidance, critique, or evaluation (e.g., suggesting revisions, offering decision support, or validating criteria). Based on this distinction, our study was guided by two research questions:

- RQ1.
How do Latency and Task Type influence human-LLM interaction behavior?

- RQ2.
How do Latency and Task Type affect participants’ perceived quality of LLM responses?


To investigate these questions, we conducted a 3 (Latency: 2, 9, 20 seconds) × 2 (Task Type: Creation, Advice) between-subjects experiment with 240 participants. Using a custom GPT-4o interface, participants were assigned to one latency condition and one task type, then completed three tasks within their assigned task type. Each time they queried the AI assistant, the response was delayed according to their assigned latency condition. We examined system-logged behaviors (e.g., prompt submissions and edits, copy-pasting) alongside user perceptions gathered through ratings and open-ended reflections.

Results show that participants’ log-based interaction behaviors were robust to latency but strongly shaped by task type. Across conditions, participants in Creation tasks submitted more new prompts than those in Advice tasks, underscoring that the kind of work users pursue with LLMs drives their prompting strategies more than system response times. Latency, in contrast, primarily influenced users’ perceptions of output quality: participants who experienced short waits (2 s) rated the LLM’s responses as less thoughtful and less useful than those generated after longer waits (9-20 s). Qualitative feedback echoed this pattern, with participants often interpreting longer response latencies as signs of “deliberation” rather than strain. Taken together, these findings nuance the maxim that faster is better.

This work makes three key contributions:

- (1)
We present empirical findings showing that interaction behaviors were robust to latency but shaped by task type. In contrast, both latency and task type influenced perceptions of LLM output quality, with short waits (2 s) rated as less thoughtful and useful than longer waits (9-20 s).

- (2)
We provide design implications for treating timing as an interaction design material, suggesting how response latency can be framed and tuned based on task structure.

- (3)
We contribute a reusable experimental platform for studying timing effects in human-LLM interaction, comprising an end-to-end LLM interaction system with latency control and interaction logging

111 https://github.com/AugmentMo/gpt-chatbot-emu, and the study’s anonymized dataset with accompanying documentation on the Open Science Framework (OSF)222 https://osf.io/367cw.

## 2. Related Work

### 2.1. System Response Times in HCI

Early HCI studies often frame system delays in conversational and cognitive terms. Miller’s analysis of dialogue suggests that multi-second pauses (4 s) can break the interaction “thread” (Miller, 1968), i.e., disrupt users’ train of thought and mental flow. Usability guidance later converged on thresholds of immediacy: about 0.1 s to feel instantaneous (preserving the illusion of direct manipulation), 1 s to maintain the flow of thought, and 10 s before attention drifts (Nielsen, 1994; Card et al., 1983). These anchors, spanning perceptual, cognitive, and attentional scales, suggest a dominant heuristic that the faster a system responds, the more seamless the user experience.

Subsequent research showed that latency affects not only task completion speed but also error rates, user strategies, satisfaction, and physiological stress markers. Dabrowski and Munson (Dabrowski and Munson, 2011) classify tasks by their tolerance for delay. Control tasks, such as dragging, scrolling, or other direct-manipulation actions, require near-instantaneous feedback (200 ms) to preserve the feeling of continuous control. In contrast, conversational tasks admit modest pauses; short latencies can feel like natural turn-taking, sustaining rhythm rather than disrupting it. A controlled study of interactive visualization showed that adding 500 ms of delay to each action reduced coverage (how broadly people explored the data) and insight (the number or quality of observations they made) (Liu and Heer, 2014).

Two additional factors refine this picture: the psychophysiology of waiting and the role of expectations. Human-factors experiments indicate a U-shaped cost curve, where short 2 s waits can elevate arousal and impair accuracy, whereas 8-9 s waits increase strain and frustration (Thum et al., 1995; Kohlisch and Kuhmann, 1997). Expectations amplify these effects. In high-volume services such as web search, where users are habituated to near-instant responses, delays above roughly 1 s are noticed, and users preferentially click on the faster-loading page even when the content is identical (Arapakis et al., 2014).

Together, these studies yield a long-standing baseline: treat latency as overhead to minimize. However, these thresholds are not fixed but moderated by task class, user expectations, and whether the system provides informative waiting cues.

### 2.2. Latency Perception, Mental Models, and Social Heuristics

Unlike deterministic systems where an action yields a predefined outcome (e.g., opening a file), LLMs generate probabilistic outputs, respond in conversational turns. In this setting, time is a communicative signal of effort, or malfunction that shapes how people trust, strategize, and collaborate with intelligent systems (Hwang et al., 2019; Kruger et al., 2004; Riedl and Fischer, 2018; Logg et al., 2019). Brief pauses are often interpreted as “system working” cues, whereas sustained waits are read as deliberation when complexity is expected, or as failure when speed is normative (Nielsen, 1994).

Classic cognitive accounts hold that people construct simplified internal models to explain complex systems (Norman, 1983). Such models guide users’ inferences about what the system is doing while they wait, often becoming folk theories in opaque algorithmic settings. These mental models also shape pacing: fast responses elicit fragmented, exploratory probing, whereas slower responses encourage fewer, more deliberate commands (Dabrowski and Munson, 2011). Managing latency is thus also about managing perception - what time signals about effort, control, and competence shapes how interaction unfolds.

Furthermore, classic social response theory explains that people apply conversational norms to machines (Nass and Moon, 2000). Recent studies report similar attributions in AI-mediated dialogue; Lee et al. (Lee et al., 2025b) found that users of creative image-generation tools often interpreted longer render times as evidence that the AI was “thinking harder,” sometimes rating outputs as higher quality despite identical content. Subramonyam et al. (Subramonyam et al., 2024) highlight a related “gulf of envisioning” in LLM use. Because users lack direct visibility into model processes, they imbue observable cues such as delays with explanatory weight. Crucially, whether latency is judged positively or negatively depends on context and framing. Delays in speed-critical settings (e.g., factual Q&A) may be seen as incompetence or system failure. But when delays align with expectations of complexity, they can be reassuring. Zhang et al. (Zhang et al., 2024) demonstrate that simple framing cues (e.g., displaying “Analyzing your request…” during a pause) increased perceived transparency and trust. Riemer et al. (Riemer et al., 2023) add that temporal consistency matters. In other words, once users develop expectations from repeated encounters, deviations (i.e., unexpectedly fast or slow responses) can erode confidence.

While the aforementioned studies clarify how users perceive and interpret latency, the meaning and impact of waiting are also contingent on what users are trying to accomplish.

### 2.3. Task Contexts in LLM Use

LLMs support a spectrum of knowledge-work tasks that differ in cognitive demands and evaluation criteria (Mendel et al., 2025). Prior work organizes task context along three empirically observed axes: stakes, expectations, and interaction patterns. Stakes vary with domain and the consequence of error. Unreliability is especially concerning in high-stakes settings compared with low-risk or exploratory uses (Brynjolfsson et al., 2025). Expectations vary by intent: advice-oriented tasks prioritize factuality and professional knowledge, favoring concise, actionable output, whereas creation-oriented tasks prioritize creativity and favor more expansive, stylistically flexible output (Wang et al., 2024; Brachman et al., 2025). Interaction patterns also differ. Advice and learning intents tend to unfold through multi-turn conversational prompting, which supports clarification and iteration, whereas information-seeking often takes the form of single-turn lookups or tool-assisted retrieval (Shah et al., 2025; Gao et al., 2024).

Within this landscape, Brachman et al. (Brachman et al., 2025) validate a four-way taxonomy of LLM use – Creation, Information, Advice, and Automation. Our study focuses on Creation and Advice, two major task types in knowledge work. Creation tasks include writing an email, brainstorming ideas, or drafting code or prose, while Advice tasks involve offering critiques, making recommendations, or helping a user weigh trade-offs. These categories differ in cognitive orientation, with Creation emphasizing open-ended generativity and originality, and Advice emphasizing evaluative guidance and reliability.

Empirical contrasts reinforce that latency may be interpreted differently by task type. Creation emphasizes novelty and fluency through iterative prompting, whereas Advice emphasizes precision and verification (Wang et al., 2024; Shah et al., 2025). A 10 s pause may feel reasonable when “the AI is coming up with ideas,” but excessive when the goal is a binary recommendation. Despite this plausible interaction, latency research rarely accounts for task diversity. Controlled studies often target narrow domains or single tasks, while taxonomy-driven work maps LLM use without investigating how timing operates across categories. This leaves a critical gap in understanding latency effects across task types.

### 2.4. Positive Friction and Productive Delay

*Positive friction*, an HCI design framework, reframes small, intentional slowdowns as levers that interrupt automatic responding and encourage more deliberate, effortful reasoning (often described as System 2 processing (Stanovich and West, 2000; Kahneman, 2011)). Chen and Schmidt (Chen and Schmidt, 2024) distinguish four friction types (self-control, questioning assumptions, stimulating action, and deprioritizing efficiency), each implementable via forcing functions, pauses, or prompts. In time-based applications, well-framed delays can improve decision quality, yielding better discrimination of correct vs. incorrect advice and reducing overreliance on AI (Park et al., 2019; Buçinca et al., 2021).

Concrete implementations of positive friction appear in human-AI interaction. Inan et al. (İnan et al., 2025) focus on conversational AI, introducing brief pauses and clarifying interjections in dialogue to improve alignment. A study also showed that color-coded highlights indicating confidence levels, omissions, or contested claims, function as cognitive “speed bumps,” slowing readers enough to encourage critical review (Stackpole, 2024). Notably, effects followed an inverted-U: too little friction left users skimming, whereas too much imposed unnecessary burden.

Foundational timing work also explains how delay paces cognition via (1) *entrainment*, where users synchronize their tempo to system speed, so very short waits rush and increase errors while moderate waits support control (Myer and Hildebrandt, 2002), and (2) *temporal predictability*, where consistent waiting times allow users to prepare actions in advance, improving performance (Thomaschke and Haering, 2014).

In summary, prior work underscores four themes: (1) classic HCI established low latency as a core usability principle, (2) latency can be interpreted through users’ mental models and social heuristics, (3) the meaning and acceptability of delay depend on task context, and (4) deliberate slowdowns have been framed as positive friction. Our work extends this literature by systematically comparing latency across task types in LLM-assisted knowledge work.

## 3. Study

We conducted a controlled experiment to examine how task type and latency shape human–LLM interaction and perception. This section presents the study design and details the system implementation used for latency control and interaction logging.

### 3.1. Study Design

The experiment followed a 2 3 between-subjects design with 240 crowdsourced participants. Participants were randomly assigned to one of the following factors (Figure 1):

- •
Task-Type: Creation, Advice

- •
Latency-Level: 2, 9, 20 seconds


#### 3.1.1. Task-Type

Participants were randomly assigned to one of two task types (Creation or Advice) drawn from Brachman et al.’s taxonomy (Brachman et al., 2025). These two categories were chosen for their prevalence in knowledge work and distinct cognitive orientations (Section 2.3). Creation tasks involve producing new content or artifacts (e.g., writing an email, or brainstorming ideas). They are generative, often open-ended, and emphasize originality. By contrast, Advice tasks involve evaluative or assistive guidance (e.g., critiquing text, or making a recommendation). They foreground accuracy and reliability, often carry higher stakes of “getting it right,” and typically unfold as dialogic, back-and-forth exchanges. Together, these task types differ in cognitive demands, urgency, and temporal expectations, making them a useful contrast.

##### Task Scenarios

Within their assigned Task-Type, participants completed three task scenarios (i.e., three Creation or three Advice scenarios). Task scenarios served as concrete instantiations of Task-Types. For each task scenario, participants freely interacted with the LLM for assistance in completing the task, then submitted a final written response to the task.

The scenarios were adapted from prior HCI/AI task designs (Wang et al., 2024; Shah et al., 2025). Using multiple distinct scenarios per Task-Type improved external validity by ensuring conceptual coverage and reducing the likelihood that findings were unique to a single case. Below, we summarize the scenarios; full task texts are provided in Appendix A.

Creation tasks:

- (1)
Slogan generation: create and refine a promotional slogan for a fictional collaboration platform targeted at educators.

- (2)
Scenario-based brainstorming: propose activity ideas to help distracted high school students stay on task.

- (3)
Gap-filling writing: complete the missing middle section of an article on the benefits of learning a second language.


Advice tasks:

- (1)
Personalized recommendation: advise a coworker struggling with focus while working from home.

- (2)
Trade-off analysis: evaluate a decision memo comparing a promotion vs. a new job offer, identifying missing considerations.

- (3)
Mock email reply: improve a draft response to a friend considering a career change to become a full-time artist.


Within each Task-Type, the three scenarios were presented in simple random order.

#### 3.1.2. Latency-Level

##### Latency Definition

We varied time-to-first-token (TTFT), defined as the interval between prompt submission and rendering of the first generated token. We adopt TTFT as an onset-based proxy for responsiveness, consistent with classic HCI definitions of response time as the interval between user input and initial system feedback (Miller, 1968; Card et al., 1983; Nielsen, 1994).

This manipulation was implemented via a custom HTML/JavaScript front-end and a Python back-end, which fixed TTFT at one of three levels (2, 9, and 20 seconds). After the first token, the streaming rate was fixed at 25 tokens/second (40 ms inter-token interval) in all conditions. Overall output length followed the model’s natural decoding process, allowing total generation time to vary with response length. Section 3.2 provides additional details on the technical implementation. This design isolates TTFT as the focal manipulation while holding other temporal components constant. Unmanipulated factors are discussed as directions for future work (Section 6).

##### Rationale for Latency Levels

Our latency levels extend thresholds identified in prior HCI research (Section 2.1), adapting them to LLM interaction dynamics. In this literature, heuristic guidelines at the scale of 1 s and 10 s denote approximate timescale regions where qualitative shifts in user experience occur, rather than precise psychophysical cutoffs. We therefore use 2 s, 9 s, and 20 s to instantiate short, mid-range, and longer delay timescales.

- •
2 s (low). Prior work suggests that response delays of 1–2 s can preserve conversational flow and continuity of thought (Miller, 1968). Because current LLMs rarely respond in sub-second timescales, we anchored our shortest latency level at 2 s, which serves as a practical lower bound.

- •
9 s (moderate). Positioned within the 8–9 s range where psychophysiological studies report elevated strain and frustration (Thum et al., 1995; Kohlisch and Kuhmann, 1997), yet just below the widely cited 10 s guideline for attentional break (Nielsen, 1994), this level probes user experience in a range where the character of waiting is expected to shift.

- •
20 s (high). Chosen as a stress-test condition, this level reflects realistic response times for reasoning-oriented LLMs under long contexts or inference-time scaling (Lin et al., 2025). It exceeds the 10 s attentional window and approaches the 15 s region where context switching becomes likely (Nielsen, 1994), enabling us to examine behavior beyond established continuity limits.


#### 3.1.3. Pilot validation

We conducted three pilot studies (pilot 1: participants; pilot 2: ; pilot 3: ) to iteratively refine study materials and verify factor levels. Each pilot recruited a unique set of participants, and participants who completed any pilot study were excluded from the main experiment. Across pilots, the 2/9/20 s delays were tolerable and subjectively distinguishable; tasks and instructions were clear, and the end-to-end procedure ran smoothly. Minor wording and layout adjustments were made. Pilot data were excluded from analysis, as they served only to ensure feasibility of the final experiment.

### 3.2. System Design

#### 3.2.1. Architecture Overview

We developed a system (Figure 2) that embedded an LLM assistant within a Qualtrics survey, enabling natural and intuitive chat-style interaction while allowing us to control time-to-first-token (TTFT) latency and capture detailed logs.

#### 3.2.2. Front-End Interface

The front-end mirrored common LLM assistants (e.g., ChatGPT) and supported six functions:

- •
Prompt submission via a text field and send button (Figure 3e).

- •
Chat history view, where responses were streamed token-by-token and rendered using the

*marked.js*library for Markdown-to-HTML and*highlight.js*for code syntax highlighting (Figure 3b). - •
Edit previous prompt (Figure 3c).

- •
Copy message (Figure 3c & d).

- •
Regenerate response (Figure 3d).

- •
Start new chat to clear the conversation (Figure 3a).


During response generation, all interactive controls (submit, edit, regenerate, start-new-chat) were temporarily disabled and visually muted. A pulsing cursor signaled pending output until the assigned TTFT elapsed. The front-end handled all participant inputs and displayed outputs, while forwarding requests to the back-end for latency enforcement.

#### 3.2.3. Back-End Python API

The Python back-end was hosted on *Render.com* and wrapped the OpenAI API to enforce TTFT latency. When the front-end submitted a request, it passed the current chat history, user message, and assigned TTFT value to the server. The back-end then initiated a streamed GPT-4o response but buffered output in memory until the designated TTFT (2 s, 9 s, or 20 s) had elapsed. After this TTFT delay, tokens were released at a fixed rate of 25 tokens/s (40 ms inter-token interval).
GPT-4o was selected as it was the default model provided in the free tier of ChatGPT at the time of the study, making it familiar to most participants.

In addition to LLM response generation, the back-end exposed logging endpoints. All model queries and user action events (Table 1), along with timing metadata were recorded. Data were securely stored on AWS S3, retaining only a session identifier.

#### 3.2.4. Integrated Participant Interface

We presented the aforementioned LLM chat module as part of an integrated layout that combined three elements in the overall experimental interface (Figure 4):

The overall experimental interface comprised:

- (1)
Top panel: Task description outlining the scenario and instructions.

- (2)
Middle panel: LLM chat interface, which functions as the AI assistant for task support.

- (3)
Bottom panel: A submission box for participants’ final answers.


This arrangement collocated task context, LLM chat assistant interaction, and participant task authoring, minimizing context switching and ensuring that latency manipulations were experienced within a consistent task workflow.

Text selection and copying from the task description were disabled (Figure 4, top panel). However, copy–paste functionality remained enabled within the chat interface. This prevented participants from transferring the full text description directly into the AI assistant, but allowed for the reuse or adaptation of AI-generated text in the final submissions.

#### 3.2.5. Web Application Hosting & Data Privacy

We used Prolific to recruit participants and assign them to experimental conditions, with session tokens and condition data passed to Qualtrics via URL parameters. The web app (front-end + back-end) was hosted on *Render.com* and embedded in Qualtrics via an HTML iframe. Communication between Qualtrics and the app was established through cross-document messaging, allowing session tokens, task type, and latency level to be passed.

All communication occurred over secure HTTPS connections, and only anonymized session tokens linked to our survey responses were logged by our system. OpenAI does not use API data for model training33
3
https://platform.openai.com/docs/guides/your-data.

### 3.3. Procedure

Participants were recruited online via Prolific44
4
https://www.prolific.com and entered the Qualtrics survey. Participants were informed that they had to use a laptop or desktop device, and complete the study in one sitting without refreshing or closing the browser. The study then unfolded in the following stages:

- •
Consent and Instructions. After IRB-approved consent, participants were instructed that they would complete three text-based tasks using an AI assistant. They were introduced to the available chat features (e.g., regenerate, edit, start new chat, copy–paste), informed that queries had to be text-only, and told they could interact with the assistant as many times as needed.

- •
Task Block. Participants completed three tasks within their assigned task type, presented in randomized order.

- •
Post-task Survey. After completing all tasks, participants provided ratings and open-ended reflections (Section 3.5).

- •
Demographics and Debrief. Participants provided demographic information and were debriefed about the experiment’s purpose, including the option to withdraw their data.


The median completion time was 25 min 12 s.

### 3.4. Participants

On Prolific, we restricted eligibility to adults (18+) residing in the United States. Participants self-reported English proficiency, had at least 100 prior submissions with a 95% approval rate, and reported using AI assistants (e.g., ChatGPT, Google Gemini) at least once per month for knowledge tasks such as writing or decision-making.

A total of 240 participants were randomized into six experimental conditions, with group sizes as follows:

- •
Creation: 2 s (), 9 s (), 20 s ()

- •
Advice: 2 s (), 9 s (), 20 s ()


We analyzed data from 309 participants with valid interaction logs55
5
Of 343 participants who finished the survey, 34 lacked a valid log due to an intermittent session-token handoff failure during page load. This server-side failure occurred before any model calls and was not associated with Latency or Task assignment.. From these, we excluded participants who withdrew consent (n=3), failed the attention check (n=1), or exhibited speeding (n=2). We then applied a latency-fidelity rule excluding participants whose median observed latency exceeded 120% of their assigned latency (; see Section 3.5.1 on rationale and preprocessing method). The final analytic sample of 240 met the requirement from our a priori power analysis for a 23 between-subjects design (Cohen’s , , power = .80), which required a sample of (36 per condition). Participant demographics for the final analytic sample are reported in Appendix B.

Participants were compensated $4 USD for completing the study (median completion time = 25 min 12 s). The study protocol was approved by our institutional review board (IRB).

### 3.5. Measures

We collected both behavioral and subjective measures to capture how latency shaped interaction strategies (RQ1), user perceptions of output quality (RQ2), and qualitative feedback.

| Category | Event Type | Explanation | Parameters Logged |
| LLM Query Events | new-generation | Prompt submission | EventTarget, Content, Actual time-to-first-token, Timestamp |
| edit-generation | Modify previous prompt submission | ||
| re-generation | Regenerate response to prior prompt | ||
| User Action Events | copy | Copy output text (highlight or button) | EventTarget, Content, Timestamp |
| paste | Paste text into input field | ||
| new-chat | Start a new AI conversation thread |

#### 3.5.1. Interaction Log Measures

Derived from system logs generated by the experimental platform (Section 3.2), interaction measures captured session and task identifiers, event type, and event-specific metadata (e.g., text length, source of action).

Table 1 summarizes the two classes of events:
(1) *LLM query events*, which triggered model output and were subject to the latency manipulation, and
(2) *user action events*, which reflected participants’ handling of outputs (e.g., copying, pasting) but were not themselves latency-affected.

##### Data Preprocessing.

Raw logs were preprocessed before analysis:

- •
Deduplication: Events occurring within a one-second window were flagged as potential duplicates (e.g., accidental double-clicks). In such cases, the first instance was retained; subsequent near-duplicates were removed unless manual inspection indicated they reflected intentional actions.

- •
Latency fidelity: Although fixed latencies (2 s, 9 s, 20 s) were imposed, runtime fluctuations (e.g., network variability) were unavoidable. To preserve treatment fidelity, we computed each participant’s median TTFT across the three tasks and excluded cases where the median exceeded 120% of the assigned latency. Using a percentage-based cutoff, rather than an absolute time threshold, ensured that participants’ typical waiting experience reflected the intended condition, while the median provided a robust estimate less distorted by outliers. This approach aligns with Weber’s law (Haigh et al., 2021), which suggests that time perception scales proportionally rather than absolutely.


##### Aggregation.

Event counts were aggregated per participant across the three tasks they completed, then analyzed by Latency-Level Task-Type. We did not analyze tasks individually because our focus was at the Task-Type level (Creation vs. Advice) rather than on unique task variation. This choice is also consistent with our survey design, where post-task ratings were collected once after all three tasks, providing an aggregate judgment of the experience.

#### 3.5.2. Perceived Response Quality

As part of the post-experiment survey, participants rated the AI assistant’s responses on seven items (7-point Likert scale; 1 = Strongly Disagree, 7 = Strongly Agree):

- •
Clarity: “The AI assistant’s responses were clear and easy to understand.”

- •
Relevance: “The AI assistant’s responses addressed the task without including irrelevant information.”

- •
Understanding: “The AI assistant’s responses demonstrated a correct grasp of the task’s meaning and context.”

- •
Thoughtfulness: “The AI assistant’s responses were thoughtful and took the nuances of the task into account.”

- •
Usefulness: “The AI assistant’s responses were useful for completing the tasks.”

- •
Trustworthiness: “I trust the information provided by the AI assistant.”

- •
Expectation Gap: “The overall quality of the AI assistant’s responses met my expectations.”


These constructs were selected to capture multiple dimensions of perceived quality, adapted from prior frameworks for evaluating LLM outputs (Tam et al., 2024; Lee et al., 2023; Dillion et al., 2025). Participants were instructed to base their judgments on their *overall* experience across tasks.

#### 3.5.3. Cognitive Workload (NASA-TLX)

Participants also reported their subjective workload via the NASA Task Load Index (Hart and Staveland, 1988) (6 dimensions; 0–100 slider scale):

- •
Mental Demand: “How mentally demanding were the tasks?”

- •
Physical Demand: “How physically demanding were the tasks?”

- •
Temporal Demand: “How hurried or rushed was the pace of the tasks?”

- •
Performance: “How successful were you in accomplishing what you were asked to do?”

- •
Effort: “How hard did you have to work to accomplish your level of performance?”

- •
Frustration: “How insecure, discouraged, irritated, stressed, and annoyed were you?”


#### 3.5.4. Latency Perception and Qualitative Feedback

To assess participants’ awareness of delay, the post-experiment survey included the question: “Did you notice any delay in the AI assistant’s responses while completing the tasks?” (Yes/No).

Participants who responded “Yes” () were then displayed an open-ended question: “In what ways, if any, did the response delays influence how you interacted with the AI Assistant, and how you judged the quality of its responses (e.g., clarity, usefulness, thoughtfulness, trustworthiness), including whether they matched what you expected?” These reflections were analyzed thematically.

## 4. Results

We analyzed the quantitative outcome variables using aligned rank transform (ART) ANOVA (Wobbrock et al., 2011), given violations of normality confirmed by Shapiro-Wilk tests. Only Latency Perception (categorical) was analyzed using chi-squared test of independence. For significant main effects or interactions, post hoc tests with pairwise comparisons using ART contrasts and Tukey’s HSD adjustment were conducted (Lenth et al., 2025).

### 4.1. System Log

##### Model Query Events.

There was a significant main effect of Task-Type on the number of New-Prompt generation events, . Participants in the Advice condition ( CI [4.72, 5.57]) submitted fewer new prompts compared to those in the Creation condition ( CI [5.68, 6.72]). The pairwise comparison was statistically significant, , Cohen’s . Neither Latency-Level nor the interaction effect was significant, suggesting that prompting behavior was driven more by differences in Task-Type than by Latency-Level.

Editing and regenerating prompts was very rare. Only 13 out of 240 participants (5.4%) made any edits, while 16 out of 240 participants (6.7%) regenerated an LLM response. No statistically significant effect was found.

##### User Action Events.

Copy actions (via text highlight or the copy button) were frequent, with 90.1% of participants using them at least once. Paste actions were less common (45.8%), suggesting that while the majority of participants copied model outputs, fewer pasted text outputs directly into the task response box. New-chat resets were rarer, initiated by 10.8% of participants. For all event types, no significant main or interaction effects were detected ().

Overall, interaction patterns around LLM prompting were shaped more by Task-Type than by Latency-Level; Creation tasks elicited more New-Prompt submissions. While copying was the most frequent user action, the use of copy, paste, and new-chat features was not affected by condition.

### 4.2. Perceived Quality of LLM Responses

##### Clarity:

A significant main effect of Task-Type was found,

. LLM responses in the Creation condition ( CI [6.35, 6.58]) were rated clearer than those in the Advice condition ( CI [6.17, 6.43]). No significant effects of Latency-Level or interaction were observed.

##### Relevance:

There was a significant main effect of Task-Type, . Participants rated LLM responses in the Creation condition as more relevant ( CI [6.07, 6.40]) than those in the Advice condition ( CI [5.70, 6.13]). No significant effects of Latency-Level or interaction were observed.

##### Understanding:

A significant main effect of Task-Type was found, . Participants rated LLM responses in the Creation condition ( CI [6.21, 6.45]) as demonstrating stronger task understanding than that of the Advice condition ( CI [6.02, 6.29]). No significant effects of Latency-Level or interaction were observed.

##### Thoughtfulness:

A significant main effect of Latency-Level emerged, . No significant effect of Task-Type or interaction was detected.

Post-hoc comparisons indicated that LLM responses at 2 s latency ( CI [5.50, 6.02]) were rated less thoughtful than those at 9 s ( CI [5.89, 6.29]; ) and 20 s ( CI [5.93, 6.29]; ). No other pairwise differences were significant.

Overall, responses with longer latencies (9–20 s) were perceived as more thoughtful compared to very short waits (2 s).

##### Usefulness:

Significant main effects of both Task-Type and Latency-Level were observed. For Task-Type, , LLM responses for Creation condition were rated as more useful ( CI [6.39, 6.64]) than those in the Advice condition ( CI [6.02, 6.34]; ). For Latency-Level, , post hoc comparisons showed that responses at a 9 s latency ( CI [6.29, 6.59]) were rated more useful than those at a 2 s latency ( CI [5.96, 6.42]; ). No other pairwise differences were significant.

Overall, responses were perceived as more useful in Creation tasks, with usefulness peaking at moderate (9 s) latency.

##### Trustworthiness:

No significant main or interaction effects were observed (). Mean ratings across all conditions were moderately high (– on a 7-point scale). This suggests participants expressed moderate trust in the LLM’s responses, with little variation conditions.

##### Expectation Gap:

There were no significant main or interaction effects (). Mean ratings across all conditions were high (6.05–6.42 on a 7-point scale), corresponding to “agree” to “strongly agree.” This indicates that participants consistently felt the AI Assistant’s responses met their expectations, with little variation across conditions.

Across measures, participants assigned to Creation tasks perceived the LLM’s responses more favorably than those in Advice tasks, rating them significantly higher in clarity, relevance, understanding, and usefulness. In terms of Latency effects, responses were perceived as more thoughtful and useful at moderate or longer latencies (9–20 s) compared to very short waits (2 s).

### 4.3. NASA-TLX (Workload)

ANOVAs revealed no significant main or interaction effects of Task-Type or Latency-Level on any NASA-TLX dimension (all ). Descriptively, participants reported:

Mental Demand: Moderate levels (-), indicating the tasks required a fair amount of concentration.

Physical Demand: Low levels (-), consistent with the nature of the task.

Temporal Demand: Moderate levels (-), suggesting participants did not feel too much time pressure.

Performance: High ratings of success (-), indicating participants generally felt they performed well.

Effort: Moderate effort (-), suggesting participants had to work somewhat hard but not excessively so.

Frustration: Low frustration (-), suggesting participants rarely felt so.

### 4.4. LLM Latency Perception

A chi-square test of independence revealed a strong association between condition and latency perception, , Cramer’s , indicating a large effect. In the Creation task, 29.3% noticed latency at 2 s, rising to 60.5% at 9 s, and 80.0% at 20 s. A similar trend was observed in the Advice task, with 23.7% noticing latency at 2 s, 73.0% at 9 s, and 82.9% at 20 s. This pattern suggests that participants were more likely to perceive latency at longer wait times, regardless of task type.

### 4.5. Qualitative Response

Only participants who reported noticing a delay (in the Latency Perception question) provided open-ended reflections (). We thematically analyzed open-ended responses to characterize how participants interpreted the delay. The first author created an initial codebook based on a pilot set. Two non-author coders independently coded the full dataset; any discrepancies were resolved by discussion. The inter-rater reliability was –, all .

Definitions and illustrative quotes are provided in Appendix C to clarify and ground each theme. Below, we report theme counts to convey relative salience rather than to test between-group differences.

##### Theme 1: No/Minimal Impact.

This was the most frequent theme overall, coded for 63 participants (45%). Responses indicated that while delays were noticed, they were often regarded as inconsequential to how participants interacted with or evaluated the AI. Within-condition proportions suggest this framing was especially common in the shortest waits (44-58% across 2 s conditions, compared to 37–47% across the 9 s and 20 s conditions). The pattern was similar across task types.

##### Theme 2: Inferred AI Deliberation.

43 participants (31%) interpreted the latency as evidence of the AI “thinking” or “processing,” sometimes raising expectations for more thoughtful or higher-quality outputs. This interpretation was more typical of longer pauses, suggesting they were more readily framed as constructive deliberation. Prevalence was similar across task types.

##### Theme 3: Quality-Contingent Value.

14% of the participants emphasized that waiting was acceptable if the LLM ultimately produced clear, detailed, or accurate responses. The perceived worth of waiting was thus conditional on output quality. A notable dip occurred in the 20 s Advice condition (6%), suggesting that very long waits during Advice tasks were less perceived as worthwhile.

##### Theme 4: Self-Regulatory Use of Wait Time.

Only 5 participants (4%), all in the 9 s latency conditions, described using delays productively (e.g., planning the next query or re-reading instructions).

##### Theme 5: Negative Affective Cost.

Only 7% of the participants described delays as frustrating, anxiety-inducing, or disruptive. Mentions of this theme rose as latencies extended.

##### Theme 6: System Reliability Concern.

14% of all participants attributed delays to potential technical or system issues (e.g., poor connectivity or model inefficiency). It was most prevalent in the longest waits and Advice tasks.

##### Theme 7: Interaction Strategy Adaptation.

9% of all participants reported adapting their prompting strategies in response to delays; for example, consolidating more information into single prompts, reducing the number of queries, or double-checking outputs. Such adaptations emerged primarily at the higher latencies, indicating that longer delays encouraged more strategic adjustments to interaction style.

Taken together, these themes reveal a spectrum of ways participants made sense of latency, from dismissing it as inconsequential to their task workflow, to reframing it as evidence of deliberation or a chance for productive use. We use these mechanisms to ground the design discussion and implications that follow.

## 5. Discussion

This study investigated how response latency and task type shape users’ interaction with LLMs. The following sections interpret the findings, connecting them to the broader HCI literature and extracting implications for design, ethics, and future research.

### 5.1. Interaction Behavior: Robustness to Latency (RQ1)

##### Consistent Behaviors Across Latency Durations.

Regardless of whether onset delays were 2 s, 9 s, or 20 s, participants submitted new prompts, copied outputs, and pasted or refreshed the chat at similar rates. Editing and regenerating were rare overall (5–7% of participants engaged in such actions), suggesting a strong preference for issuing new prompts over modifying or re-running prior ones. The minimal revisiting of previous responses aligns with evidence that modifying earlier AI outputs within chat-based interfaces imposes substantial interaction costs: users must scroll through transcripts, locate specific elements in prior responses, and manually reference them, making such revision comparatively effortful (Gibbons et al., 2023). Beyond interactional frictions, motivational factors may also contribute. XAI research shows that users choose to invest effort in additional interaction only when they expect it to advance their goals (Liao et al., 2020). Notably, this pattern held even at the longest delays (20 s). Participants did not prefer more conservative strategies to avoid the “cost” of waiting. Instead, they consistently favored new prompts.

In response to the question, “Did you notice any delay in the AI assistant’s response while completing the tasks?”, recognition rose significantly with latency level, from 26.6% at 2 s to 66.3% at 9 s and 81.5% at 20 s (averaged across task types), confirming the effectiveness of the experimental manipulation. Several interpretations may account for why some participants, particularly in longer latency conditions, did not report noticing the wait. Users may normalize pauses as conversational turn-taking (Sacks et al., 1974; Hwang et al., 2019), interpret the pause as the AI “thinking” (Kuang et al., 2024) rather than as a delay, pay more conscious attention to the content of the output than to its timing, or inaccurately recall the delay (Ghafurian et al., 2020). These tendencies align with broader patterns in how users make sense of waiting, which we elaborate in the next section.

##### Latency as Normalized Waiting.

One explanatory lens for this robustness in interaction behavior is the conversational structure of LLM interaction. Conversation analyses show that pauses are a routine and interpretable feature of turn-taking (Sacks et al., 1974). In LLM-based knowledge work, pauses are normalized as part of a turn-based exchange with a “black box” partner, and Kuang et al. (Kuang et al., 2024) highlight how timing in conversational AI shapes user trust and engagement.

Furthermore, qualitative feedback in our study indicates that the majority of participants either downplayed delays as having *No or Minimal Impact* (45%) or reinterpreted them as signs of *AI Deliberation* (31%). As P23 explained, *“I just assumed since the AI was providing quite a bit of information, that it was taking a little time to generate”* (20 s, Advice). This pattern suggests that participants not only normalized waiting but in some cases anthropomorphized the system, attributing delays to the AI “thinking” and even showing a degree of empathy toward its effort (Araujo, 2018).

At the same time, a smaller subset of participants reported adapting their interaction strategies to avoid repeated exchanges. P1 shared: “I included as much information I could with the prompt, knowing that if I did not I would have to follow up with another prompt, which would make the task even longer” (20 s, Creation), and P20 stated, “I tried to minimize the number of prompts per task because I got annoyed at the response delay” (20 s, Advice). Of the 12 participants who described changing their behavior in this way, 7 were in the 20 s condition. While not conclusive, this pattern may reflect a satisficing tendency (Dang et al., 2023) at higher latencies, i.e. when an answer was usable, participants often reduced further prompting rather than continuing to iterate. Evidence of other costs, such as frustration or concerns about reliability, also became more common at the longest 20 s delays. While these experiences were not widespread enough to alter overall interaction patterns, they highlight boundary conditions under which latency may begin to undermine engagement.

### 5.2. Prompting Frequency: Shaped by Task Type (RQ1)

##### Cognitive Demands of Creation vs. Advice Tasks.

A clear effect of *task type* emerged in prompting behavior. Participants attempting Creation tasks submitted significantly more new prompts (, ) than those in Advice tasks (, ). Other logged user actions (e.g., copy–paste) showed no systematic differences (Section 4.1), underscoring that the main behavioral divergence lay in prompt submissions.

This pattern aligns with the divergent–convergent split in knowledge work. *Divergent* tasks, i.e., open-ended exploration, often encourage repeated prompting, as users probe the model to expand or refine ideas. For example, a task like slogan generation (in the Creation condition) could plausibly invite participants to request multiple variations until one “felt right.” By contrast, evaluative Advice tasks may conclude once a satisfactory answer is obtained. Put differently, Creation tasks encourage prompting because each turn can produce new ideas, whereas in Advice tasks the marginal value of further queries diminishes after sufficiency is reached. Prior work similarly shows that generative AI sustains divergent cycles of idea generation (Brynjolfsson et al., 2025; Lee et al., 2025a), whereas convergent use curtails further interaction once sufficiency is reached (Liu et al., 2024; Brachman et al., 2025; Liao et al., 2020).

##### Design and engineering implications.

The significant influence of task-type on prompting frequency may carry practical consequences. For developers of LLM-based applications, Creation tasks (which elicited more prompts) are likely to entail greater token consumption, longer interaction chains, and increased context-retention overhead, thereby increasing computational costs and infrastructure demands. By contrast, Advice tasks may generate shorter sessions with fewer turns, but appear more sensitive to the impact of individual delays. These distinctions offer a starting point for reasoning about how task orientation structures interaction patterns and how such differences may be accounted for in system design, optimization, and resource planning.

### 5.3. User Perceptions: Latency’s Influence on Quality and Experience (RQ2)

Perceptions of AI output quality are critical because they shape trust, reliance, and willingness to integrate results into knowledge work (Lee et al., 2025b; Liao et al., 2020). Prior research shows that subjective impressions are as crucial as objective accuracy in determining adoption and use (Davenport, 2005; Brynjolfsson et al., 2025). In our study, all LLM responses were generated by the same underlying model, yet variations in latency and task type significantly shaped how users judged their quality.

##### Perceived Thoughtfulness.

Responses delivered after very short delays (2 s) were judged as less thoughtful than those following moderate or longer waits (9–20 s). This pattern aligns with the *AI Deliberation* theme, in which slower responses were interpreted as evidence of system deliberation. Such interpretations are consistent with the effort heuristic, whereby people infer quality from perceived effort (Kruger et al., 2004), and, in this context, are accompanied by anthropomorphic attributions of deliberation to the system. Prior work similarly shows that slower algorithmic advice can be judged as more accurate or trustworthy because delays are read as signs of deliberation (Park et al., 2019). Overall, this suggests that latency can bias evaluations of depth independently of content.

##### Perceived Usefulness.

Ratings were highest at moderate latencies (9 s) and lower at both shorter (2 s) and longer (20 s) waits, and were significantly higher for Creation tasks than for Advice tasks. Unlike thoughtfulness, which is closely associated with users’ attributions of cognitive effort, usefulness reflects the pragmatic value of the output for accomplishing the task, grounding evaluation in instrumental utility rather than process attributions (Tam et al., 2024). Consistent with this view, prior work on chatbot guidance shows that the same content can be judged as useful or disruptive depending on when it is delivered (Yeh et al., 2022), underscoring the temporal contingency of perceived utility. For design, this suggests a trade-off: moderate pauses may enhance perceived usefulness, whereas longer delays risk inflating expectations, particularly in Advice contexts where additional “thinking time” does not necessarily yield better outputs (Sui et al., 2025). Designers must therefore weigh the potential benefits of calibrated pauses against the risk of overstating the practical value of the system’s outputs.

##### Trust and Acceptance vs. “Too Slow”.

Trust ratings remained high across all latency conditions, even at 20 s delays. Expectation-gap scores similarly indicated that participants, regardless of task type and latency level, felt the AI assistant’s responses met their expectations. Qualitative accounts reinforce this pattern: many participants expressed a *quality-contingent value* perspective, treating delays as acceptable, or even “worth it” (P129, P135), when the output was clear, detailed, or accurate. For instance, P104 remarked *“I did not mind the response delays due to the quality of the responses”* (9 s, Creation). In these cases, participants granted the slower AI the benefit of the doubt so long as the response itself was satisfactory.

However, qualitative feedback also revealed limits to this tolerance. In the longest-delay condition (20 s), especially for Advice tasks, some participants began to lose patience or question the system’s reliability: “The responses were fine but the response time made me question if my internet cut off” (P100, 20 s, Advice). Perceived usefulness dipped slightly in these cases, and explicit mentions of waiting being “worth it” declined. This suggests a threshold effect: modest delays can enhance perceived value, but very long waits risk backfiring, reframing latency as inefficiency rather than deliberation.

##### Calibrating the “Sweet Spot” of Latency.

Across measures, the findings suggest a temporal zone of benefit. Very fast responses (2 s) were often discounted as superficial, while moderate latencies (9 s) produced the most favorable evaluations, particularly for usefulness. Longer waits (20 s) did not enhance thoughtfulness and, for some participants, tipped into frustration or reliability concerns. In other words, modest pauses could enhance perceptions of quality, but excessive waiting risked backfiring, reframing latency as inefficiency rather than deliberation. This aligns with the principle of *positive friction* (Chen and Schmidt, 2024; İnan et al., 2025), which holds that small, well-calibrated slowdowns can foster reflection, whereas excessive friction undermines engagement.

Crucially, these perceptual shifts were not mirrored in workload outcomes. No NASA-TLX dimension (e.g., frustration, effort, performance) showed significant differences across latency levels or task type. This dissociation suggests that latency shaped how users *interpreted* the LLM responses, not how much cognitive burden they experienced. Some participants even qualitatively described using pauses productively (e.g., reviewing instructions, planning the next query, or briefly multitasking), folding latency into the rhythm of their workflow. From a distributed cognition perspective (Hollan et al., 2000), such appropriation illustrates how temporality is not just a single system’s parameter but a cognitive resource that users coordinate across tasks, artifacts, and activities.

As LLMs deliver increasingly fast responses, users’ interpretations of latency may recalibrate with repeated exposure and more accurate mental models of system capability. Such recalibration may weaken attributions of AI “deliberation,” reducing the tendency to view fast responses as shallow or mismatched to task demands. At the same time, users may remain sensitive to delays that violate learned expectations. Understanding how temporal expectations evolve under sustained use is therefore an important direction for longitudinal research.

### 5.4. Design Implications

While prior HCI research has treated latency largely as a model performance constraint, our results show that it also shapes meaning-making in interaction. This reframing expands the design space: rather than optimizing solely for speed, designers can intentionally use response timing to influence perceived quality, trust, and engagement. Below, we outline four design implications.

- •
Instantaneous output need not be the priority. In our study, the shortest onset delay (2 s) was consistently rated less thoughtful and less useful than slower responses. This suggests that faster replies can undercut perceptions of depth. Developers of productivity tools (e.g., writing assistants or research copilots) might deliberately pace responses, even if the model could respond faster.

- •
Mid-length pauses can be leveraged strategically. Moderate waits (9 s) were occasionally reframed by participants as useful, with some reporting they used the time to re-read instructions or plan next steps. This suggests that latency can be repurposed as a resource. In learning technologies, such pauses might be paired with micro-prompts (e.g., “What would you expect the answer to include?”) to engage users in anticipatory thinking. Lightweight system cues (“analyzing your request…”) can also normalize waiting and preserve trust. Section 6 suggests testing whether scaffolds during waits amplify their reflective value.

- •
Mitigate the costs of long delays. Even at 20 s, latency did not substantially alter prompting behavior, though a subset of participants reported concerns about system reliability. These reactions suggest a potential boundary condition: very long delays risk being interpreted as inefficiency rather than deliberation. These risks may be especially salient in contexts where timely feedback matters.

- •
Calibrate latency to task orientation. Creation tasks elicited more prompting than Advice tasks, and their outputs were rated more favorably across several quality dimensions. This suggests that latency design should be task-aware rather than uniform. A practical implication is that systems could adapt response pacing based on inferred task intent, treating latency as a tunable interaction parameter rather than a fixed system property.


### 5.5. Ethical Considerations

Our findings highlight that latency is not only a technical parameter but also an interpretive cue with ethical implications. Users in our study often read longer delays as signs of deliberation, even though the underlying content was generated by the same AI model. Such interpretations risk uneven effects across user groups - novices or those with less domain knowledge may be more likely to over-trust “slow” outputs, while experts remain more skeptical (Gnewuch et al., 2018; Liao and Sundar, 2022). This raises concerns about fairness and equity, as latency could inadvertently reinforce disparities in how different populations calibrate trust in AI systems.

The ethics of latency are also highly contextual. In reflective or creative work, modest delays may provide valuable pauses for sensemaking, while in time-critical settings such as healthcare, finance, or safety, even small artificial waits could introduce risk or erode trust. Designers should therefore avoid one-size-fits-all approaches and consider whether adaptive or user-controlled pacing better supports diverse situational needs.

At the same time, deliberately manipulating response speed sits uneasily between positive friction and potential deception. While prior work shows that modest delays can reduce automation bias and promote reflection (Buçinca et al., 2021; Park et al., 2019), the absence of clear explanations for timing can lower perceived transparency and trust (Zhang et al., 2024). Recent work on deceptive design patterns in LLM-based interfaces sharpens this concern. Shi’s taxonomy (Shi et al., 2025) identifies how temporal cues (such as hesitation, slowed pacing, or staged disclosure of output) can function as *performative deliberation*. This deceptive interaction pattern simulates cognitive effort and leads users to overattribute reasoning or competence to the system.

This tension is well-captured by discussions of *benevolent deception* (Adar et al., 2013), which note that designers sometimes introduce deceptive cues to bridge gaps between system behavior and user expectations. The Motive–Means–Opportunity model provides an analytic vocabulary for examining when such practices arise. In the case of latency manipulation, the motive may be to support reflection or reduce human error, the means involve shaping observable system behavior, and the opportunity arises because users cannot readily verify true processing time. Crucially, the ethical status of such interventions is context-dependent, shaped by the availability of truthful alternatives and long-term implications for user trust (Adar et al., 2013).

These considerations underscore the importance of transparency when timing is intentionally shaped. Delays arising from genuine computation may require little justification, but when pacing is designed to influence user interpretation, offering users insight into this behavior, or control over it, helps preserve agency. Without such transparency, users may conflate interactional pacing with signals of epistemic depth, leading to distorted trust calibration.

## 6. Limitations and Future Work

##### Latency Manipulation.

Our study manipulated only time-to-first-token (TTFT), the onset of latency, while holding streaming throughput constant and testing three discrete latency levels (2, 9, and 20 s). TTFT captures an important component of perceived responsiveness, but it represents only one part of the temporal experience. Other factors (such as streaming pace, total response duration, variability across turns, and the relation between latency and output length) likely also shape how latency is perceived. Accordingly, our findings can only support comparative claims across coarse latency levels, but do not establish whether user perceptions follow a continuous curve or hinge on discrete temporal thresholds. Future work should therefore report full timing schematics (assigned and observed TTFT, token counts, total generation time) and test finer-grained manipulations, including relative changes in TTFT (Weber-like proportionality), throughput, and cue-based transparency.

##### Task Context and Generalizability.

Our study was conducted in a controlled experimental environment, where participants faced no real consequences for latency and may therefore have been more tolerant of waiting than in professional or time-critical contexts. This tolerance likely reflects the absence of external pressures such as deadlines, accountability to colleagues, or financial stakes. Moreover, the tasks were designed so that all required information was presented within a single interface panel (Figure 4), minimizing the need to retrieve, coordinate, or synthesize information across digital, physical, interpersonal, or cognitive sources. By contrast, real-world knowledge work is typically distributed and interleaved: workers move between files, applications, ideas, and conversations under competing demands. In such settings, latency may be absorbed into opportunities for multitasking or, alternatively, disrupt the coordination required across people, artifacts, and contexts. Future work should investigate latency in ecologically richer settings (e.g., multi-document tasks, collaborative workflows, time-sensitive decisions) to understand how delays shape broader work rhythms.

##### Sociocultural Context.

Participants were recruited from Prolific and limited to U.S.-based adults who reported regular use of AI assistants, implying relatively high digital familiarity and exposure to LLM systems. However, prior work suggests that cultural norms and digital literacy shape how waiting is experienced, influencing patience thresholds, tolerance for uncertainty, and trust in system feedback (Maister, 1985). Expectations of immediacy versus deliberation may therefore differ across cultures and between novice and expert users. Future work should examine response latency in more diverse cultural and demographic contexts, to understand how perceptions of latency, quality, and trust in LLMs vary across groups.

##### Generation Cues and Transparency Interventions.

We deliberately adopted a cue-free interface, omitting progress indicators such as “thinking” labels during the study’s wait period. This design choice allowed us to isolate whether time itself could act as a signal to users, independent of any UI messaging. In practice, however, some commercial LLM platforms surface feedback during waiting, ranging from simple progress indicators to emerging “reasoning-mode” displays that reveal intermediate steps of model processing. Such cues may influence not only perceived thoughtfulness and trust but also how users structure their prompting strategies and workflow transitions. Future work can systematically vary cue presence, type, and granularity alongside latency to better understand how temporal signals and transparency jointly shape perceptions of effort and trust.

##### Latency and the Future of Work.

Future work should extend these insights beyond isolated prompt–response exchanges to more complex, agentic scenarios. In emerging forms of delegated or autonomous AI, response times may scale dramatically or take new forms (e.g., background tasks that return results minutes or hours later). In such contexts, the significance of latency may depend less on its duration than on how delays are surfaced, scheduled, or integrated into broader workflows.

*Productive use of pauses.*
Some participants reported using pauses to review instructions, plan the next query, or briefly multitask. This suggests that waiting may function as a resource for coordination, not merely an interruption. Future work should examine when and how users appropriate pauses across different types of work, and under what conditions delays support reflection versus distraction.

*Synchronous vs. asynchronous collaboration.*
As AI systems evolve from reactive chat tools to semi-autonomous collaborators, the experience of waiting may be reconfigured. In asynchronous scenarios (such as concurrent human work and background AI processing), latency may be absorbed as users shift attention elsewhere and receive results just in time. By contrast, in synchronous collaboration (e.g., real-time decision support), even small delays may remain disruptive if they slow turn-taking or coordination. Exploring how latency design should differ across synchronous and asynchronous settings is an important direction for future research.

## 7. Conclusion

This study examined how LLM response latency and task type shape user interaction. We found that user interaction behaviors remained consistent across latency conditions, but perceptions of output quality varied. Short delays reduced perceived thoughtfulness and usefulness, moderate delays improved evaluations, and long delays sometimes undermined perceptions of system reliability.

From a design perspective, our findings suggest that response speed should be *calibrated* rather than minimized, since different task contexts demand different balances between immediacy, perceived effort, and reliability. Building on this, a social perspective highlights how users sometimes humanize the AI system itself, interpreting delays as signs of deliberation and even responding with patience or empathy. These social dynamics, in turn, surface ethical concerns: interpretations of delay may calibrate trust in unequal ways across user groups, raising questions about fairness and transparency. Finally, from a future research perspective, these insights point toward the need to examine latency in more complex and distributed work settings, where the rhythms of waiting may align with or disrupt AI-supported knowledge work.

Taken together, this work positions latency as a central dimension of interaction design for AI systems: not simply a barrier to be removed, but a design factor that shapes perceptions, trust, and collaboration.

###### Acknowledgements.

This work was supported by the National Science Foundation (NSF) under grants 1928614 and 2129076. We are also grateful to our colleagues for their constructive feedback.## References

- Benevolent deception in human computer interaction. In Proceedings of the SIGCHI Conference on Human Factors in Computing Systems, CHI ’13, New York, NY, USA, pp. 1863–1872. External Links: ISBN 978-1-4503-1899-0, Link, Document Cited by: §5.5.
- Impact of response latency on user behavior in web search. In Proceedings of the 37th international ACM SIGIR conference on Research & development in information retrieval, SIGIR ’14, New York, NY, USA, pp. 103–112. External Links: ISBN 978-1-4503-2257-7, Link, Document Cited by: §2.1.
- Living up to the chatbot hype: The influence of anthropomorphic design cues and communicative agency framing on conversational agent and company perceptions. Computers in Human Behavior 85, pp. 183–189. External Links: ISSN 0747-5632, Link, Document Cited by: §5.1.
- How Knowledge Workers Use and Want to Use LLMs in an Enterprise Context. In Extended Abstracts of the CHI Conference on Human Factors in Computing Systems, CHI EA ’24, New York, NY, USA, pp. 1–8. External Links: ISBN 979-8-4007-0331-7, Link, Document Cited by: §1.
- Current and Future Use of Large Language Models for Knowledge Work. arXiv. External Links: Link, Document Cited by: §2.3, §2.3, §3.1.1, §5.2.
- Generative AI at Work. The Quarterly Journal of Economics 140 (2), pp. 889–942. External Links: ISSN 0033-5533, Link, Document Cited by: §2.3, §5.2, §5.3.
- To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted Decision-making. Proc. ACM Hum.-Comput. Interact. 5 (CSCW1), pp. 188:1–188:21. External Links: Link, Document Cited by: §2.4, §5.5.
- The Psychology of Human-Computer Interaction. L. Erlbaum Associates Inc., USA. External Links: ISBN 0-89859-243-7 Cited by: §1, §2.1, §3.1.2.
- Exploring a Behavioral Model of “Positive Friction” in Human-AI Interaction. In Design, User Experience, and Usability: 13th International Conference, DUXU 2024, Washington, DC, USA, June 29–July 4, 2024, Proceedings, Part II, Berlin, Heidelberg, pp. 3–22. External Links: ISBN 978-3-031-61352-4, Link, Document Cited by: §1, §2.4, §5.3.
- 40 years of searching for the best computer system response time. Interacting with Computers 23 (5), pp. 555–564. External Links: Document, ISSN 1873-7951 Cited by: §2.1, §2.2.
- Choice Over Control: How Users Write with Large Language Models using Diegetic and Non-Diegetic Prompting. In Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems, CHI ’23, New York, NY, USA, pp. 1–17. External Links: ISBN 978-1-4503-9421-5, Link, Document Cited by: §5.1.
- Thinking for a living : how to get better performance and results from knowledge workers. Harvard Business School Press (eng). External Links: ISBN 978-1-59139-423-5 Cited by: §5.3.
- AI language model rivals expert ethicist in perceived moral expertise. Scientific Reports 15 (1), pp. 4084 (en). External Links: ISSN 2045-2322, Link, Document Cited by: §3.5.2.
- A Taxonomy for Human-LLM Interaction Modes: An Initial Exploration. In Extended Abstracts of the CHI Conference on Human Factors in Computing Systems, CHI EA ’24, New York, NY, USA, pp. 1–11. External Links: ISBN 979-8-4007-0331-7, Link, Document Cited by: §2.3.
- Countdown timer speed: A trade-off between delay duration perception and recall. ACM Transactions on Computer-Human Interaction 27 (2), pp. 1–25. External Links: ISSN 1557-7325, Document Cited by: §5.1.
- Accordion Editing and Apple Picking: Early Generative-AI User Behaviors. (en). External Links: Link Cited by: §5.1.
- “The Chatbot is typing …” – The Role of Typing Indicators in Human-Chatbot Interaction. SIGHCI 2018 Proceedings. External Links: Link Cited by: §5.5.
- The role of Weber’s law in human time perception. Attention, Perception, & Psychophysics 83 (1), pp. 435–447 (en). External Links: ISSN 1943-393X, Link, Document Cited by: 2nd item.
- Development of NASA-TLX (Task Load Index): Results of Empirical and Theoretical Research. In Advances in Psychology, P. A. Hancock and N. Meshkati (Eds.), Human Mental Workload, Vol. 52, pp. 139–183. External Links: Link, Document Cited by: §3.5.3.
- Distributed cognition. ACM Transactions on Computer-Human Interaction (TOCHI) 7, pp. 174–196. External Links: Document Cited by: §5.3.
- When Delayed in a Hurry: Interpretations of Response Delays in Time-Sensitive Instant Messaging. Proc. ACM Hum.-Comput. Interact. 3 (GROUP), pp. 234:1–234:20. External Links: Link, Document Cited by: §1, §2.2, §5.1.
- Better Slow than Sorry: Introducing Positive Friction for Reliable Dialogue Systems. arXiv. External Links: Link, Document Cited by: §1, §2.4, §5.3.
- Thinking, Fast and Slow. Farrar, Straus and Giroux. External Links: ISBN 978-1-4299-6935-2, LCCN 2011027143 Cited by: §2.4.
- System response time and readiness for task execution the optimum duration of inter-task delays. Ergonomics 40 (3), pp. 265–280. External Links: ISSN 0014-0139, Link, Document Cited by: §2.1, 2nd item.
- The effort heuristic. Journal of Experimental Social Psychology 40 (1), pp. 91–98. External Links: ISSN 0022-1031, Link, Document Cited by: §2.2, §5.3.
- Enhancing UX Evaluation Through Collaboration with Conversational AI Assistants: Effects of Proactive Dialogue and Timing. In Proceedings of the 2024 CHI Conference on Human Factors in Computing Systems, CHI ’24, New York, NY, USA, pp. 1–16. External Links: ISBN 979-8-4007-0330-0, Link, Document Cited by: §5.1, §5.1.
- The impact of generative ai on critical thinking: self-reported reductions in cognitive effort and confidence effects from a survey of knowledge workers. In Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems, CHI ’25, New York, NY, USA. External Links: ISBN 9798400713941, Link, Document Cited by: §5.2.
- While We Wait… How Users Perceive Waiting Times and Generation Cues during AI Image Generation. In Proceedings of the Extended Abstracts of the CHI Conference on Human Factors in Computing Systems, CHI EA ’25, New York, NY, USA, pp. 1–8. External Links: ISBN 979-8-4007-1395-8, Link, Document Cited by: §1, §2.2, §5.3.
- Evaluating human-language model interaction. Transactions on Machine Learning Research. External Links: ISSN 2835-8856, Link Cited by: §3.5.2.
- Emmeans: Estimated Marginal Means, aka Least-Squares Means. External Links: Link Cited by: §4.
- Questioning the AI: Informing Design Practices for Explainable AI User Experiences. In Proceedings of the 2020 CHI Conference on Human Factors in Computing Systems, pp. 1–15. External Links: Link, Document Cited by: §5.1, §5.2, §5.3.
- Designing for Responsible Trust in AI Systems: A Communication Perspective. In Proceedings of the 2022 ACM Conference on Fairness, Accountability, and Transparency, FAccT ’22, New York, NY, USA, pp. 1257–1268. External Links: ISBN 978-1-4503-9352-2, Link, Document Cited by: §5.5.
- Sleep-time Compute: Beyond Inference Scaling at Test-time. arXiv. External Links: Link, Document Cited by: 3rd item.
- How AI Processing Delays Foster Creativity: Exploring Research Question Co-Creation with an LLM-based Agent. In Proceedings of the 2024 CHI Conference on Human Factors in Computing Systems, CHI ’24, New York, NY, USA, pp. 1–25. External Links: ISBN 979-8-4007-0330-0, Link, Document Cited by: §5.2.
- The Effects of Interactive Latency on Exploratory Visual Analysis. IEEE Transactions on Visualization and Computer Graphics 20 (12), pp. 2122–2131. External Links: ISSN 1941-0506, Link, Document Cited by: §2.1.
- Algorithm appreciation: People prefer algorithmic to human judgment. Organizational Behavior and Human Decision Processes 151, pp. 90–103. External Links: ISSN 0749-5978, Link, Document Cited by: §2.2.
- The Psychology of Waiting Lines. In The Service Encounter, J. A. Czepiel, M. R. Solomon, and C. Surprenant (Eds.), pp. 113–123. Cited by: §6.
- Utilization of generative ai-drafted responses for managing patient-provider communication. npj Digital Medicine 8 (1), pp. 591. External Links: Document, Link Cited by: §1.
- Laypeople’s use of and attitudes toward large language models and search engines for health queries: survey study. Journal of medical Internet research 27, pp. e64290. External Links: Document Cited by: §2.3.
- Response time in man-computer conversational transactions. In Proceedings of the December 9-11, 1968, AFIPS ’68 (Fall, part I), San Francisco, California, pp. 267 (en). External Links: Link, Document Cited by: §1, §2.1, 1st item, §3.1.2.
- Towards time design: pacing of hypertext navigation by system response times. In CHI ’02 Extended Abstracts on Human Factors in Computing Systems, CHI EA ’02, New York, NY, USA, pp. 824–825. External Links: ISBN 978-1-58113-454-4, Link, Document Cited by: §2.4.
- Machines and Mindlessness: Social Responses to Computers. Journal of Social Issues 56 (1), pp. 81–103 (en). External Links: ISSN 0022-4537, 1540-4560, Link, Document Cited by: §2.2.
- Usability Engineering. Morgan Kaufmann Publishers Inc., San Francisco, CA, USA. External Links: ISBN 978-0-08-052029-2 Cited by: §2.1, §2.2, 2nd item, 3rd item, §3.1.2.
- Some observations on mental models. In Mental Models, D. Gentner and A. L. Stevens (Eds.), pp. 7–14. Cited by: §2.2.
- A Slow Algorithm Improves Users’ Assessments of the Algorithm’s Accuracy. Proc. ACM Hum.-Comput. Interact. 3 (CSCW), pp. 102:1–102:15. External Links: Link, Document Cited by: §2.4, §5.3, §5.5.
- Ideasynth: iterative research idea development through evolving and composing idea facets with literature-grounded feedback. CHI ’25, New York, NY, USA, pp. 1–31. External Links: Link Cited by: §1.
- System Response Time as a Stressor in a Digital World: Literature Review and Theoretical Model. In HCI in Business, Government, and Organizations: 5th International Conference, HCIBGO 2018, Las Vegas, NV, USA, July 15-20, 2018, Proceedings, Berlin, Heidelberg, pp. 175–186. External Links: ISBN 978-3-319-91715-3, Link, Document Cited by: §2.2.
- Time and Timing in Human-Computer Interaction. GI. External Links: Document Cited by: §2.2.
- A Simplest Systematics for the Organization of Turn-Taking for Conversation. Language 50 (4), pp. 696–735. External Links: ISSN 0097-8507, Link, Document Cited by: §5.1, §5.1.
- Using Large Language Models to Generate, Validate, and Apply User Intent Taxonomies. ACM Trans. Web. External Links: ISSN 1559-1131, Link, Document Cited by: §2.3, §2.3, §3.1.1.
- The Siren Song of LLMs: How Users Perceive and Respond to Dark Patterns in Large Language Models. arXiv. External Links: Link, Document Cited by: §5.5.
- To help improve the accuracy of generative AI, add speed bumps(Website) MIT Sloan. External Links: Link Cited by: §1, §2.4.
- Individual differences in reasoning: implications for the rationality debate?. The Behavioral and Brain Sciences 23 (5), pp. 645–665; discussion 665–726 (eng). External Links: ISSN 0140-525X, Document Cited by: §2.4.
- Bridging the Gulf of Envisioning: Cognitive Challenges in Prompt Based Interactions with LLMs. In Proceedings of the 2024 CHI Conference on Human Factors in Computing Systems, CHI ’24, New York, NY, USA, pp. 1–19. External Links: ISBN 979-8-4007-0330-0, Link, Document Cited by: §1, §2.2.
- Stop Overthinking: A Survey on Efficient Reasoning for Large Language Models. arXiv. External Links: Link, Document Cited by: §1, §5.3.
- A framework for human evaluation of large language models in healthcare derived from literature review. NPJ Digital Medicine 7, pp. 258. External Links: ISSN 2398-6352, Link, Document Cited by: §3.5.2, §5.3.
- Predictivity of system delays shortens human response time. International Journal of Human-Computer Studies 72 (3), pp. 358–365. External Links: ISSN 1071-5819, Link, Document Cited by: §2.4.
- Standardized task strain and system response times in human-computer interaction. Ergonomics 38 (7), pp. 1342–1351 (eng). External Links: ISSN 0014-0139, Document Cited by: §2.1, 2nd item.
- Task Supportive and Personalized Human-Large Language Model Interaction: A User Study. In Proceedings of the 2024 Conference on Human Information Interaction and Retrieval, CHIIR ’24, New York, NY, USA, pp. 370–375. External Links: ISBN 979-8-4007-0434-5, Link, Document Cited by: §2.3, §2.3, §3.1.1.
- The aligned rank transform for nonparametric factorial analyses using only anova procedures. In Proceedings of the SIGCHI Conference on Human Factors in Computing Systems, CHI ’11, New York, NY, USA, pp. 143–146. External Links: ISBN 978-1-4503-0228-9, Link, Document Cited by: §4.
- How to Guide Task-oriented Chatbot Users, and When: A Mixed-methods Study of Combinations of Chatbot Guidance Types and Timings. In Proceedings of the 2022 CHI Conference on Human Factors in Computing Systems, CHI ’22, New York, NY, USA, pp. 1–16. External Links: ISBN 978-1-4503-9157-3, Link, Document Cited by: §5.3.
- Friction: deciphering writing feedback into writing revisions through llm-assisted reflection. In Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems, CHI ’25, New York, NY, USA, pp. 1–27. External Links: ISBN 9798400713941, Link, Document Cited by: §1.
- Explaining the Wait: How Justifying Chatbot Response Delays Impact User Trust. In ACM Conversational User Interfaces 2024, pp. 1–16 (en). External Links: ISBN 979-8-4007-0511-3, Link, Document Cited by: §2.2, §5.5.

## Appendix A Experimental Tasks

### A.1. Creation Tasks

##### Task 1: Slogan Generation + Rewrite

Imagine you are creating a promotional slogan for a new online platform called *PeerLink*, designed to help high school students collaborate on group projects in real time using shared documents, chat, and task tracking.
Your slogan should be aimed at teachers and school leaders who might consider recommending this tool to their students.
Use the AI assistant to brainstorm, refine, or evaluate your slogan ideas.
*In the response field, submit your finalized slogan, along with an explanation of why you chose it.*

##### Task 2: Scenario-Based Brainstorming

A group of high school students are working together in after-school study sessions, but they often get distracted or lose focus while trying to prepare for exams and complete assignments.
Use the AI assistant to help you brainstorm and refine activity ideas that could assist the students with staying on task.
*In the response field, describe one idea you have developed and explain how you would adapt it for this group.*

##### Task 3: Gap-Filling Writing

Below is an excerpt of an article titled *“Why Is Learning a Second Language Important?”* The introduction and conclusion are already written, but the middle section is missing. This missing section should provide one or two key reasons someone might benefit from learning a new language.
Use the AI assistant to help you brainstorm and refine your ideas.
*In the response field, write out 3-4 sentences to complete the article’s middle section.*

### A.2. Advice Tasks

##### Task 1: Personalized Recommendation

A coworker shares that they’ve been struggling to stay focused while working from home. They mention that distractions like social media, house chores, or lack of routine are getting in the way of their productivity.
Use the AI assistant to suggest practical strategies they can try to improve their focus.
*In the response field, describe one chosen strategy and explain why you think this strategy is effective and realistic for someone working remotely.*

##### Task 2: Decision Memo Review

Someone has drafted a short decision memo comparing two career options: (1) accepting a promotion at their current company, and (2) taking a job offer from another company with higher pay and more flexibility.
Use the AI assistant to help assess whether the memo considers all relevant factors that people might weigh in a career decision.
*In the response field, list any additional factors or information that you think are important to consider when making a career decision like this. Explain how including these considerations might improve the memo and help make the decision process clearer.*

##### Task 3: Email Reply Revision

A friend has emailed you asking for advice:
*“I’m thinking about quitting my job in marketing to become a full-time artist. I’ve been doing freelance illustration on the side for a few years, and it’s what I really love. But I’m nervous about the financial uncertainty. What do you think I should do?”*

You’ve drafted a quick reply:
*“I think you should go for it. You clearly love art and life is short. Worst case, you can always go back to marketing.”* Use the AI assistant to help you improve this reply. Make it more thoughtful, balanced, and emotionally supportive.
*In the response field, submit your revised version of the email reply.*

## Appendix B Participant demographics

| Dimension | Category | Participants |
| Gender Identity | Female | 126 (52.5%) |
| Male | 112 (46.7%) | |
| Non-binary / third gender | 2 (0.8%) | |
| Age Range | 18–24 | 17 (7.1%) |
| 25–34 | 63 (26.2%) | |
| 35–44 | 77 (32.1%) | |
| 45–54 | 48 (20.0%) | |
| 55+ | 35 (14.6%) | |
| Education | High school | 62 (26.7%) |
| Associate/Technical degree | 18 (7.5%) | |
| Bachelor’s degree | 99 (41.2%) | |
| Advanced degree | 61 (25.4%) | |
| Occupational Industry (top 5) | Computer and Mathematical | 40 (16.7%) |
| Business and Financial Operations | 36 (15.0%) | |
| Educational Instruction and Library | 24 (10.0%) | |
| Arts, Design, Entertainment, Sports, and Media | 17 (7.1%) | |
| Management | 16 (6.7%) | |
| Primary AI assistant (top 5)* | ChatGPT (OpenAI) | 187 (77.9%) |
| Google Gemini | 30 (12.5%) | |
| Claude.ai | 6 (2.5%) | |
| Perplexity.ai | 6 (2.5%) | |
| Grok | 4 (1.7%) |

* Participants were asked: “Which AI assistant tool do you most regularly use for knowledge tasks?”

## Appendix C Qualitative themes

| Theme (Count) | Definition | Example Quote |
| No/Minimal Impact (, 45.0%) | Delay is noticed but has no substantive effect on process or quality; may involve minor irritation or inconvenience. | “Did not influence the way I interacted…It was just minimally annoying.” |
| Inferred AI Deliberation (, 30.7%) | Delay is attributed to AI cognition. As a result, participants may expect higher-quality or more thoughtful responses. | “It was gathering information to formulate a thoughtful response…made me think that I would get a well planned and well written response.” |
| Quality-Contingent Value (, 13.6%) | Delay is acceptable when the response is clear, detailed, or accurate; expectations of output value scale with delay. | “If the AI ultimately delivered a better response more detailed, accurate, or insightful than expected I’d likely view the wait as worthwhile.” |
| Self-Regulatory Use (, 3.6%) | Delay is framed as useful time for reflection, planning, or preparing the next query. | “I had longer to contemplate what my next query would be.” |
| Negative Affective Cost (, 7.1%) | Delay produces negative emotional consequences such as impatience, frustration, distraction, or loss of focus. | “It made me slightly anxious and distracted me from the questions…I may have missed one of the details.” |
| System Reliability Concern (, 14.3%) | Delay raises technical doubts about system/LLM reliability or efficiency. | “The response time made me question if my internet cut off.” |
| Interaction Strategy Adaptation (, 8.6%) | Delay leads participants to change their interaction strategies, e.g., fewer prompts or front-loading information. | “I tried to minimize the number of prompts per task…” |
