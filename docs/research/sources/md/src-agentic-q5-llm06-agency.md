:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#main .site-main role="main"}
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {.elementor .elementor-44900 .elementor-location-single .post-252 .llmrisk .type-llmrisk .status-publish .format-standard .has-post-thumbnail .hentry .ast-article-single elementor-type="single-post" elementor-id="44900" elementor-post-type="elementor_library"}
::::::: {.elementor-element .elementor-element-9766bbb .e-ecs-flex .e-flex .e-con-boxed .e-con .e-parent data-id="9766bbb" element_type="container" e-type="container" settings="{\"ecs_container_type\":\"flex\"}"}
:::::: e-con-inner
::::: {.elementor-element .elementor-element-217b3ff .exad-sticky-section-no .exad-glass-effect-no .elementor-widget .elementor-widget-xpro-featured-image data-id="217b3ff" element_type="widget" e-type="widget" widget_type="xpro-featured-image.default"}
:::: elementor-widget-container
::: xpro-featured-image
![](https://genai.owasp.org/wp-content/uploads/2024/04/Slide06.png){.attachment-large
.size-large fetchpriority="high" width="1024" height="524"
decoding="async"
srcset="https://genai.owasp.org/wp-content/uploads/2024/04/Slide06.png 1024w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide06-300x154.png 300w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide06-768x393.png 768w"
sizes="(max-width: 1024px) 100vw, 1024px" attachment-id="43150"
permalink="https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/slide06/"
orig-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide06.png"
orig-size="1024,524" comments-opened="1" image-title="Slide06"
image-description="" image-caption=""
large-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide06.png"}
:::
::::
:::::
::::::
:::::::

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {.elementor-element .elementor-element-dbb5a21 .e-ecs-flex .e-flex .e-con-boxed .e-con .e-parent data-id="dbb5a21" element_type="container" e-type="container" settings="{\"ecs_container_type\":\"flex\"}"}
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: e-con-inner
:::::::::::::::::::::::::::::::::: {.elementor-element .elementor-element-9122ed7 .e-con-full .e-ecs-flex .e-flex .e-con .e-child data-id="9122ed7" element_type="container" e-type="container" settings="{\"ecs_container_type\":\"flex\"}"}
:::: {.elementor-element .elementor-element-8582db9 .exad-sticky-section-no .exad-glass-effect-no .elementor-widget .elementor-widget-xpro-post-title data-id="8582db9" element_type="widget" e-type="widget" widget_type="xpro-post-title.default"}
::: elementor-widget-container
## [ LLM06:2025 Excessive Agency ]{.xpro-post-title-text} {#llm062025-excessive-agency .xpro-post-title}
:::
::::

::::::::::::::::::::::::::::::: {.elementor-element .elementor-element-67f706e .exad-sticky-section-no .exad-glass-effect-no .elementor-widget .elementor-widget-xpro-post-content data-id="67f706e" element_type="widget" e-type="widget" widget_type="xpro-post-content.default"}
:::::::::::::::::::::::::::::: elementor-widget-container
::::::::::::::::::::::::::::: xpro-elementor-content
An LLM-based system is often granted a degree of agency by its developer
-- the ability to call functions or interface with other systems via
extensions (sometimes referred to as tools, skills or plugins by
different vendors) to undertake actions in response to a prompt. The
decision over which extension to invoke may also be delegated to an LLM
'agent' to dynamically determine based on input prompt or LLM output.
Agent-based systems will typically make repeated calls to an LLM using
output from previous invocations to ground and direct subsequent
invocations.

Excessive Agency is the vulnerability that enables damaging actions to
be performed in response to unexpected, ambiguous or manipulated outputs
from an LLM, regardless of what is causing the LLM to malfunction.
Common triggers include:

- hallucination/confabulation caused by poorly-engineered benign
  prompts, or just a poorly-performing model;
- direct/indirect prompt injection from a malicious user, an earlier
  invocation of a malicious/compromised extension, or (in
  multi-agent/collaborative systems) a malicious/compromised peer agent.

The root cause of Excessive Agency is typically one or more of:

- excessive functionality;
- excessive permissions;
- excessive autonomy.

Excessive Agency can lead to a broad range of impacts across the
confidentiality, integrity and availability spectrum, and is dependent
on which systems an LLM-based app is able to interact with.

Note: Excessive Agency differs from Insecure Output Handling which is
concerned with insufficient scrutiny of LLM outputs.

::: {.markdown-heading dir="auto"}
### [Common Examples of Risks](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#common-examples-of-risks) {#common-examples-of-risks .heading-element dir="auto" tabindex="-1"}

[](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#common-examples-of-risks){#user-content-common-examples-of-risks
.anchor aria-label="Permalink: Common Examples of Risks"}
:::

::: {.markdown-heading dir="auto"}
#### 1. [Excessive Functionality](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#1-excessive-functionality) {#excessive-functionality .heading-element dir="auto" tabindex="-1"}

[](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#1-excessive-functionality){#user-content-1-excessive-functionality
.anchor aria-label="Permalink: 1. Excessive Functionality"}
:::

An LLM agent has access to extensions which include functions that are
not needed for the intended operation of the system. For example, a
developer needs to grant an LLM agent the ability to read documents from
a repository, but the 3rd-party extension they choose to use also
includes the ability to modify and delete documents.

::: {.markdown-heading dir="auto"}
#### 2. [Excessive Functionality](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#2-excessive-functionality) {#excessive-functionality-1 .heading-element dir="auto" tabindex="-1"}

[](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#2-excessive-functionality){#user-content-2-excessive-functionality
.anchor aria-label="Permalink: 2. Excessive Functionality"}
:::

An extension may have been trialled during a development phase and
dropped in favor of a better alternative, but the original plugin
remains available to the LLM agent.

::::: {.page title="Page 27"}
:::: layoutArea
::: column
#### 3. Excessive Functionality

An LLM plugin with open-ended functionality fails to properly filter the
input instructions for commands outside what's necessary for the
intended operation of the application. E.g., an extension to run one
specific shell command fails to properly prevent other shell commands
from being executed.
:::
::::
:::::

::: {.markdown-heading dir="auto"}
#### 4. [Excessive Permissions](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#4-excessive-permissions) {#excessive-permissions .heading-element dir="auto" tabindex="-1"}

[](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#4-excessive-permissions){#user-content-4-excessive-permissions
.anchor aria-label="Permalink: 4. Excessive Permissions"}
:::

An LLM extension has permissions on downstream systems that are not
needed for the intended operation of the application. E.g., an extension
intended to read data connects to a database server using an identity
that not only has SELECT permissions, but also UPDATE, INSERT and DELETE
permissions.

::: {.markdown-heading dir="auto"}
#### 5. [Excessive Permissions](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#5-excessive-permissions) {#excessive-permissions-1 .heading-element dir="auto" tabindex="-1"}

[](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#5-excessive-permissions){#user-content-5-excessive-permissions
.anchor aria-label="Permalink: 5. Excessive Permissions"}
:::

An LLM extension that is designed to perform operations in the context
of an individual user accesses downstream systems with a generic
high-privileged identity. E.g., an extension to read the current user's
document store connects to the document repository with a privileged
account that has access to files belonging to all users.

::: {.markdown-heading dir="auto"}
#### 6. [Excessive Autonomy](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#6-excessive-autonomy) {#excessive-autonomy .heading-element dir="auto" tabindex="-1"}

[](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#6-excessive-autonomy){#user-content-6-excessive-autonomy
.anchor aria-label="Permalink: 6. Excessive Autonomy"}
:::

An LLM-based application or extension fails to independently verify and
approve high-impact actions. E.g., an extension that allows a user's
documents to be deleted performs deletions without any confirmation from
the user.

::: {.markdown-heading dir="auto"}
### [Prevention and Mitigation Strategies](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#prevention-and-mitigation-strategies) {#prevention-and-mitigation-strategies .heading-element dir="auto" tabindex="-1"}

[](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#prevention-and-mitigation-strategies){#user-content-prevention-and-mitigation-strategies
.anchor aria-label="Permalink: Prevention and Mitigation Strategies"}
:::

The following actions can prevent Excessive Agency:

::: {.markdown-heading dir="auto"}
#### 1. [Minimize extensions](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#1-minimize-extensions) {#minimize-extensions .heading-element dir="auto" tabindex="-1"}

[](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#1-minimize-extensions){#user-content-1-minimize-extensions
.anchor aria-label="Permalink: 1. Minimize extensions"}
:::

Limit the extensions that LLM agents are allowed to call to only the
minimum necessary. For example, if an LLM-based system does not require
the ability to fetch the contents of a URL then such an extension should
not be offered to the LLM agent.

::: {.markdown-heading dir="auto"}
#### 2. [Minimize extension functionality](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#2-minimize-extension-functionality) {#minimize-extension-functionality .heading-element dir="auto" tabindex="-1"}

[](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#2-minimize-extension-functionality){#user-content-2-minimize-extension-functionality
.anchor aria-label="Permalink: 2. Minimize extension functionality"}
:::

Limit the functions that are implemented in LLM extensions to the
minimum necessary. For example, an extension that accesses a user's
mailbox to summarise emails may only require the ability to read emails,
so the extension should not contain other functionality such as deleting
or sending messages.

::: {.markdown-heading dir="auto"}
#### 3. [Avoid open-ended extensions](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#3-avoid-open-ended-extensions) {#avoid-open-ended-extensions .heading-element dir="auto" tabindex="-1"}

[](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#3-avoid-open-ended-extensions){#user-content-3-avoid-open-ended-extensions
.anchor aria-label="Permalink: 3. Avoid open-ended extensions"}
:::

Avoid the use of open-ended extensions where possible (e.g., run a shell
command, fetch a URL, etc.) and use extensions with more granular
functionality. For example, an LLM-based app may need to write some
output to a file. If this were implemented using an extension to run a
shell function then the scope for undesirable actions is very large (any
other shell command could be executed). A more secure alternative would
be to build a specific file-writing extension that only implements that
specific functionality.

::: {.markdown-heading dir="auto"}
#### 4. [Minimize extension permissions](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#4-minimize-extension-permissions) {#minimize-extension-permissions .heading-element dir="auto" tabindex="-1"}

[](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#4-minimize-extension-permissions){#user-content-4-minimize-extension-permissions
.anchor aria-label="Permalink: 4. Minimize extension permissions"}
:::

Limit the permissions that LLM extensions are granted to other systems
to the minimum necessary in order to limit the scope of undesirable
actions. For example, an LLM agent that uses a product database in order
to make purchase recommendations to a customer might only need read
access to a 'products' table; it should not have access to other tables,
nor the ability to insert, update or delete records. This should be
enforced by applying appropriate database permissions for the identity
that the LLM extension uses to connect to the database.

::: {.markdown-heading dir="auto"}
#### 5. [Execute extensions in user's context](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#5-execute-extensions-in-users-context) {#execute-extensions-in-users-context .heading-element dir="auto" tabindex="-1"}

[](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#5-execute-extensions-in-users-context){#user-content-5-execute-extensions-in-users-context
.anchor aria-label="Permalink: 5. Execute extensions in user's context"}
:::

Track user authorization and security scope to ensure actions taken on
behalf of a user are executed on downstream systems in the context of
that specific user, and with the minimum privileges necessary. For
example, an LLM extension that reads a user's code repo should require
the user to authenticate via OAuth and with the minimum scope required.

::: {.markdown-heading dir="auto"}
#### 6. [Require user approval](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#6-require-user-approval) {#require-user-approval .heading-element dir="auto" tabindex="-1"}

[](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#6-require-user-approval){#user-content-6-require-user-approval
.anchor aria-label="Permalink: 6. Require user approval"}
:::

Utilise human-in-the-loop control to require a human to approve
high-impact actions before they are taken. This may be implemented in a
downstream system (outside the scope of the LLM application) or within
the LLM extension itself. For example, an LLM-based app that creates and
posts social media content on behalf of a user should include a user
approval routine within the extension that implements the 'post'
operation.

::: {.markdown-heading dir="auto"}
#### 7. [Complete mediation](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#7-complete-mediation) {#complete-mediation .heading-element dir="auto" tabindex="-1"}

[](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#7-complete-mediation){#user-content-7-complete-mediation
.anchor aria-label="Permalink: 7. Complete mediation"}
:::

Implement authorization in downstream systems rather than relying on an
LLM to decide if an action is allowed or not. Enforce the complete
mediation principle so that all requests made to downstream systems via
extensions are validated against security policies.

::: {.markdown-heading dir="auto"}
#### 8. [Sanitise LLM inputs and outputs](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#8-sanitise-llm-inputs-and-outputs) {#sanitise-llm-inputs-and-outputs .heading-element dir="auto" tabindex="-1"}

[](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#8-sanitise-llm-inputs-and-outputs){#user-content-8-sanitise-llm-inputs-and-outputs
.anchor aria-label="Permalink: 8. Sanitise LLM inputs and outputs"}
:::

Follow secure coding best practice, such as applying OWASP's
recommendations in ASVS (Application Security Verification Standard),
with a particularly strong focus on input sanitisation. Use Static
Application Security Testing (SAST) and Dynamic and Interactive
application testing (DAST, IAST) in development pipelines.

The following options will not prevent Excessive Agency, but can limit
the level of damage caused:

- Log and monitor the activity of LLM extensions and downstream systems
  to identify where undesirable actions are taking place, and respond
  accordingly.
- Implement rate-limiting to reduce the number of undesirable actions
  that can take place within a given time period, increasing the
  opportunity to discover undesirable actions through monitoring before
  significant damage can occur.

::: {.markdown-heading dir="auto"}
### [Example Attack Scenarios](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#example-attack-scenarios) {#example-attack-scenarios .heading-element dir="auto" tabindex="-1"}

[](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#example-attack-scenarios){#user-content-example-attack-scenarios
.anchor aria-label="Permalink: Example Attack Scenarios"}
:::

An LLM-based personal assistant app is granted access to an individual's
mailbox via an extension in order to summarise the content of incoming
emails. To achieve this functionality, the extension requires the
ability to read messages, however the plugin that the system developer
has chosen to use also contains functions for sending messages.
Additionally, the app is vulnerable to an indirect prompt injection
attack, whereby a maliciously-crafted incoming email tricks the LLM into
commanding the agent to scan the user's inbox for senitive information
and forward it to the attacker's email address. This could be avoided
by:

- eliminating excessive functionality by using an extension that only
  implements mail-reading capabilities,
- eliminating excessive permissions by authenticating to the user's
  email service via an OAuth session with a read-only scope, and/or
- eliminating excessive autonomy by requiring the user to manually
  review and hit 'send' on every mail drafted by the LLM extension.

Alternatively, the damage caused could be reduced by implementing rate
limiting on the mail-sending interface.

::: {.markdown-heading dir="auto"}
### [Reference Links](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#reference-links) {#reference-links .heading-element dir="auto" tabindex="-1"}

[](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md#reference-links){#user-content-reference-links
.anchor aria-label="Permalink: Reference Links"}
:::

1.  [Slack AI data exfil from private
    channels](https://promptarmor.substack.com/p/slack-ai-data-exfiltration-from-private){rel="nofollow"}: **PromptArmor**
2.  [Rogue Agents: Stop AI From Misusing Your
    APIs](https://www.twilio.com/en-us/blog/rogue-ai-agents-secure-your-apis){rel="nofollow"}: **Twilio**
3.  [Embrace the Red: Confused Deputy
    Problem](https://embracethered.com/blog/posts/2023/chatgpt-cross-plugin-request-forgery-and-prompt-injection./){rel="nofollow"}: **Embrace
    The Red**
4.  [NeMo-Guardrails: Interface
    guidelines](https://github.com/NVIDIA/NeMo-Guardrails/blob/main/docs/security/guidelines.md): **NVIDIA
    Github**
5.  [Simon Willison: Dual LLM
    Pattern](https://simonwillison.net/2023/Apr/25/dual-llm-pattern/){rel="nofollow"}: **Simon
    Willison**

::: {.gsp_post_data post_type="llmrisk" cat="" modified="120" created="1712741274" data-title="LLM06:2025 Excessive Agency" home="https://genai.owasp.org"}
:::

::::::: {.sharedaddy .sd-sharing-enabled}
:::::: {.robots-nocontent .sd-block .sd-social .sd-social-icon .sd-sharing}
### Share this: {#share-this .sd-title}

::::: sd-content
- [[Share on X (Opens in new window)]{#sharing-twitter-252 hidden=""}
  X](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/?share=twitter){.share-twitter
  .sd-button .share-icon .no-text rel="nofollow noopener noreferrer"
  shared="sharing-twitter-252" target="_blank"
  aria-labelledby="sharing-twitter-252"}
- [[Share on Facebook (Opens in new window)]{#sharing-facebook-252
  hidden=""}
  Facebook](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/?share=facebook){.share-facebook
  .sd-button .share-icon .no-text rel="nofollow noopener noreferrer"
  shared="sharing-facebook-252" target="_blank"
  aria-labelledby="sharing-facebook-252"}
- [More](#){.sharing-anchor .sd-button .share-more role="button"
  aria-expanded="false"}
- 

:::: sharing-hidden
::: {.inner style="display: none;"}
- [[Print (Opens in new window)]{#sharing-print-252 hidden=""}
  Print](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/#print?share=print){.share-print
  .sd-button .share-icon .no-text rel="nofollow noopener noreferrer"
  shared="sharing-print-252" target="_blank"
  aria-labelledby="sharing-print-252"}
- [[Email a link to a friend (Opens in new window)]{#sharing-email-252
  hidden=""}
  Email](mailto:?subject=%5BShared%20Post%5D%20LLM06%3A2025%20Excessive%20Agency&body=https%3A%2F%2Fgenai.owasp.org%2Fllmrisk%2Fllm062025-excessive-agency%2F&share=email){.share-email
  .sd-button .share-icon .no-text rel="nofollow noopener noreferrer"
  shared="sharing-email-252" target="_blank"
  aria-labelledby="sharing-email-252"
  email-share-error-title="Do you have email set up?"
  email-share-error-text="If you're having problems sharing via email, you might not have email set up for your browser. You may need to create a new email yourself."
  email-share-nonce="2c5c9ee2ef"
  email-share-track-url="https://genai.owasp.org/llmrisk/llm062025-excessive-agency/?share=email"}
- [[Share on X (Opens in new window)]{#sharing-x-252 hidden=""}
  X](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/?share=x){.share-x
  .sd-button .share-icon .no-text rel="nofollow noopener noreferrer"
  shared="sharing-x-252" target="_blank"
  aria-labelledby="sharing-x-252"}
- 
:::
::::
:::::
::::::
:::::::
:::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::::: {.elementor-element .elementor-element-2167518 .e-con-full .e-ecs-flex .e-flex .e-con .e-child data-id="2167518" element_type="container" e-type="container" settings="{\"ecs_container_type\":\"flex\"}"}
:::: {.elementor-element .elementor-element-8088118 .exad-sticky-section-no .exad-glass-effect-no .elementor-widget .elementor-widget-heading data-id="8088118" element_type="widget" e-type="widget" widget_type="heading.default"}
::: elementor-widget-container
## LLM Top 10 {#llm-top-10 .elementor-heading-title .elementor-size-default}
:::
::::

:::::::::::::::::::::::::::::::::::: {.elementor-element .elementor-element-58b13df .xpro-post-grid-align-center .exad-sticky-section-no .exad-glass-effect-no .elementor-widget .elementor-widget-xpro-post-grid data-id="58b13df" element_type="widget" e-type="widget" settings="{\"column_grid\":\"1\",\"image_height\":{\"unit\":\"px\",\"size\":168,\"sizes\":[]},\"column_grid_tablet\":\"1\",\"column_grid_mobile\":\"1\",\"image_height_tablet\":{\"unit\":\"px\",\"size\":\"\",\"sizes\":[]},\"image_height_mobile\":{\"unit\":\"px\",\"size\":\"\",\"sizes\":[]},\"space_between\":{\"unit\":\"px\",\"size\":15,\"sizes\":[]},\"space_between_tablet\":{\"unit\":\"px\",\"size\":15,\"sizes\":[]},\"space_between_mobile\":{\"unit\":\"px\",\"size\":15,\"sizes\":[]},\"content_height\":{\"unit\":\"px\",\"size\":\"\",\"sizes\":[]},\"content_height_tablet\":{\"unit\":\"px\",\"size\":\"\",\"sizes\":[]},\"content_height_mobile\":{\"unit\":\"px\",\"size\":\"\",\"sizes\":[]}}" widget_type="xpro-post-grid.default"}
::::::::::::::::::::::::::::::::::: elementor-widget-container
:::::::::::::::::::::::::::::::::: {.xpro-post-grid-wrapper .xpro-post-grid-layout-7}
::::::::::::::::::::::::::::::::: {.xpro-post-grid-main .cbp}
::::: {.cbp-item .xpro-post-grid-item}
::: xpro-post-grid-image
![](https://genai.owasp.org/wp-content/uploads/2024/04/LLM01.25-300x154.png){.attachment-medium
.size-medium width="300" height="154" decoding="async"
srcset="https://genai.owasp.org/wp-content/uploads/2024/04/LLM01.25-300x154.png 300w, https://genai.owasp.org/wp-content/uploads/2024/04/LLM01.25-768x393.png 768w, https://genai.owasp.org/wp-content/uploads/2024/04/LLM01.25.png 1024w"
sizes="(max-width: 300px) 100vw, 300px" attachment-id="43144"
permalink="https://genai.owasp.org/llmrisk/llm01-prompt-injection/llm01-25/"
orig-file="https://genai.owasp.org/wp-content/uploads/2024/04/LLM01.25.png"
orig-size="1024,524" comments-opened="1" image-title="LLM01.25"
image-description="" image-caption=""
large-file="https://genai.owasp.org/wp-content/uploads/2024/04/LLM01.25.png"}
:::

::: xpro-post-grid-content
[](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## LLM01:2025 Prompt Injection {#llm012025-prompt-injection .xpro-post-grid-title}

A Prompt Injection Vulnerability occurs when user prompts alter the
LLM's behavior or output in unintended ways. These inputs\...

[](https://genai.owasp.org/llmrisk/llm01-prompt-injection/){.xpro-post-grid-btn}
:::
:::::

::::: {.cbp-item .xpro-post-grid-item}
::: xpro-post-grid-image
![](https://genai.owasp.org/wp-content/uploads/2024/04/Slide02-300x154.png){.attachment-medium
.size-medium width="300" height="154" decoding="async"
srcset="https://genai.owasp.org/wp-content/uploads/2024/04/Slide02-300x154.png 300w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide02-768x393.png 768w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide02.png 1024w"
sizes="(max-width: 300px) 100vw, 300px" attachment-id="43145"
permalink="https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/slide02/"
orig-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide02.png"
orig-size="1024,524" comments-opened="1" image-title="Slide02"
image-description="" image-caption=""
large-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide02.png"}
:::

::: xpro-post-grid-content
[](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/)

## LLM02:2025 Sensitive Information Disclosure {#llm022025-sensitive-information-disclosure .xpro-post-grid-title}

Sensitive information can affect both the LLM and its application
context. This includes personal identifiable information (PII),
financial details,\...

[](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/){.xpro-post-grid-btn}
:::
:::::

::::: {.cbp-item .xpro-post-grid-item}
::: xpro-post-grid-image
![](https://genai.owasp.org/wp-content/uploads/2024/04/Slide03-300x154.png){.attachment-medium
.size-medium loading="lazy" width="300" height="154" decoding="async"
srcset="https://genai.owasp.org/wp-content/uploads/2024/04/Slide03-300x154.png 300w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide03-768x393.png 768w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide03.png 1024w"
sizes="(max-width: 300px) 100vw, 300px" attachment-id="43153"
permalink="https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/slide03/"
orig-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide03.png"
orig-size="1024,524" comments-opened="1" image-title="Slide03"
image-description="" image-caption=""
large-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide03.png"}
:::

::: xpro-post-grid-content
[](https://genai.owasp.org/llmrisk/llm032025-supply-chain/)

## LLM03:2025 Supply Chain {#llm032025-supply-chain .xpro-post-grid-title}

LLM supply chains are susceptible to various vulnerabilities, which can
affect the integrity of training data, models, and deployment\...

[](https://genai.owasp.org/llmrisk/llm032025-supply-chain/){.xpro-post-grid-btn}
:::
:::::

::::: {.cbp-item .xpro-post-grid-item}
::: xpro-post-grid-image
![](https://genai.owasp.org/wp-content/uploads/2024/04/Slide04-300x154.png){.attachment-medium
.size-medium loading="lazy" width="300" height="154" decoding="async"
srcset="https://genai.owasp.org/wp-content/uploads/2024/04/Slide04-300x154.png 300w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide04-768x393.png 768w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide04.png 1024w"
sizes="(max-width: 300px) 100vw, 300px" attachment-id="43152"
permalink="https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/slide04/"
orig-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide04.png"
orig-size="1024,524" comments-opened="1" image-title="Slide04"
image-description="" image-caption=""
large-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide04.png"}
:::

::: xpro-post-grid-content
[](https://genai.owasp.org/llmrisk/llm042025-data-and-model-poisoning/)

## LLM04:2025 Data and Model Poisoning {#llm042025-data-and-model-poisoning .xpro-post-grid-title}

Data poisoning occurs when pre-training, fine-tuning, or embedding data
is manipulated to introduce vulnerabilities, backdoors, or biases. This
manipulation\...

[](https://genai.owasp.org/llmrisk/llm042025-data-and-model-poisoning/){.xpro-post-grid-btn}
:::
:::::

::::: {.cbp-item .xpro-post-grid-item}
::: xpro-post-grid-image
![](https://genai.owasp.org/wp-content/uploads/2024/04/Slide05-300x154.png){.attachment-medium
.size-medium loading="lazy" width="300" height="154" decoding="async"
srcset="https://genai.owasp.org/wp-content/uploads/2024/04/Slide05-300x154.png 300w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide05-768x393.png 768w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide05.png 1024w"
sizes="(max-width: 300px) 100vw, 300px" attachment-id="43151"
permalink="https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/slide05/"
orig-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide05.png"
orig-size="1024,524" comments-opened="1" image-title="Slide05"
image-description="" image-caption=""
large-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide05.png"}
:::

::: xpro-post-grid-content
[](https://genai.owasp.org/llmrisk/llm052025-improper-output-handling/)

## LLM05:2025 Improper Output Handling {#llm052025-improper-output-handling .xpro-post-grid-title}

Improper Output Handling refers specifically to insufficient validation,
sanitization, and handling of the outputs generated by large language
models\...

[](https://genai.owasp.org/llmrisk/llm052025-improper-output-handling/){.xpro-post-grid-btn}
:::
:::::

::::: {.cbp-item .xpro-post-grid-item}
::: xpro-post-grid-image
![](https://genai.owasp.org/wp-content/uploads/2024/04/Slide06-300x154.png){.attachment-medium
.size-medium loading="lazy" width="300" height="154" decoding="async"
srcset="https://genai.owasp.org/wp-content/uploads/2024/04/Slide06-300x154.png 300w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide06-768x393.png 768w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide06.png 1024w"
sizes="(max-width: 300px) 100vw, 300px" attachment-id="43150"
permalink="https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/slide06/"
orig-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide06.png"
orig-size="1024,524" comments-opened="1" image-title="Slide06"
image-description="" image-caption=""
large-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide06.png"}
:::

::: xpro-post-grid-content
[](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)

## LLM06:2025 Excessive Agency {#llm062025-excessive-agency-1 .xpro-post-grid-title}

An LLM-based system is often granted a degree of agency by its developer
-- the ability to call functions\...

[](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/){.xpro-post-grid-btn}
:::
:::::

::::: {.cbp-item .xpro-post-grid-item}
::: xpro-post-grid-image
![](https://genai.owasp.org/wp-content/uploads/2024/04/Slide07-300x154.png){.attachment-medium
.size-medium loading="lazy" width="300" height="154" decoding="async"
srcset="https://genai.owasp.org/wp-content/uploads/2024/04/Slide07-300x154.png 300w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide07-768x393.png 768w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide07.png 1024w"
sizes="(max-width: 300px) 100vw, 300px" attachment-id="43149"
permalink="https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/slide07/"
orig-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide07.png"
orig-size="1024,524" comments-opened="1" image-title="Slide07"
image-description="" image-caption=""
large-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide07.png"}
:::

::: xpro-post-grid-content
[](https://genai.owasp.org/llmrisk/llm072025-system-prompt-leakage/)

## LLM07:2025 System Prompt Leakage {#llm072025-system-prompt-leakage .xpro-post-grid-title}

The system prompt leakage vulnerability in LLMs refers to the risk that
the system prompts or instructions used to\...

[](https://genai.owasp.org/llmrisk/llm072025-system-prompt-leakage/){.xpro-post-grid-btn}
:::
:::::

::::: {.cbp-item .xpro-post-grid-item}
::: xpro-post-grid-image
![](https://genai.owasp.org/wp-content/uploads/2024/04/Slide08-300x154.png){.attachment-medium
.size-medium loading="lazy" width="300" height="154" decoding="async"
srcset="https://genai.owasp.org/wp-content/uploads/2024/04/Slide08-300x154.png 300w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide08-768x393.png 768w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide08.png 1024w"
sizes="(max-width: 300px) 100vw, 300px" attachment-id="43148"
permalink="https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/slide08/"
orig-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide08.png"
orig-size="1024,524" comments-opened="1" image-title="Slide08"
image-description="" image-caption=""
large-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide08.png"}
:::

::: xpro-post-grid-content
[](https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/)

## LLM08:2025 Vector and Embedding Weaknesses {#llm082025-vector-and-embedding-weaknesses .xpro-post-grid-title}

Vectors and embeddings vulnerabilities present significant security
risks in systems utilizing Retrieval Augmented Generation (RAG) with
Large Language Models\...

[](https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/){.xpro-post-grid-btn}
:::
:::::

::::: {.cbp-item .xpro-post-grid-item}
::: xpro-post-grid-image
![](https://genai.owasp.org/wp-content/uploads/2024/04/Slide09-300x154.png){.attachment-medium
.size-medium loading="lazy" width="300" height="154" decoding="async"
srcset="https://genai.owasp.org/wp-content/uploads/2024/04/Slide09-300x154.png 300w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide09-768x393.png 768w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide09.png 1024w"
sizes="(max-width: 300px) 100vw, 300px" attachment-id="43147"
permalink="https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/slide09/"
orig-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide09.png"
orig-size="1024,524" comments-opened="1" image-title="Slide09"
image-description="" image-caption=""
large-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide09.png"}
:::

::: xpro-post-grid-content
[](https://genai.owasp.org/llmrisk/llm092025-misinformation/)

## LLM09:2025 Misinformation {#llm092025-misinformation .xpro-post-grid-title}

Misinformation from LLMs poses a core vulnerability for applications
relying on these models. Misinformation occurs when LLMs produce
false\...

[](https://genai.owasp.org/llmrisk/llm092025-misinformation/){.xpro-post-grid-btn}
:::
:::::

::::: {.cbp-item .xpro-post-grid-item}
::: xpro-post-grid-image
![](https://genai.owasp.org/wp-content/uploads/2024/04/Slide10-300x154.png){.attachment-medium
.size-medium loading="lazy" width="300" height="154" decoding="async"
srcset="https://genai.owasp.org/wp-content/uploads/2024/04/Slide10-300x154.png 300w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide10-768x393.png 768w, https://genai.owasp.org/wp-content/uploads/2024/04/Slide10.png 1024w"
sizes="(max-width: 300px) 100vw, 300px" attachment-id="43146"
permalink="https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/slide10/"
orig-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide10.png"
orig-size="1024,524" comments-opened="1" image-title="Slide10"
image-description="" image-caption=""
large-file="https://genai.owasp.org/wp-content/uploads/2024/04/Slide10.png"}
:::

::: xpro-post-grid-content
[](https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/)

## LLM10:2025 Unbounded Consumption {#llm102025-unbounded-consumption .xpro-post-grid-title}

Unbounded Consumption refers to the process where a Large Language Model
(LLM) generates outputs based on input queries or\...

[](https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/){.xpro-post-grid-btn}
:::
:::::
:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
