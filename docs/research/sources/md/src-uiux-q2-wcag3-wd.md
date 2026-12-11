- This version:
- https://www.w3.org/TR/2026/WD-wcag-3.0-20260910/
- Latest published version:
- https://www.w3.org/TR/wcag-3.0/
- Latest editor's draft:
- https://w3c.github.io/wcag3/guidelines/
- History:
- https://www.w3.org/standards/history/wcag-3.0/
- Commit history
- Editors:
- Former editors:
- Feedback:
- GitHub w3c/wcag3 (pull requests, new issue, open issues)
- public-agwg-comments@w3.org with subject line
`[wcag-3.0]`(archives)*… message topic …*

Copyright
©
2021-2026
World Wide Web Consortium.
W3C®
liability,
trademark and
document use rules apply.

W3C Accessibility Guidelines (WCAG) 3.0 will provide a wide range of recommendations for making web content more accessible to users with disabilities. Following these guidelines will address many of the needs of users with blindness, low vision and other vision impairments; deafness and hearing loss; limited movement and dexterity; speech disabilities; sensory disorders; cognitive and learning disabilities; and combinations of any of these disabilities. These guidelines address the accessibility of web content on desktops, laptops, tablets, mobile devices, wearable devices, and other Web of Things devices. The guidelines apply to various types of web content, including static, dynamic, interactive, and streaming content; audiovisual media; virtual and augmented reality; and alternative access presentation and control. These guidelines also address related web tools such as user agents (browsers and assistive technologies), content management systems, authoring tools, and testing tools.

Each guideline in this standard provides information on accessibility practices that address documented user needs of people with disabilities. Guidelines are supported by multiple requirements and assertions to determine whether the need has been met. Guidelines are also supported by technology-specific methods to meet each requirement or assertion.

To keep pace with changing technology, this specification is expected to be updated regularly and might introduce new methods, requirements, and guidelines to address new needs as technologies evolve. For entities that make formal claims of conformance to these guidelines, several tiers of reporting are available to address the diverse nature of digital content and the type of testing that is performed.

For an overview of WCAG 3 and links to WCAG technical and educational material, see WCAG 3 Introduction.

*This section describes the status of this
document at the time of its publication. A list of current W3C
publications and the latest revision of this technical report can be found
in the
W3C standards and drafts index.*

This is an update to W3C Accessibility Guidelines (WCAG) 3.0. It includes all requirements that have reached the developing status.

To comment, file an issue in the wcag3 GitHub repository. Create separate GitHub issues for each comment, rather than commenting on multiple topics in a single issue. It is free to create a GitHub account to file issues. If filing issues in GitHub is not feasible, email public-agwg-comments@w3.org (comment archive).

In-progress updates to the guidelines can be viewed in the public Editor's Draft.

This document was published by the Accessibility Guidelines Working Group as a Working Draft using the Recommendation track.

Publication as a Working Draft does not imply endorsement by W3C and its Members.

This is a draft document and may be updated, replaced, or obsoleted by other documents at any time. It is inappropriate to cite this document as other than a work in progress.

This document was produced by a group operating under the W3C Patent Policy. W3C maintains a public list of any patent disclosures made in connection with the deliverables of the group; that page also includes instructions for disclosing a patent. An individual who has actual knowledge of a patent that the individual believes contains Essential Claim(s) must disclose the information in accordance with section 6 of the W3C Patent Policy.

This document is governed by the 18 August 2025 W3C Process Document.

*This section (with its subsections) provides advice only and does not specify guidelines, meaning it is informative or non-normative.*

Introduction

*This summary is non-normative.*

- W3C Accessibility Guidelines (WCAG) 3.0 shows ways to make web content and apps usable by people with disabilities. WCAG 3 is a newer standard than the Web Content Accessibility Guidelines (WCAG) 2.
- WCAG 3 does not replace WCAG 2. WCAG 2 is used around the world and will still be required by different countries for a long time to come.
- Meeting WCAG 2 at AA level means you will be close to meeting WCAG 3, but there may be differences.
- This draft only includes requirements that have reached the developing status. This means that we have a general agreement on the topic but not all the details are worked out.
- We would like feedback on this draft. You can raise a GitHub issue or email public-agwg-comments@w3.org.

End of summary for Introduction


This draft includes an updated list of the potential guidelines, requirements, and assertions. It also includes updates to conformance. While this draft has moved closer toward completion, it still has several years of work. Details will change and we encourage comments based on the questions below.

Requirements and assertions at the Exploratory status are not included in this Working Draft. If you would like to see the complete list, please review the Editor's Draft.

Please consider the following questions when reviewing this draft:

- Are there user needs which are not covered?
- The conformance model has been updated, there are several questions in the WCAG 3 Introduction
- Is the "applies when" and "except when" format for requirements understandable and useful?
- Does the increased granularity of the requirements help understanding and application or would consolidating requirements be a better approach?
- Do the changes to conformance and reporting better support adoption and use?

To provide feedback, please open a new issue in the WCAG 3 GitHub repository. Create a separate GitHub issue for each topic, rather than commenting on multiple topics in a single issue.

If it's not feasible for you to use GitHub, email your comments to public-agwg-comments@w3.org (comment archive). Please put your comments in the body of the message, not as an attachment.

The list of requirements is longer than the list of success criteria in WCAG 2. This is because:

- the intent at this stage is to be as inclusive as possible of potential requirements, and
- WCAG 3 requirements are more granular than WCAG 2 success criteria.

The final set of requirements in WCAG 3 will be different from what is in this draft. Requirements are likely to be added, combined, and removed. We also expect changes to the text of the requirements. Not all of the requirements will be used to meet the base level of conformance.

As part of the WCAG 3 drafting process, each normative section of this document is given a status. This status is used to indicate how far along in the development this section is, how ready it is for experimental adoption, and what kind of feedback the Accessibility Guidelines (AG) Working Group is looking for.

**Placeholder**: This content is temporary. It showcases the type of content to expect here. All of this is expected to be replaced. No feedback is needed on placeholder content.**Exploratory**: This content is not refined; details and definitions may be missing. The working group is exploring what direction to take with this section. Feedback should be about the proposed direction.**Developing**: This content has been roughly agreed on in terms of what is needed for this section, although not all high-level concerns have been settled. Details have been added, but are yet to be worked out. Feedback should be focused on ensuring the section is usable and reasonable, in a broad sense.**Refining**: This content is ready for wide public review and experimental adoption. The working group has reached consensus on this section. Feedback should be focused on the feasibility of implementation.**Mature**: This content is believed by the working group to be ready for recommendation. Feedback on this section should be focused on edge-case scenarios that the working group may not have anticipated.

This specification presents a new model and guidelines to make web content and applications accessible to people with disabilities. W3C Accessibility Guidelines (WCAG) 3.0 supports a wide set of user needs, uses new approaches to testing, and allows frequent maintenance of guidelines and related content to keep pace with accelerating technology changes. WCAG 3 supports this evolution by focusing on the functional needs of users. These needs are then supported by guidelines that are written as outcome statements, requirements, assertions, and technology-specific methods to meet those needs.

WCAG 3 is a successor to Web Content Accessibility Guidelines 2.2 [WCAG22] and previous versions, but does not deprecate WCAG 2. It will also incorporate some content from and partially extend User Agent Accessibility Guidelines 2.0 [UAAG20] and Authoring Tool Accessibility Guidelines 2.0 [ATAG20]. These earlier versions provided a flexible model that kept them relevant for over 15 years. However, changing technology and changing needs of people with disabilities have led to the need for a new model to address content accessibility more comprehensively and flexibly.

There are many differences between WCAG 2 and WCAG 3. The WCAG 3 guidelines address the accessibility of web content on desktops, laptops, tablets, mobile devices, wearable devices, and other Web of Things devices. The guidelines apply to various types of web content, including static, dynamic, interactive, and streaming content; visual and auditory media; virtual and augmented reality; and alternative access presentation and control methods. These guidelines also address related web tools such as user agents (browsers and assistive technologies), content management systems, authoring tools, and testing tools.

Each guideline in this standard provides information on accessibility practices that address documented user needs of people with disabilities. Guidelines are supported by multiple requirements to determine whether the need has been met. Guidelines are also supported by technology-specific methods to meet each requirement.

Content that conforms to WCAG 2.2 Level A and Level AA is expected to meet most of the minimum conformance level of this new standard but, since WCAG 3 includes additional tests and different scoring mechanics, additional work will be needed to reach full conformance. Since the new standard will use a different conformance model, the Accessibility Guidelines (AG) Working Group expects that some organizations may wish to continue using WCAG 2, while others may wish to migrate to the new standard. For those that wish to migrate to WCAG 3, the Working Group will provide transition support materials, which may use mapping and other approaches to facilitate migration.

*This section (with its subsections) provides requirements which must be followed to conform to the specification, meaning it is normative.*

Guidelines

*This summary is non-normative.*

The following guidelines are being considered for WCAG 3. They are currently a list of topics which we expect to explore more thoroughly in future drafts. The list includes current WCAG 2 guidance and additional requirements. The list will change in future drafts.

Unless otherwise stated, requirements assume the content described is provided both visually and programmatically.

End of summary for Guidelines


Editor's note

The individuals and organizations that use WCAG vary widely and include web designers and developers, policymakers, purchasing agents, teachers, and students. To meet the varying needs of this audience, several layers of guidance will be provided including guidelines written as outcome statements, requirements that can be tested, assertions, a rich collection of methods, resource links, and code samples.

** The following list is an initial set of potential guidelines and requirements that the Working Group will be exploring. The goal is to guide the next phase of work. They should be considered drafts and should not be considered as final content of WCAG 3.0**.

Ordinarily, exploratory content includes editor's notes listing concerns and questions for each item. Because this Guidelines section is very early in the process of working on WCAG 3, this editor's note covers most of the content in this section. Unless otherwise noted, all items in the list are exploratory at this point. It is a list of all possible topics for consideration. Not all items listed will be included in the final version of WCAG 3.0.

The guidelines and requirements listed below came from analysis of user needs that the Working Group has been studying, examining, and researching. They have not been refined and do not include essential exceptions or methods. Some requirements may be best addressed by authoring tools or at the platform level. Many requirements need additional work to better define the scope and to ensure they apply correctly to multiple languages, cultures, and writing systems. We will address these questions as we further explore each requirement.

**Additional Research**

One goal of publishing this list is to identify gaps in current research and request assistance filling those gaps.

Editor's notes indicate the requirements within this list where the Working Group has not found enough research to fully validate the guidance and create methods to support it or additional work is needed to evaluate existing research. If you know of existing research or if you are interested in conducting research in this area, please file a GitHub issue or send an email to public-agwg-comments@w3.org (comment archive).

Users have equivalent alternatives for images.

Core requirement

Non-decorative images are detectable.

**Applies when** content includes non-decorative images.

Core requirement

Text alternatives are available for non-decorative images.

Core requirement

Text alternatives for non-decorative images convey the equivalent purpose to the image.

Users have alternatives available for non-text, non-image content that conveys context or meaning.

Core requirement

All non-text content that is not decorative includes a programmatically determinable equivalent text alternative.

Users have transcripts for audio content.

Core requirement

A text transcript is adjacent to audio and video content.

**Except when**

- The audio or video content has no spoken dialogue.
- The audio or video is decorative.
- The media is already a media alternative for text and is clearly labeled as such.

Core requirement

Dialogue transcripts are available for all prerecorded audio and video content.

**Except when**

- The audio or video content is an alternative for text and is clearly labeled as such.
- The audio or video has no spoken content and serves only as background.

Core requirement

Dialogue transcripts are available for all live audio and video content.

**Except when**

- The audio or video content is an alternative for text and is clearly labeled as such.
- The audio or video has no spoken content and serves only as background.

Core requirement

Equivalent transcripts are available for audio and video content.

**Except when** the audio or video has no spoken content and serves only as background.

Core requirement

Descriptive transcripts are provided for prerecorded audio and video content.

**Except when**

- The media is purely decorative.
- The media is already a media alternative for text and is clearly labeled as such.
- The visual track includes no information that is not already conveyed in the audio track (for example, a “talking head” video where only the speaker is visible against a static background).

Supplemental requirement

Speakers are identified understandably within all transcripts.

**Applies when** there are multiple speakers in the video.

**Except when**

- The speaker has a hidden identity as part of narrative structure.
- Identity is identifiable within the context of use.

Supplemental requirement

When more than one language is spoken in audio content, the language spoken by each speaker is identified in all transcripts.

**Except when** words are used incidentally.

Core requirement

Sounds needed to understand the media are identified or described in transcripts.

**Applies when** there is sound.

**Except when** the video is decorative.

Core requirement

Visual information needed to understand the media is described in transcripts.

Editor's note

- This includes actions, charts or informative visuals, scene changes, and on-screen text,

Assertion

[Title, role, or organization] asserts that:

- Our organization has a style guide that includes guidance on transcripts and a policy and/or processes that the style guide must be followed.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of when the style guide was published
- date of assertion (if different from the date of the conformance claim)

Recommended internal documentation (Informative):

- summary of the needs of users involved
- identified issues and details of solutions applied
- copy or snapshot of the style guide

Assertion

[Title, role, or organization] asserts that:

- We have conducted usability testing with users who need transcripts, and changes were made to fix or mitigate the issues found.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of when the usability testing was conducted
- date of assertion (if different from the date of the conformance claim)

Recommended internal documentation (Informative):

- scope
- types of disabilities each user had
- number of users (for each type of disability)
- date of testing
- identified issues and details of solutions applied

[Title, role, or organization] asserts that:

- We have reviewed the transcripts.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of the review
- date of assertion (if different from the date of the conformance claim)

Recommended internal documentation (Informative):

- role of the creator
- number of creators (for each Role)
- date (Period) of review
- examples of fixed issues based on the review

Users have audio descriptions for video content.

Core requirement

Audio descriptions are available in prerecorded video for visual content needed to understand the media.

Editor's note

WCAG 3 needs to specify how to handle video content with audio that does not include gaps to insert audio descriptions. Two possible solutions are providing an exception that allows the content author(s) to use descriptive transcripts instead or requiring content authors to provide an extended audio description.

**Except when** the video content is an alternative for text and is clearly labeled as such.

Core requirement

The information conveyed by audio descriptions is equivalent to the visual content needed to understand the media.

Core requirement

Audio descriptions are synchronized with video content without overlapping dialogue and meaningful audio content.

**Except when** there are no audio descriptions.

Supplemental requirement

Audio descriptions are available in live video for visual content needed to understand the media.

Core requirement

The video pauses to extend the audio track and provides an extended audio description to describe visual information needed to understand the media.

**Applies when** the existing pauses in a soundtrack are not long enough.

Core requirement

The information conveyed by extended audio descriptions is equivalent to the visual content needed to understand the media.

Supplemental requirement

A mechanism is available that allows users to change the audio description language if multiple languages are available.

Supplemental requirement

A mechanism is available to turn audio descriptions on and off.

**Except when** audio descriptions are hard-coded into the audio or video content.

Supplemental requirement

Speakers are identified understandably within all audio descriptions.

**Applies when** there are multiple speakers in the video.

**Except when**

- The speaker has a hidden identity as part of narrative structure.
- Identity is identifiable within the context of use.

Supplemental requirement

When more than one language is spoken in audio content, the language spoken by each speaker is identified in all audio descriptions.

**Except when** words are used incidentally.

Core requirement

Sounds needed to understand the media are identified or described in captions and transcripts.

**Applies when** there is sound.

**Except when** the video is decorative.

Core requirement

Visual information needed to understand the media is described in audio descriptions.

Editor's note

- This includes actions, charts or informative visuals, scene changes, and on-screen text,

Assertion

[Title, role, or organization] asserts that:

- Our organization has a style guide that includes guidance on audio descriptions and a policy and/or processes that the style guide must be followed.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of when the style guide was published
- date of assertion (if different from the date of the conformance claim)

Recommended internal documentation (Informative):

- summary of the needs of users involved
- identified issues and details of solutions applied
- copy or snapshot of the style guide

Assertion

[Title, role, or organization] asserts that:

- We have conducted usability testing with users who need audio descriptions, and changes were made to fix or mitigate the issues found.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of when the usability testing was conducted
- date of assertion (if different from the date of the conformance claim)

Recommended internal documentation (Informative):

- scope
- types of disabilities each user had
- number of users (for each type of disability)
- date of testing
- identified issues and details of solutions applied

[Title, role, or organization] asserts that:

- We have reviewed the audio descriptions.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of the review
- date of assertion (if different from the date of the conformance claim)

Recommended internal documentation (Informative):

- role of the creator
- number of creators (for each Role)
- date (Period) of review
- examples of fixed issues based on the review

Users have equivalent sign language interpretation for audio content.

Supplemental requirement

Sign language interpretation is provided for all prerecorded audio content in the primary sign language that is most appropriate for each intended audience or region.

**Except when**

- The audio content is an alternative for visual content and is clearly labeled as such.
- The audio content is decorative background sound.
- The audio is an interface sound effect.

Supplemental requirement

A mechanism is available to show and hide sign language interpretation.

**Except when**

- Sign language interpretation is hard-coded into the video content.
- A sign language interpreted version is provided as a separate video.

Assertion

[Title, role, or organization] asserts that:

- Our organization has a policy to provide sign language interpretation for live in-person, hybrid, and fully online events/meetings.

Information that needs to be included publicly:

- title, role, or organization making the assertion (with contact information)
- date of assertion (if different from the date of the conformance claim)
- date the policy was last reviewed/updated
- how sign language interpretation can be requested
- format: email, phone, contact form
- timeline/deadline for requesting (maybe just the average timeline)


Recommended internal documentation (Informative):

- approved vendors and contact information
- steps for hosting on each platform used
- versioned communications guide for announcing sign language availability for each meeting/event

Users have content that does not rely on a single sense or perception.

Core requirement

Information is not conveyed by hue alone.

Note

Information conveyed includes but is not limited to presenting data or meaning, indicating an action, prompting a response, distinguishing between items, conveying boundaries. Artistic expression is not part of information conveyed.

**Except when**

- Content is artistic or expressive.
- Content is designed only for a device that is limited to presenting hues.

Core requirement

Parts of graphical objects required to understand the content meet a minimum contrast ratio test

**Except when** a particular presentation of graphical objects is essential to the information being conveyed.

Core requirement

Information is not conveyed through visual depth perception alone.

Core requirement

Information is not conveyed by sound alone.

**Except when** content is audio-based media.

Note

Information conveyed includes but is not limited to presenting data or meaning, indicating an action, prompting a response, distinguishing between items, conveying boundaries. Artistic expression is not part of information conveyed.

Core requirement

Information is not conveyed by spatial audio alone.

Note

Information conveyed includes but is not limited to presenting data or meaning, indicating an action, prompting a response, distinguishing between items, and conveying boundaries. Artistic expression is not part of information conveyed.

Assertion

[Title, role, or organization] asserts that:

- We provide a video player that supports appropriate media alternatives. The video player includes the following features [list all that apply]:
- supports closed captions in a standard caption format
- turning captions on and off
- turning audio descriptions on and off
- adjusting caption styles, including but not limited to: font size, font weight, font style, font color, background color, background transparency, and placement
- changing the location of captions
- changing the language of the audio descriptions


**Applies when** a video is used that does not play in standard browsers.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of assertion (if different from the date of the conformance claim)
- feature included from the list

Recommended internal documentation (Informative):

- video player documentation detailing functional support for media alternatives

Assertion

[Title, role, or organization] asserts that:

- We provide an audio player that supports appropriate media alternatives. The audio player includes the following features [list all that apply]:
- turning audio descriptions on and off
- changing the language of the audio descriptions


**Applies when** an audio format is used that does not play in standard browsers.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of assertion (if different from the date of the conformance claim)
- feature included from the list

Recommended internal documentation (Informative):

- audio player documentation detailing functional support for media alternatives

Users can read visually rendered text.

Editor's note

AGWG remains committed to providing Text Appearance guidance for multiple scripts and/or languages. To support our internationalization goals, AGWG is exploring ways to:

- not require WCAG 3 to be republished when metrics are added for more scripts/languages,
- make script/language-specific metrics normative,
- meet the needs of different scripts and languages by allowing flexibility in which metrics are required and in their values, and
- preserve backward compatibility.

**We need help from people with expertise in non-Latin scripts and languages.** For example, the Text Appearance guideline includes provisions on line height and spacing, and these provisions need to work for Latin-based and non-Latin-based scripts and languages.

We are updating the WCAG 3 wiki on evidence and research needed to include specific areas we need to work through to ensure that the Text Appearance provisions meet the needs of users with disabilities worldwide. If you are aware of research in this area and/or would like to partner with us on this work, please email public-agwg-comments@w3.org.

Core requirement

The default/authored presentation of blocks of text meets the minimum @@ [values to be determined] for:

- inline margin
- block margin
- line length
- line height

Editor's note

If you are aware of research in this area, especially involving non-Latin scripts, please email public-agwg-comments@w3.org.

Core requirement

The default/authored presentation of text style property meets the minimum @@ [values to be determined] for:

- typeface
- font size
- font width
- text decoration
- letter spacing
- capitalization
- end-of-line hyphenation

Editor's note

If you are aware of research in this area, especially involving non-Latin scripts, please email public-agwg-comments@w3.org.

Core requirement

The default visual presentation of text meets @@[contrast measure to be determined].

**Applies when** text is presented, including text embedded in an image format.

**Except when** the text is:

- also present elsewhere in the page/view which meets the requirement
- part of an inactive interactive element
- pure decoration
- not visible to anyone
- part of a picture that includes significant other visual content
- part of a logo or brand name

Note

Transparency can cause testing issues, but should be tested as the rendered color.

Editor's note

The contrast algorithm used in WCAG 3 is yet to be determined. For this draft, the requirement assumes the algorithm will include a size/weight factor. If the algorithm does not include size/weight, it will need to be added to this requirement text.

A separate requirement may be needed if red/green color vision deficiency (CVD) is not accounted for within the contrast algorithm.

Core requirement

The presentation of blocks of text can be adjusted, without loss of content or functionality, to meet the @@ [values to be determined] for:

- inline margin
- block margin
- line length
- line height
- justification

Note

The requirement is that the text is manipulable and the style attributes can be overridden.

**Except when** the style attribute is hard-coded, such as raw text that is capitalized or hyphenated.

Editor's note

If you are aware of research in this area, especially involving non-Latin scripts, please email public-agwg-comments@w3.org.

Core requirement

The presentation of text style properties can be adjusted, without loss of content or functionality, to meet the @@ [values to be determined] for:

- typeface
- font width
- text decoration
- capitalization
- automatic end-of-line hyphenation

Note

The requirement is that the text is manipulable and the style attributes can be overridden.

**Except when** the text style property is hard-coded, such as raw text that is capitalized or hyphenated.

Editor's note

If you are aware of research in this area, especially involving non-Latin scripts, please email public-agwg-comments@w3.org.

Core requirement

Text can be increased in size to at least 200% of the platform’s default body-text size.

**Except when** the same text is available elsewhere in the page/view which can be increased to at least 200% of the platform’s default body-text size.

Core requirement

The foreground and background color of text can be adjusted without losing content or functionality.

Note

The requirement is that the text is manipulable and the colors can be overridden. That could be achieved by the user-agent (including operating system, browser, and assistive technology), or provided by the content author.

**Applies when** text is presented, including text embedded in an image format.

**Except when** the text is:

- also present elsewhere in the page/view which meets the requirement
- part of an inactive interactive element
- pure decoration
- not visible to anyone
- part of a picture that includes significant other visual content
- part of a logo

Supplemental requirement

The default/authored presentation of blocks of text meets the enhanced @@ [values to be determined] for:

- inline margin
- block margin
- line length
- line height

Editor's note

If you are aware of research in this area, especially involving non-Latin scripts, please email public-agwg-comments@w3.org.

Supplemental requirement

The default/authored presentation of text style properties meets the enhanced @@ [values to be determined] for:

- typeface
- font size
- font width
- text decoration
- letter spacing
- capitalization
- end-of-line hyphenation

Editor's note

If you are aware of research in this area, especially involving non-Latin scripts, please email public-agwg-comments@w3.org.

Supplemental requirement

The default visual presentation of text meets @@[contrast measure to be determined, at a higher level than the core requirement for Text contrast sufficient (minimum)].

Editor's note

The contrast algorithm used in WCAG 3 is yet to be determined. For this draft, the requirement assumes the algorithm will include a size/weight factor. If the algorithm does not include size/weight, it will need to be added to this requirement text.

**Applies when** text is presented, including text embedded in an image format.

**Except when** the text is:

- also present elsewhere in the page/view which meets the requirement
- part of an inactive interactive element
- pure decoration
- not visible to anyone
- part of a picture that includes significant other visual content
- part of a logo

Supplemental requirement

Content that is exported, saved, or printed retains user-applied text-appearance customizations.

**Applies when** the page/view can be exported, saved, or printed.

Users can access text content and its meaning with text-to-speech tools.

Core requirement

All visible text has a programmatically determinable equivalent.

**Except when** making visible text programmatically determinable would lead to duplication within the view.

Core requirement

The human language of all content within the view is programmatically determinable.

**Except when**

- A language tag is not available in [iso-639-2023], or
- The technology used to create the view does not support indicating languages.

Core requirement

Numerical information includes sufficient context in written text and a programmatic equivalent to avoid confusion when presenting dates, temperatures, time, and Roman numerals.

Note

Numerical metadata is information that provides context about the numbers presented. This context helps users understand what the numbers represent and how they should be read. Without these cues, numbers can be ambiguous or misleading, making it harder for users to understand the intended meaning—especially across different regions, disciplines, or assistive technologies.

Users can understand the content without having to process complex or unclear language.

Editor's note

This guideline will include exceptions for poetic, scriptural, artistic, and other content whose main goal is expressive rather than informative.

Editor's note

See also: Structure as these guidelines are closely related.

Editor's note

To ensure this guideline works well across different languages, we are working with W3C’s Accessibility Internationalization Community Group, the Internationalization (i18n) Working Group, and others to review and refine the testing and techniques for these provisions. If you are aware of any readability guidance for your language or region, particularly for languages other than English, please email public-agwg-comments@w3.org.

Core requirement

Explanations of abbreviations are available when first used.

**Except when** the abbreviation is:

- used so often it has become a word with its own dictionary entry, such as “scuba,” “info,” and “HTML”,
- used in a logo, or
- included in a longer phrase, such as “brand DNA,” whose meaning needs to be defined to meet the non-literal language requirement.

Supplemental requirement

Explanations or unambiguous alternatives are available in text content for non-literal language, such as idioms and metaphors.

**Except when** text content is:

- poetic,
- scriptural,
- artistic, or
- expressive rather than informational.

Editor's note

Translation software and other tools can aid content authors in identifying non-literal language.

Core requirement

A summary is available for long-form text content and:

- is identifiable visually and programmatically,
- uses concise sentences, and
- provides access to explanations of any uncommon words that are used in the summary.

Editor's note

Research is needed to determine the number of words that trigger the summary requirement and whether this threshold varies for different languages. If you are aware of research in this area, please email public-agwg-comments@w3.org.

**Applies when** a page/view with continuous long-form text content that is organized in paragraphs and has 300 or more words.

**Except when** long-form text content continues on multiple pages/views, only the first page/view requires a summary.

Supplemental requirement

Common words are used, and definitions are available for uncommon words.

**Applies when** human languages have more than 1,500 words.

**Except when**

- the words are for names of people or places, or
- the language does not have a high-frequency corpus.

Note

This is not a core requirement because a list of common words would not cover terms that are known by specific audiences, such as accounting terms on an accounting site. However, in future guidance for policymakers, it is an example of a supplemental requirement that could be made mandatory for public service and education providers.

Lists of common words are called high-frequency corpora. They exist for many languages including Arabic, Hindi, Mandarin, and Russian as well as American English, British English, and Canadian English.

Editor's note

Research shows that using common words and defining uncommon words improves understanding. Making Content Usable for People with Cognitive and Learning Disabilities recommends using the 1,500 highest-frequency words or phrases because people with severe language impairments are most likely to know these terms. However, more research is needed to confirm if the same threshold applies to many languages for distinguishing common from uncommon words.

Core requirement

Diacritics required to identify the correct meaning of each word are available.

**Applies when** a human language has a version that removes diacritics for proficient readers.

Note 1

A diacritic is a small mark that is added to a letter or character that changes how it is pronounced or what it means. Diacritics may appear above, below, within, or between letters or characters.

Note 2

Hebrew and Arabic are examples of human languages that omit diacritics for proficient readers.

Supplemental requirement

Sentences do not include nested clauses.

**Except when** text content:

- is poetic, scriptural, artistic, or expressive rather than informational, or
- provides legal information.

Supplemental requirement

Sentences do not include unnecessary words.

**Except when** text content is:

- poetic,
- scriptural,
- artistic, or
- expressive rather than informational.

Note

Automated tools can help content authors identify unnecessary words in many languages, including Arabic, English, Hindi, Mandarin, and Russian.

Assertion

[Title, role, or organization] asserts that:

- Our organization has a process and policy to review text content for clear language before publication. The process includes confirming:
- All of the core requirements in the ‘Clear Language’ guideline are met.
- Verb tense is chosen for ease of understanding.
- Content uses short paragraphs.
- Paragraphs that convey information begin with a sentence stating the main point or purpose (often called a topic sentence).
- If a style guide is used by content authors, it must provide guidance on these aspects of clear language.
- If author training is provided, it must provide guidance on these aspects of clear language.


Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of when the policy was implemented
- date of assertion (if different from the date of the conformance claim)

Recommended internal documentation (Informative):

- copy of the policy implementing the clear language review
- date author training was provided (if any)
- number or proportion of authors who completed the training
- copy of the style guide (if any) where clear language review has been defined

Assertion

[Title, role, or organization] asserts that:

- Our organization has a process and policy for reviewing text content to identify complex ideas such as processes, workflows, relationships, or chronological information, and adding visual aids to help readers understand them.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of when the policy was implemented
- date of assertion (if different from the date of the conformance claim)

Recommended internal documentation (Informative):

- copy of the policy implementing the use of visual aids
- date author training was provided (if any)
- number or proportion of authors who completed the training
- copy of the style guide (if any) where visual aids have been defined

Users can see which element has keyboard focus.

Supplemental requirement

The focusable item uses the user agent default focus indicator.

Core requirement

If a custom focus indicator is used, it has sufficient adjacent contrast and change of contrast.

**Applies when** the user agent’s default focus indicator is replaced by a custom focus indicator.

Supplemental requirement

If a custom focus indicator is used, it has sufficient size and adjacency.

**Applies when** the user agent’s default focus indicator is replaced by a custom focus indicator.

Assertion

[Title, role, or organization] asserts that:

- Our organization has a style guide that includes guidance on focus indicators and a policy and/or processes that the style guide must be followed.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of when the design style guide was published
- date of assertion (if different from the date of the conformance claim)

Recommended internal documentation (Informative):

- copy of the policy implementing the use of design style guide on focus style
- whether training was provided for authors
- date training was provided
- number or proportion of authors who completed the training

- copy of the design style guide (if any) where focus style has been defined

Users can see the location of the pointer focus.

Core requirement

There is a visible indication of the activation of an interactive element when selected by the pointer.

**Applies when** the platform does not use a visible pointer indicator.

Note

This is primarily aimed at touch-interfaces and VR where you don’t have a pointer indicator, but do need to know when something has been selected.

Supplemental requirement

The user can choose to always have a visible pointer indicator.

**Applies when** the platform does not use a visible pointer indicator.

Note

This is primarily aimed at eye-tracking and touch-screens, where it is useful for the user to be able to have a visible indicator, but it wouldn’t be universal. This aims to avoid it being in the way for some users.

Core requirement

The default pointer meets the @@[non-text-contrast] requirement, and is at least as large as the platform default.

**Applies when** the pointer indicator appearance can be adjusted from the platform default.

Note

There can be multiple types of pointer indicator. For example, arrow, hand, caret. The size requirement applies to whichever type of indicator would be the default for that scenario.

Supplemental requirement

The user can ensure that the appearance of the pointer is not overridden by the authored interface.

**Except when** changing the pointer appearance is essential.

Core requirement

There is a visible pointer indicator.

**Except when**

- The pointer is on a video - it can be hidden if there is a pointer mechanism to un-hide the pointer indicator.
- The pointer controls the direction of view in a virtual or real world environment.

Note

Examples of pointers which do not always show the pointer indicator:

- A touch-screen interface does not need to have an indicator as the pointer is not on an element before activating it.
- An eye-tracking interface highlights the element under the gaze of the user, but otherwise does not have a pointer indicator.
- A game where you use the pointer to move the entire view around a virtual environment.

Core requirement

The pointer indicator is always visible.

**Except when**

- The pointer is on a video and is not moving.
- The pointer controls the direction of view in a virtual or real world environment.

Supplemental requirement

Provide a more visible pointer indicator than the platform default. The enhanced pointer indicator can be enabled in a setting, and be visible temporarily (for a few seconds) or permanently.

Users can interact with interactive elements that behave as expected.

Assertion

[Title, role, or organization] asserts that:

- A review has been conducted and changes made (when necessary) to ensure that Components with the same functionality behave consistently:
- Components that perform the same function behave in the same way and use the same visual indicators.
- Within the component, interactive elements with the same function have consistent labels.
- Standard user interface designs for the platform are used when applicable.


Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of when the review was completed
- date of assertion (if different from the date of the conformance claim)

Recommended internal documentation (Informative):

- results from the review
- process or policy for maintaining the review

Supplemental requirement

Where an interactive element with the same purpose is used across pages/views, its visual position in the layout is maintained.

**Except when**

- The location changes due to a page variation or viewport change, or
- The layout changes due to being part of a process.

Assertion

[Title, role, or organization] asserts that:

- A review has been conducted and changes made (when necessary) to ensure that Components follow established conventions:
- Each component follows applicable platform conventions for how users interact with that type of component.
- If a component library is used, then each component in the library:
- is tested for accessibility before being used
- follows applicable platform conventions for how users interact with that type of component



Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of when the review was completed
- date of assertion (if different from the date of the conformance claim)

Recommended internal documentation (Informative):

- results from the review
- process or policy for maintaining the review

Note

A component library specifies a set of standardized components used in a product or products. It can include code to use, but at a minimum would define how the component is used and define pointer, keyboard, and assistive technology interactions.

Using a component library can help larger teams and organizations provide a consistent experience.

Examples of component libraries include GDS, Carbon Design System, and Lion.

Examples of platform patterns are ARIA Platform Authoring Guide (web), Apple human interface guidelines, and Android Material Design.

Users have information about interactive elements that is identifiable and usable visually and using assistive technology.

Core requirement

Visual information required to identify interactive elements and states meet a minimum contrast ratio test.

**Except when**

- The interactive element is inactive, or
- The appearance of the component is determined by the user agent and not modified by the content author.

Core requirement

Persistent names (including labels) that identify the purpose of the interactive element are visually and programmatically available.

Note

Visible labels can be text or non-text, for instance icons.

Core requirement

Changes to interactive element names, roles, values, or states are visually and programmatically indicated.

Core requirement

Field constraints and conditions are available.

Core requirement

The programmatic name includes the visual label.

Core requirement

Accurate names, roles, values, and states are available for interactive elements.

Users can navigate and operate content using only the keyboard.

Core requirement

All components on the page/view that can be operated by pointer, audio (voice or other), gesture, camera, or other means can be operated using keyboard interface only.

Core requirement

All content that can be accessed by other input modalities can be accessed using keyboard interface only.

Note 1

All content includes content made available via mechanisms including but not limited to hovers, right clicks.

Note 2

Other input modalities include pointing devices, voice and speech recognition, gesture, camera, and any other means of input or control.

Note 3

The “Keyboard operable” requirement allows you to navigate to all actionable elements, but if the next element is 5 screens down, you also need to be able to access all the content. Also, if the content is in expanding sections, you need to not only open them but also access all of the content, not just its actionable elements.

Supplemental requirement

Documentation for each custom keyboard command is actively available on the page/view to which it applies, or within the applicable process.

Core requirement

Custom keyboard commands do not conflict with standard platform keyboard commands or they can be remapped.

Supplemental requirement

When keyboard focus moves from one context to another within a page/view, whether automatically or by user request, the keyboard focus is preserved so that, when the user returns to the previous context, the keyboard focus is restored to its previous location unless that location no longer exists.

Core requirement

Components that can be activated or entered using the keyboard interface, can be deactivated or exited using a standard keyboard navigation-operation technique, standard platform keyboard commands.

**Except when** the non-standard keyboard navigation technique is described in the page/view or earlier in the process.

Core requirement

The keyboard focus only moves as a result of user interaction.

**Except when**

- The keyboard focus automatically moves to the next interactive elements in keyboard navigation order on completion of some user action, such when the focus moves between the fields for a time-based one-time password (TOTP) code.
- The keyboard focus results from security or emergency situations, such as warning about an imminent session timeout that would cause the user to lose their work.
- The user is informed of the potential keyboard focus move before it happens and given the chance to avoid the move.

Supplemental requirement

Except for skip links and other elements that are hidden but specifically added to aid keyboard navigation, tabbing does not move the keyboard focus onto content that was not visible before the tab action.

Note

Accordions, dropdown menus, and ARIA tab panels are examples of expandable content. According to this requirement, these would not expand simply because they include an element in the tab-order contained in them. They would either not expand or would not have any tab-order elements in them.

Users can use keyboard without unnecessary physical or cognitive effort.

Supplemental requirement

Adjacent interactive elements that achieve the same outcome are not included in the page/view.

**Except when** that outcome is a form of dismissal.

Note

A common pattern is having a component that includes a linked image and some linked text, where both links go to the same content. Someone using screen reading software can be disoriented from the unnecessary chatter, and a keyboard user has to navigate through more tab stops than should be necessary. Combining adjacent links that go to the same content improves the user experience.

Assertion

[Title, role, or organization] asserts that:

- A review has been conducted and changes made (when necessary) to ensure that there is minimal difference between the number of input commands required when using the keyboard interface only and the number of commands when using other input modalities.

Note

Other input modalities include pointing devices, voice and speech recognition, gesture, camera, and any other means of input or control.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of when the review was conducted
- date of assertion (if different from the date of the conformance claim)
- scope of assertion (if different from the conformance claim)

Recommended internal documentation (Informative):

- copy of the review implementing the use of user interface design principles that include minimizing the difference between the number of input commands required when using the keyboard interface only and the number of commands when using other input modalities
- whether training was provided for authors
- date training was provided
- number or proportion of authors who completed the training
- copy of the user interface design principles document

Pointer input is consistent and all functionality can be done with simple pointer input in a time and pressure insensitive way.

Core requirement

At least one of the following is true for functionality that can be activated using a simple pointer input:

- No down event
- The down event of the pointer is not used to execute any part of the function.
- Cancel or undo
- Completion of the function is on the up event and a mechanism is available to cancel the function before completion, or there is a mechanism to undo the function after completion.
- Up reversal
- The up event reverses any outcome of the preceding down event.

**Except when** completing the function on the down event is essential.

Core requirement

All functionality and content available using complex pointer inputs is also available using a simple pointer input, or a sequence of simple pointer inputs that do not require timing.

Note 1

Complex pointer inputs are not banned, but they cannot be the only way to accomplish an action.

Note 2

Simple pointer input is different than single pointer input and is more restrictive than simply using a single pointer.

Supplemental requirement

Core requirement

Core requirement

Provide alternatives to speech input and facilitate speech control.

Core requirement

Content or functionality does not rely on speech alone.

**Except when** speech input is essential to the functionality.

Core requirement

A real-time text option is available for real-time bidirectional voice communication.

Assertion

[Title, role, or organization] asserts that:

- We have tested voice input and communication systems with generated speech to ensure the systems work with artificial speech as well as human speech.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of when the policy was implemented
- date of assertion (if different from the date of the conformance claim)

Recommended internal documentation (Informative):

- systems tested
- accuracy rates

Users have the option to use different input techniques and combinations and switch between them.

Core requirement

A mechanism is available to dismiss content that appears on pointer hover or keyboard focus without moving pointer hover or keyboard focus, unless the additional content does not obscure or replace other content.

**Applies when** receiving and then removing pointer hover or keyboard focus triggers additional content to become visible and then hidden, and the visual presentation of the additional content is controlled by the author and not by the user agent.

Note

This applies to content that appears in addition to the triggering of the interactive element itself. Since hidden interactive elements that are made visible on keyboard focus (such as links used to skip to another part of a page/view) do not present additional content, they are not covered by this requirement.

Core requirement

If pointer hover can trigger content, then the pointer can be moved over the additional content without the additional content disappearing.

**Applies when** receiving and then removing pointer hover or keyboard focus triggers additional content to become visible and then hidden, and the visual presentation of the additional content is controlled by the author and not by the user agent.

Note

This applies to content that appears in addition to the triggering of the interactive element itself. Since hidden interactive elements that are made visible on keyboard focus (such as links used to skip to another part of a page/view) do not present additional content, they are not covered by this requirement.

Supplemental requirement

Content that appears on pointer hover or keyboard focus remains visible until the hover or keyboard focus trigger is removed, the user dismisses it, or its information is no longer valid.

**Applies when** receiving and then removing pointer hover or keyboard focus triggers additional content to become visible and then hidden, and the visual presentation of the additional content is controlled by the author and not by the user agent.

Note

This applies to content that appears in addition to the triggering of the interactive element itself. Since hidden interactive elements that are made visible on keyboard focus (such as links used to skip to another part of a page/view) do not present additional content, they are not covered by this requirement.

Core requirement

Path-based gestures are not the only way of achieving any functionality.

**Except when** a path-based gesture is essential to the functionality.

Supplemental requirement

The ability to switch between input methods is available at any time.

Core requirement

Functionality does not rely solely on full or gross body movement.

**Except when** full or gross body movement is essential to the functionality.

Note

This includes both detection of body movement and actions to the device, such as shaking, that require body movement.

Core requirement

Content and functionality does not rely solely on eye tracking.

**Except when** eye tracking is essential.

Note 1

This is primarily aimed at ensuring there is an alternative for people who cannot use eye tracking (but do have sight) due to eye conditions.

Note 2

Some platforms may only allow eye tracking. Ideally the platforms allow additional mechanisms for control.

Core requirement

Pointer selection of elements moves the keyboard focus to that element, even if the user selects an interactive element and drags away from the element without activation.

**Applies when** content can interfere with pointer or keyboard focus behavior.

Users have alternative authentication methods available to them.

Core requirement

Biometric identification is not the only way to identify or authenticate.

Note

Biometrics includes facial recognition software, fingerprinting, vocal patterns and other voice characteristics.

Core requirement

Voice identification is not the only way to identify or authenticate.

Users know about and can correct errors.

Core requirement

Errors that are programmatically determined are identified and the problem is described to the user in text.

Supplemental requirement

Error messages include suggestions for corrections.

**Applies when** errors require corrections by the user.

**Except when** including suggestions would jeopardize the security or purpose of the content.

Supplemental requirement

Error messages are visually indicated using at least two of the following:

- a symbol that is consistent throughout the conformance scope
- color that differentiates the error message from surrounding content
- a textual indication

Supplemental requirement

Error messages persist at least until the error is resolved or the user dismisses them.

Core requirement

When input validation fails, the errors are visually and programmatically associated with the element that caused the error or that can resolve it.

Supplemental requirement

Error messages are visually collocated with the error source or the focus is moved to the error message and a mechanism is available to move to the input that is in error.

**Applies when** error messages relate to user input.

Users can review, confirm and fix information they submit in order to prevent errors.

Core requirement

Data entry interfaces allow for users to do at least one of the following before submission:

- Review, confirm, and correct all information.
- Review and correct input errors found during validation.

**Except when** entered data is auto-saved and/or reversible.

Editor's note

Editors are looking at removing the grey area that may exist in this requirement due to interpretations of the word “submission“ (pressing “Submit” in the UI or receiving information server-side).

Supplemental requirement

Data entry interfaces notify users of submission status at the time of submission.

**Applies when** data submission has succeeded or failed.

Supplemental requirement

Data entered is validated after the user enters data, either:

- when the user leaves the field, or
- when the form is submitted

Assertion

[Title, role, or organization] asserts that:

- For each form in the conformance claim, we have reviewed the form designs to reduce the possibility of users making mistakes.

This review includes checking to make sure that we:

- Make the user enter as little information as possible.
- Clearly indicate required fields.
- For long numbers, divide input fields into chunks (supporting autocomplete across fields).
- Use an interface where only valid input can be selected.
- Use autocomplete and personalization of form controls.
- Use common words and metrics or units that users are likely to be familiar with.
- Automatically correct input errors when possible and reliable.
- Provide the user with known suggestions and corrections.

Information that needs to be included publicly:

- title, role, or organization making the assertion
- date of assertion (if different from the date of the conformance claim)

Recommended internal documentation (Informative):

- documentation of which forms were reviewed
- documentation of any changes made as a result of the review
- date of usability testing, if applicable

Users do not experience physical harm from content.

Core requirement

Flashes are below the general flash and red flash thresholds.

**Applies when** content includes flashes.

**Except when** the flashing is essential.

Note

If there is an accessibility supported method of setting a user-preference to prevent flashing, the content can be considered to avoid flashing if that preference is respected.

Editor's note

There is research into the size and frequency metrics underway. The exact values are likely to change before WCAG3 is published.

Supplemental requirement

Flashes are below the general flash and red flash thresholds without a minimum size.

**Applies when** content includes flashes.

Note

Avoiding flashing entirely is the safest option because some people who may not know they are susceptible to photosensitive seizures, and some people may have a much larger view of content than the default (zoomed in or with the display close to the eye).

Core requirement

Content does not include pseudo-motion or visual motion lasting longer than 5 seconds.

**Except when** the motion or pseudo-motion is essential.

Supplemental requirement

Content does not include pseudo-motion or visual motion lasting longer than 5 seconds.

Core requirement

A warning is provided before users encounter triggers and a mechanism is available to access the same information without the triggering content.

**Applies when** triggers are present.

Note

Triggers are flashing, motion lasting more than 5 seconds, and pseudo-motion.

Core requirement

Haptic feedback can be reduced or turned off.

**Applies when** content triggers haptic feedback.

**Except when** the operating system or user agent converts non-haptic feedback to haptics at user request.

Core requirement

Audio shifting designed to create a perception of motion can be paused or turned off.

**Applies when** content includes audio shifting.

**Except when** operating system or user agent triggers audio shifting.

Assertion

[Title, role, or organization] asserts that:

- We have reviewed content for violent, explicit, or troubling content and provided appropriate warnings before accessing the content.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of when the review was conducted
- date of assertion (if different from the date of the conformance claim)

Note

Troubling content will vary based on culture or individual situations, and reviews should take target audiences into consideration.

Users have consistent and recognizable layouts available.

Assertion

[Title, role, or organization] asserts that:

- We have reviewed layout conventions for similar products or processes.
- The layout used follows a conventional pattern or a tested non-conventional pattern was used.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of assertion (if different from the date of the conformance claim)

Recommended internal documentation (Informative):

- report covering review of layouts for similar products or processes
- design log capturing decision to use specific layouts
- if a non-conventional layout is used, usability testing results that demonstrate the utility of the approach taken

Users can determine their location in content both visually and using assistive technologies.

Core requirement

Assertion

[Title, role, or organization] asserts that:

- We have reviewed conventions for presenting current location within the conformance scope.
- The presentation of current location within the conformance scope uses appropriate visually and programmatically patterns.

Note

It is often helpful for users to understand where within a digital product they are. There are many ways to achieve this, for example, a breadcrumb. Ideally this is consistently presented throughout the conformance scope but for some pages/views it may make less sense to include. For example, including a breadcrumb trail on the homepage or on pages that sit outside the hierarchy, for example a shopping cart.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of assertion (if different from the date of the conformance claim)

Recommended internal documentation (Informative):

- design log capturing decision to use specific approaches to current location patterns used within the conformance scope
- if a non-conventional design pattern is used, usability testing results that demonstrate the utility of the design approach taken

Core requirement

A list of all steps in a multi-step process is visually and programmatically available at each step.

**Except when** the total number of steps is unknown, or the sequence of steps depends on user actions.

Core requirement

The current step within a multi-step process is visually and programmatically indicated.

Core requirement

When content triggers a change of page/view there is a visual change within the view and programmatic notification of the change.

Supplemental requirement

A visual and programmatically available mechanism exists that allows users to return to the starting point of the conformance scope.

**Except when**

- The page/view is the starting point of the conformance scope.
- It is essential to the functionality not to provide this mechanism.

Note

Where the conformance scope is a sub-part of larger digital product, then the starting point should be the conformance scope starting point. For example, an organization’s careers website that is separate from the main website.

Recommended practice

Mechanisms that return the user to the starting point of the conformance scope are available in prominent positions both programmatically and visually.

Note

For HTML, a good programmatic positioning of such a mechanism would be early in the DOM.

Users can understand and navigate through the content using structure.

Editor's note

See also: Clear Language as these guidelines are closely related.

Supplemental requirement

Relationships of meaning between elements are conveyed programmatically.

Core requirement

Meaningful blocks of content are programmatically determinable and visually presented with sufficient surrounding space.

Core requirement

Meaningful blocks of content have a semantically appropriate label that defines their purpose.

**Except when** a label is not needed to understand the purpose of the content within the context of use.

Editor's note

- Add example(s) of labels and heading usage

Supplemental requirement

Meaningful blocks of content are organized with a logical hierarchy of headings.

**Except when** the technology does not support heading levels.

Core requirement

Ordered content includes programmatically determinable markers that indicate the position of each item.

**Except when** the nature of the ordering of the content is presented immediately prior.

Note

This includes lists and processes.

Supplemental requirement

Styling is used to enhance the visual separation between meaningful blocks of content.

Assertion

[Title, role, or organization] asserts that:

- Our organization has a process and policy for reviewing written content for clear structure before publication. The process includes confirming:
- all of the core requirements in the Structure guideline are met
- content sections are as concise as possible
- icons are considered as possible ways to help users understand the content structure and identify key parts
- authors consider when to turn sentences into lists to make the information easier to understand and remember

- If a style guide is used by authors, it must provide guidance on these aspects of clear structure.
- If author training is provided, it must provide guidance on these aspects of clear structure.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of when the policy was implemented
- date of assertion (if different from the date of the conformance claim)

Recommended internal documentation (Informative):

- copy of the policy implementing the clear structure review
- whether training was provided for authors:
- date training was provided
- number or proportion of authors who completed the training

- copy of the style guide (if any) where clear structure review has been defined

Assertion

[Title, role, or organization] asserts that:

- We conducted usability testing to ensure that a diverse group of users, including people with cognitive and mental health challenges, understand the site’s information hierarchy and menu organization and are able to find key information.

Information that needs to be included publicly:

- title, role, or organization making the assertion
- date of assertion
- date of the testing

Recommended internal documentation (Informative):

- documentation of usability testing and results
- scope of testing
- number of participants and disabilities represented
- documentation of changes made as a result of usability findings

Users can perceive and operate user interface components and navigation without obstruction.

Core requirement

Users have consistent and alternative methods for navigation.

Supplemental requirement

The relative order of structural components remains consistent throughout each variation of pages/views in the conformance scope.

**Applies when** in a set of pages/views.

Note

Relative order means that content can be added or removed, but repeated items are in the same order relative to each other.

Users can complete tasks without needing to memorize nor complete advanced cognitive tasks.

Core requirement

Automated input of personal information from user agents, third-party tools, or paste is not prevented.

Note

Personal information includes but is not limited to names and passwords.

Core requirement

Processes can be completed without a cognitive function test.

Users have enough time to read and use content.

Supplemental requirement

Supplemental requirement

Assertion

[Title, role, or organization] asserts that:

- Products and processes in scope have no non-essential time limits for engagement or completion.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of assertion

Supplemental requirement

Users are informed at the start of the process or session that a time limit exists, its length, and that it can be adjusted.

**Applies when** pages/views within the conformance scope have a time limit.

**Except when** hiding the existence of the time limit is essential.

Users do not encounter deception when completing tasks.

Core requirement

During the completion of a process, preselected options that impact finance, privacy or safety are visibly and programmatically available to the user by default.

Assertion

[Title, role, or organization] asserts that:

- We conducted a usability test that included participants with cognitive disabilities and/or mental health based disabilities to evaluate content for misleading wording, artificial pressure, misdirection, and other deceptive practices.
- We removed any deceptive practices found.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of assertion

Recommended internal documentation (Informative):

- number of participants
- the deceptive practices evaluated
- maintained records of usability testing protocol, and results
- disabilities represented within the group of participants

Assertion

[Title, role, or organization] asserts that:

- We conducted an expert review to evaluate content for misleading wording, artificial pressure, misdirection, and other deceptive practices.
- We removed any deceptive practices found.

Information that needs to be included publicly:

- title, role, or organization making the assertion
- date of assertion

Recommended internal documentation (Informative):

- the deceptive practices evaluated
- maintained records of deceptive practices found, and resolutions

Users do not have to reenter information or redo work.

Supplemental requirement

Supplemental requirement

Information previously entered by or provided to the user that is required to be entered again in the same process is either auto-populated, or available for the user to select.

**Except when**

- Re-entering the information is essential,
- The information is required to ensure the security of the content, or
- Previously entered information is no longer valid.

Supplemental requirement

Data entry and other task completion processes allow saving and resuming from the current step in the task.

**Except when** the task completion is part of a real-time event, and no alternative to the time limit is possible.

Users understand how to complete tasks.

Supplemental requirement

The interface indicates when user input or action is required in order to proceed to the next step.

**Applies when** the user needs to complete an action in order to proceed to the next step.

Supplemental requirement

Information and resources that are needed to complete a multi-step process are provided at the start of the process, including the:

- number of steps it might take (if known in advance),
- details of any resources needed to perform the task, and
- overview of the process and next step.

**Applies when** the user needs to complete a multi-step process.

Supplemental requirement

The instructions needed to complete a multi-step process are available.

**Applies when** the user needs to complete a multi-step process.

Users can complete tasks without unnecessary steps.

Assertion

[Title, role, or organization] asserts that:

- Usability testing has been conducted to review for unnecessary steps in the process or unnecessary information being requested.
- The sample of test participants included people with cognitive disabilities and/or mental health based disabilities.

Information that needs to be included publicly:

- title, role, or organization making the assertion
- date of assertion

Recommended internal documentation (Informative):

- maintained records of usability testing protocol, scope of the testing, and results
- number of participants and disabilities represented within the group of participants
- record of actions taken to address identified issues

Users understand the benefits, risks, and consequences of options they select.

Core requirement

Choices with legal, financial, privacy, or security consequences are accompanied by a description of the benefits, risks, and potential consequences when users make the choice.

Supplemental requirement

Legal, financial, privacy, and security consequences are provided before finalizing an agreement.

**Applies when** entering an agreement is required.

Assertion

[Title, role, or organization] asserts that:

- When considering the safety and security of our users, we considered use cases of people with diverse disabilities. For example, people with cognitive or learning disabilities are sometimes targeted on social media for sexual exploitation and other bad intent.
- Research has been conducted on risks to safety, wellbeing, and mental health for users with diverse disabilities and, when risks are found, all reasonable practical steps have been identified and taken to mitigate the risk.

Information that needs to be included publicly:

- title, role, or organization making the assertion
- date of assertion

Recommended internal documentation (Informative):

- list of steps that have been taken
- list of use cases used

Assertion

[Title, role, or organization] asserts that:

- We have a policy and process to review — and have reviewed — the data set, results, and/or algorithm in order to minimize the possibility that algorithms are disadvantageous for people with disabilities.

Information that needs to be included publicly:

- title, role, or organization making the assertion
- date of assertion
- disabilities considered
- what was reviewed (data set, results, or algorithm itself)
- review scope

Recommended internal documentation (Informative):

- results
- copy of any process and policy
- copy of usability testing, if conducted
- steps taken to resolve the issues found

Users are not disadvantaged or harmed by algorithms.

Assertion

[Title, role, or organization] asserts that:

- Content author(s) train AI models using representative and unbiased disability-related information that is proportional to the general population.

Assertion

[Title, role, or organization] asserts that:

- Content author(s) conduct usability testing and ethics reviews to minimize the possibility that algorithms disadvantage people with disabilities.

Users have help available.

Supplemental requirement

Help is labeled consistently and is available in a consistent location relative to other content.

**Applies when** human contact information, a human contact mechanism, a self-help option, or a fully automated contact mechanism is available.

Supplemental requirement

Context-sensitive help is available.

Supplemental requirement

Information explaining why a visible interactive element is disabled is available and, if the user can take action(s) to enable the element, those action(s) are described.

Core requirement

Instructions and help do not rely on sensory characteristics.

Assertion

[Title, role, or organization] asserts that:

- We have conducted a review to identify when users need to make substantial decisions about money, privacy, or well-being. In these situations, additional support was provided, such as:
- a clear layout of options advantages and disadvantages
- aids for comprehension such as icons and graphics
- reduced distractions


Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of when the policy was implemented
- date of assertion (if different from the date of the conformance claim)

Recommended internal documentation (Informative):

- results of review
- documentation of decisions and changes made as a result

Assertion

[Title, role, or organization] asserts that:

- Help and training was added based on usability testing with people with cognitive and mental health disabilities to identify gaps.

Information that needs to be included publicly:

- title, role, or organization making the assertion (if different from the conformance claim)
- date of when the usability testing was conducted
- date of assertion (if different from the date of the conformance claim)

Recommended internal documentation (Informative):

- usability findings
- solutions added

Users can provide feedback to content author(s).

Supplemental requirement

A mechanism is available to provide feedback to authors.

Users can control content settings from their user agents including assistive technology.

Core requirement

Content can be controlled using assistive and adaptive technology.

Core requirement

Content responds to users’ platform and user agent accessibility-related settings.

Note

Accessibility-related user settings include font size, icon size, color scheme, magnification, and motion.

Core requirement

Assistive technologies can access content and interactions when using mechanisms that convey alternative points of regard or focus.

Supplemental requirement

The timing or positioning of notifications can be changed, suppressed, or saved.

**Applies when** notifications or other interruptions are present.

**Except when** the notification involves an emergency or is essential.

Users can control text presentation.

Editor's note

Requirements and assertions for this guideline do not appear here because they have not yet progressed beyond exploratory. See the Editor's Draft for the complete list of potential requirements and assertions.

Users can adjust the size and orientation of the viewport, adjust text size of content, or zoom content without loss of legibility or functionality.

Core requirement

If the platform has a default orientation, content supports that orientation. If the platform does not have a default orientation, content supports both portrait and landscape orientations.

**Except when**

- Content is aligned with the physical world.
- The orientation is essential.

Note 1

For extended reality, the platform default orientation aligns with the real world orientation.

Note 2

Content does not have to re-layout or change aspect ratio in a different orientation, it just needs to display in the device orientation.

Supplemental requirement

Supplemental requirement

Blocks of text are legible at 320 CSS pixels in the orientation of text, without the need to scroll in the orientation of text.

**Except when** the meaning of text relies on a two-dimensional structure.

Editor's note

Other languages may have other rules around line breaking: https://r12a.github.io/scripts/script-features/index.html

Supplemental requirement

All content fits within 320 CSS pixels in the default orientation of text without requiring scrolling in more than one direction. Sections of content within the page/view that scroll in a different direction to the page/view fit within 320 CSS pixels of the page-scrolling direction.

**Except when**

- 2D relationships (for example, tables or electronic program guides)
- canvases of presentational content (for example, slides)
- multiple palettes or panels that act on content (for example, Photoshop or an IDE)

Editor's note

All block-level elements fit within a 320px inline-size without requiring scrolling in more than one direction.

Users can control media and media alternatives.

Core requirement

A mechanism is available to pause, stop, and adjust the volume independently of the overall system volume level, of any automatically playing audio in a page/view.

**Applies when** notifications or other interruptions are present.

Note

Mechanisms include controls on each instance of content, or a single app-wide control that disables audio, for example: app-wide earcons.

Supplemental requirement

Alternatives for media can be searched and queried.

Supplemental requirement

Closed captions and audio descriptions can be turned on and off.

Supplemental requirement

Audio or video that lasts five minutes or longer can be navigated by chapters.

**Except when** the media is a piece of music that the composer has not divided into movements.

Editor's note

Research is needed to determine the length of time that triggers the chapter requirement and whether this threshold varies for different languages. If you are aware of research in this area, please email public-agwg-comments@w3.org.

Users know when content changes.

Core requirement

Meaningful changes in visual content are conveyed programmatically.

**Applies when**

- The changes appear before the user’s current position in reader order.
- The changes appear earlier in the process.
- Notifications, status messages, or error messages appear.
- The amount of content changes.
- The change affects the content’s meaning.
- The audience changes.

**Except when** changes are continuous, without pause.

Core requirement

When the focus changes on-focus or automatically, the user is notified visually and programmatically.

Core requirement

When content triggers a device change or an automatic user agent change, the user is notified before the change occurs.

*This section (with its subsections) provides requirements which must be followed to conform to the specification, meaning it is normative.*

As well as sections marked as non-normative, all authoring guidelines, diagrams, examples, and notes in this specification are non-normative. Everything else in this specification is normative.

The key words *MAY*, *MUST*, and *SHOULD* in this document
are to be interpreted as described in
BCP 14
[RFC2119] [RFC8174]
when, and only when, they appear in all
capitals, as shown here.

Conformance

*This summary is non-normative.*

You might want to make a claim that your content or digital product meets the WCAG 3 guidelines. When it meets the guidelines, you can make a "conformance claim".

To make a formal conformance claim, you *MUST* apply the guidelines to a clearly defined part of your content. Conformance claims are not required. Your content can conform to WCAG 3, even if you do not want to make a claim.

WCAG 3 has two types of content:

**Normative:**Rules you*MUST*follow to meet the guidelines.**Informative:**Information that helps you understand or apply those rules — this is also called non-normative.

WCAG 3 uses three kinds of provisions:

**Core requirements:**The main things you*MUST*do.**Supplemental requirements:**Additional things that you can do to make things more accessible.**Assertions:**Statements saying that you have done something to improve the accessibility of your content or product.

In addition, WCAG 3 provides recommended practices. Recommended practices provide important guidance that often save time and improve accessibility. They might not always apply in every situation. Recommended practices are not necessary to conform to WCAG 3.

The methods you use to satisfy WCAG 3 *MUST* be accessibility supported. This means a method only counts toward conformance if browsers and assistive technologies (AT) in general use support it. WCAG 3 uses accessibility support sets to identify which browsers and AT are used to evaluate methods. The default accessibility support set in WCAG 3 is for web methods. The accessibility support set *MUST* be included in conformance claims.

When evaluating accessibility, WCAG 3 applies to a clearly defined part of your content — such as specific pages/views, or processes — so you can scope your claim to exactly what was tested.

Each core requirement, supplemental requirement, and assertion is linked to different functional limitations. These cover a broad range of disabilities and help explain who benefits from the work to meet them.

End of summary for Conformance


This section defines the requirements for conformance to WCAG 3 and explains how to make an optional conformance claim. It also explains what it means to be accessibility supported, since only accessibility supported ways of using technologies can be relied on for conformance.

Editor's note

Conformance defines how to meet the standard. Conformance with a standard is not the same as compliance with legal requirements. Historically, conformance, reporting, and compliance have often been confused. In WCAG 3, we are setting out to provide clear guidance in each of these areas in a manner that is appropriate for W3C.

To this end, the AG Working Group will produce the following as part of the WCAG 3 effort:

- a normative, narrowly defined conformance model describing how to conform with WCAG 3,
- informative guidance for reporting and testing progress toward and beyond conformance, and
- informative advice for policymakers on how they could use WCAG 3 when writing policy.

This approach provides flexibility so the working group can suggest ways to use WCAG to better track progress toward and beyond conformance, and encourage adoption of accessibility practices.

The provisions of WCAG 3 are normative and define requirements that impact conformance claims. Introductory material, appendices, sections marked as "non-normative", diagrams, examples, and notes are informative (non-normative). Non-normative material provides advisory information to help interpret the guidelines but does not create requirements that impact a conformance claim.

WCAG 3 consists of three types of provisions.

**Core requirements** — requirements that *MUST* be met to conform. These include requirements that ensure:

- content is detectable by user agents and assistive technologies (AT),
- content can be conveyed to multiple senses and can be operated by multiple input methods,
- content does not cause direct and immediate physical harm, and
- necessary support is available, such as captions, text alternatives, and expanded forms of abbreviations.

**Supplemental requirements** — requirements that build on the core set, not required for conformance. These include:

- requirements that improve the accessibility of content beyond core requirements,
- a stricter form of a comparable core requirement, and
- requirements that are disproportionately burdensome to implement.

**Assertions** — documented statements that can be made about specific accessibility practices an organization follows to improve the accessibility of the content or product.

In addition to requirements and assertions, WCAG 3 includes Recommended practices. A recommended practice can take the form of a provision or a method. It provides guidance for improving accessibility or making implementation more effective, but might not always apply in every situation.

Recommended practices are integrated with requirements, assertions and methods and are clearly marked as recommended practices.

Recommended practices are informative and do not need to be satisfied to conform.

Editor's note

This update to WCAG 3 moves the concept of leveling from conformance to reporting. To keep this clear, we refer to "reporting tiers" to distinguish them from previous "conformance levels". Approaches to reporting progress towards conformance and achievements beyond conformance are explored in Section 4.

For a specified conformance scope to conform to WCAG 3, all core requirements *MUST* be satisfied.

Many methods, such as those using ARIA to convey semantics or CSS to style content, are only effective when they are supported by the user agents (UAs) and assistive technologies (ATs) of real users.

The UA and AT used by people with disabilities vary by language and region, and might be restricted in closed environments such as behind firewalls or on Self-Service Transaction Machines (SSTM). As a result, it is important to understand which UA and AT support which methods and clearly state which UA and AT are assumed on conformance statements. The concept that methods are supported by users' assistive technologies as well as the accessibility features in browsers and other user agents is referred to as "accessibility supported".

WCAG 3 includes the concept of "accessibility support sets". This is the set of UAs, ATs, and accessibility settings that the AG Working Group tests when determining methods that support a requirement.

WCAG 3 uses two accessibility support sets:

**Default accessibility support set**— a set of common browsers, assistive technologies, and accessibility supported settings that support English content. The default accessibility support set supports web methods. Additional sets might be created for technologies such as mobile or extended reality (XR).**Alternative accessibility support set**— people, organizations, or regional regulators can also specify an alternative accessibility support set. This is a different set of browsers, assistive technologies, and accessibility settings that support the intended languages, regions and technologies when the default accessibility support set does not provide that support.

Editor's note

While the AG Working Group will strive to ensure that requirements have as broad support as possible, it might not be possible for every requirement to be met on every combination of UA and AT. The working group will only include core requirements in WCAG 3 if they include at least one method that works with the default web accessibility support set at the time of publication.

The accessibility support set *MUST* be included in conformance claims. If working in a closed environment, with non-web technologies, or in a region that relies on UA and AT outside the AGWG default accessibility support set defined in WCAG 3, we also RECOMMEND including the accessibility support set in public accessibility statements. For example, if when claiming conformance for a SSTM that uses a non-standard way to provide text to speech, then the accessibility support set used *SHOULD* be included in the conformance claim and we recommend including it in public statements about the SSTM accessibility.

Editor's note

- The default accessibility support set has not yet been defined.
- Informative documentation will be needed to specify how people can create their own alternative accessibility support set.
- Maintenance of the accessibility support set over time needs additional discussion.
- An exception for long-present bugs in assistive technology and user agents is still under discussion.

A conformance claim is not required in order to conform to WCAG 3. If making a conformance claim, WCAG 3 requires the guidelines be applied to a specified scope. Evaluation is completed and conformance is determined based on one or more of the following scopes.

Conformance claims *MAY* be scoped to a product, site, subsite, application, or other defined set of content or functionality. The conformance scope *MUST* clearly identify the product, page/view, content, functionality, or components that are included in the scope. Where the scope represents only part of a product, site, or page/view, the scope *SHOULD* also identify the boundaries of the evaluation. Within the stated scope, everything that can be tested *MUST* be included. When possible, also describe what is outside of the scope.

WCAG 3 defines several ways to declare a limited scope: pages/views, processes, paths, and components. When using one of these more limited scopes, the scope *MUST* describe its boundaries with a level of specificity appropriate to the scope being defined.

Editor's note

Limited conformance scopes, such as paths and components, are still being defined. These limited scopes will be defined in forthcoming informative documentation along with information about which requirements apply to each limited conformance scope and how to handle inapplicable or untestable requirements.

When claiming conformance for a process, all unique steps in the process *MUST* be represented in the set of pages/views. Pages/views outside of the process *MAY* also be included in the scope.

*This section (with its subsections) provides advice only and does not specify guidelines, meaning it is informative or non-normative.*

Editor's note

In parallel with WCAG 3, the working group will be writing informative guidance on testing and reporting. Part of this documentation is “Progress towards and beyond conformance.” This section uses tags for requirements and assertions to break the provisions into reporting tiers which can be used as steps towards conformance and then beyond conformance. Progress could also be reported as counts or percentages between each tier based on the tags. In separate documents, AG will suggest ways in which policymakers could use these tiers in regulation to encourage conformance and accessibility beyond conformance. We will also recommend ways organizations could use the tiers when comparing and purchasing products. For example, assertions included in tiers beyond conformance could be completed in order to claim a Silver achievement in WCAG. The working group might recommend regulators require organizations of a certain size complete the Silver tier in order to comply with accessibility regulation.

Products or other defined conformance scopes may not fully conform to all requirements for conformance or may exceed conformance requirements. This section presents reporting tiers, not conformance tiers. The third reporting tier equates with conformance to WCAG 3.

Editor's note

The AG Working Group continues to discuss ways to show progress and is exploring tiers. An alternative proposal explores using scoring to show progress toward conformance and then awards of Bronze, Silver and Gold after conformance. We invite public comment on which of these approaches shows the most promise or if a different approach is needed.

Core requirements and assertions will be tagged by type. These types do not affect conformance but rather allow for reporting on tiers that lead up to and then beyond conformance.

Editor's note

The severity of a failure is determined based on the specific circumstances of the failure along with the nature of the requirement itself. The same requirement might therefore result in failures with different severity. Factors that may affect severity include, but are not limited to, the role of the affected element within a page or process, the number of instances, the context, and the nature and importance of the content. Tags are assigned based on the maximum potential severity of the failure.

The AG Working Group is exploring including additional details on reporting using modified severity based on how and where a failure occurs. For example, the impact of missing alternative text is more severe when the image is acting as an interactive element than it is when it is on a static image that is outside the purpose of the page.

Supplemental requirements are not required to conform but are used to show additional achievements in accessibility and allow comparison between products.

**Supplemental requirements**— meeting the requirements improves the user experience for someone with a disability. Not meeting the requirements may make the user experience more tedious, potentially leading to more significant difficulties due to the cumulative nature of many smaller issues.

The following table identifies the WCAG 3 reporting tiers. Each tier is cumulative, building on and including all requirements from the tiers before it.

| Tier | Provisions required |
|---|---|
| 1 — Avoid physical harm | Physical harm and risk requirements are met |
| 2 — Foundational access | …plus barrier requirements |
| 3 — Conformance | …plus friction requirements (all core requirements are met) |
| 4 — Bronze | …plus [TBD number of] supplemental requirements and assertions about content |
| 5 — Silver | …plus [TBD greater number of] supplemental requirements and assertions about content |
| 6 — Gold | …plus [TBD number of] the assertions about the organization |

Editor's note

As a standard, WCAG declares conformance when the core requirements are met. Policymakers have more flexibility in requiring additional tiers in certain situations in order to comply with regulation. Additional information and suggestions on how best to use progress toward conformance will be available in informative documents on testing and reporting as well as recommendations to regulators.

Each requirement and assertion will be tagged with one or more of the functional performance statements below. The statements describe the functional performance of Information and Communications Technology (ICT) enabling people to locate, identify, and operate ICT functions, and to access the information provided, regardless of physical, cognitive, or sensory abilities.

This is not a list of disabilities. Different disabilities might correspond with one or more of the limitations listed below. For example, a visual impairment or an inability to process visual information may require use with limited vision.

Editor's note

Tagging requirements and assertions with functional performance statements allows organizations to prioritize remediation efforts and report status based on functional performance statements. Additional information on how these can be used will be included in informative testing and reporting documentation.

This section is exploratory, the following categories will change.

**Use with very limited or no hearing**— relating to hearing and cognitive processing of auditory information.**Use with limited hearing**— relating to hearing and cognitive processing of auditory information.**Use with very limited or no vision**— relating to sight and cognitive processing of visual information.**Use with limited vision**— relating to sight and cognitive processing of visual information.**Use without perception of color**— relating to color perception, including perception of certain colors or all colors.**Use with very limited or no vocal capability/speech**— relating to voice, including stuttering, volume, or articulation.**Use with limited vocal capability/speech**— relating to voice, including stuttering, volume or articulation.**Use with very limited or no manipulation or strength**— relating to grip, fine motor control, multidimensional body movement, range of motion, or involuntary movements.**Use with limited manipulation or strength**— relating to grip, fine motor control, multidimensional body movement, range of motion, or involuntary movements.**Use with limited focus**— relating to concentration, multitasking, task switching, distractibility, and focus over time.**Use with limited memory**— relating to short-term, long-term, and working memory.**Use with limited language**— relating to the ability to process spoken, written, signed, and image-based language.**Use with limited executive function**— relating to self-regulation, task management, planning, organizing, and social skills.**Use with limited reasoning**— relating to problem solving, abstraction, mathematical intelligence, and recognition.**Use with very limited or no identifying characteristics**— relating to physical and behavioral characteristics used in biometrics such as fingerprints or movement patterns.**Use with hyposensitivity**— relating to low sensitivity to sensory inputs.**Use with hypersensitivity**— relating to high sensitivity to sensory inputs.**Use with intersectional disabilities**— relating to interactions between needs that create new needs. This includes intersectional sensory disabilities such as deafblind individuals.**Other**— This list is not comprehensive. Use this for needs that do not fall elsewhere in the list.

Editor's note

- This list expands on the one currently used in legislation by breaking apart cognitive disability and adding others such as identifying characteristics and intersectional needs. This work is informed by work by the Digital Accessibility Framework.
- An alternative breakdown could be used based on FAST.

*This section (with its subsections) provides requirements which must be followed to conform to the specification, meaning it is normative.*

Note

Many of the terms defined here have common meanings. When terms appear with a link to the definition, the meaning is as formally defined here. When terms appear without a link to the definition, their meaning is not explicitly related to the formal definition here. These definitions are in progress and may evolve as the document evolves.

Editor's note

This glossary includes terms used by content that has reached a maturity level of Developing or higher. The definitions themselves include a maturity level and may mature at a different pace than the content that refers to them. The AG Working Group will work with other task forces and groups to harmonize terminology across documents as much as is possible.

- abbreviationDeveloping
shortened form of a word, phrase, or name where the abbreviation has not become part of the language

Note 1This includes initialisms, acronyms, and numeronyms.

**initialisms**are shortened forms of a name or phrase made from the initial letters of words or syllables contained in that name or phrase. These are not defined in all languages.**acronyms**are abbreviated forms made from the initial letters or parts of other words (in a name or phrase) which may be pronounced as a word.**numeronyms**are shortened forms of a word that use the first and last letters, with a number in between showing the number of letters left out.

Note 2Some companies have adopted what used to be an initialism as their company name. In these cases, the new name of the company is the letters (for example, Ecma) and the word is no longer considered an abbreviation.

- accessibility support setDeveloping
group of user agents and assistive technologies you test with

Editor's noteThe AGWG is considering defining a default set of user agents and assistive technologies that they use when validating guidelines.

Accessibility support sets may vary based on language, region, or situation.

If you are not using the default accessibility set, the conformance report should indicate what set is being used.

- accessibility supportedDeveloping
available and working in the user agents and assistive technology in the accessibility support set

Editor's noteThe working group intended to include a default accessibility support set. See Default accessibility support set #277.

- actively availableDeveloping
available for the user to perceive and use

NoteOn the web, “actively available” is content that is not inert (see explanation of inert in HTML).

- ASCII artExploratory
picture created by a spatial arrangement of characters or glyphs (typically from the 95 printable characters defined by ASCII)

- assertionDeveloping
formal claim of fact, attributed to a person or organization, regarding procedures practiced in the development and maintenance of the content or conformance scope to improve accessibility

- assistive technologyDeveloping
hardware and/or software that acts as a user agent, or along with a mainstream user agent, to provide functionality to meet the requirements of users with disabilities that go beyond those offered by mainstream user agents

Note 1Functionality provided by assistive technology includes:

- alternative presentations, for example, synthesized speech or magnified content
- alternative input methods, for example, voice
- additional navigation or orientation mechanisms
- content transformations, for example, to make tables more accessible

Note 2Assistive technologies often communicate data and messages with mainstream user agents by using and monitoring APIs.

Note 3The distinction between mainstream user agents and assistive technologies is not absolute. Many mainstream user agents provide some features to assist individuals with disabilities. The basic difference is that mainstream user agents target broad and diverse audiences that usually include people with and without disabilities. Assistive technologies target narrowly defined populations of users with specific disabilities. The assistance provided by an assistive technology is more specific and appropriate to the needs of its target users. The mainstream user agent may provide important functionality to assistive technologies like retrieving web content from program objects or parsing markup into identifiable bundles.

- audioDeveloping
live or recorded sound signal

- audio descriptionDeveloping
narration added to the soundtrack to describe important visual details that cannot be understood from the main soundtrack alone

NoteFor audiovisual media, audio description provides information about actions, characters, scene changes, on-screen text, and other visual content.

Audio description is also sometimes called “video description”, “described video”, “visual description”, or “descriptive narration”.

In standard audio description, narration is added during existing pauses in dialogue. See also extended audio description.

If all important visual information is already provided in the main audio track, no additional audio description track is necessary.

- automated evaluationDeveloping
evaluation conducted using software tools, typically evaluating code-level features and applying heuristics for other tests

NoteAutomated testing is contrasted with other types of testing that involve human judgement or experience. Semi-automated evaluation allows machines to guide humans to areas that need inspection. The emerging field of testing conducted via machine learning is not included in this definition.

- biometricDeveloping
behavioral or biological characteristics

Noteexamples include but are not limited to voice, iris, appearance, fingerprint, face shape, or body movement

- blinkingDeveloping
switching back and forth between two visual states in a way that is meant to draw attention

NoteSee also flash. It is possible for something to be large enough and blink brightly enough at the right frequency to be also classified as a flash.

- block of textDeveloping
more than one sentence of text

- captionsDeveloping
synchronized visual and/or text alternative for both the speech and non-speech audio portion of a work of audiovisual content

Note 1Closed captions are equivalents that can be turned on and off with some players and can often be read using assistive technology.

Note 2Open captions are any captions that cannot be turned off in the player. For example, if the captions are visual equivalent images of text embedded in video.

Note 3Audio descriptions can be, but do not need to be, captioned since they are descriptions of information that is already presented visually.

Note 4In some countries, captions are called subtitles. The term ‘subtitles’ is often also used to refer to captions that present a translated version of the audio content.

- clear languageExploratory
writing in a simple, direct way

NoteClear language avoids unnecessary complexity and helps make content accessible to everyone, including people with cognitive disabilities, limited reading skills, and limited language proficiency.

- cognitive function testDeveloping
task that requires the user to remember, manipulate, or transcribe information

NoteExamples include, but are not limited to:

- memorization, such as remembering a username, password, set of characters, images, or patterns; the common identifiers name, email, and phone number are not considered cognitive function tests as they are personal to the user and consistent across websites
- transcription, such as typing in characters
- use of correct spelling
- performance of calculations
- solving of puzzles

- color contrastDeveloping
relationship of hue, saturation, and lightness values between two colors

- common keyboard navigation techniqueDeveloping
keyboard navigation technique that is the same across most or all applications and platforms and can therefore be relied upon by users who need to navigate by keyboard alone

NoteA sufficient listing of common keyboard navigation techniques for use by authors can be found in the Standard Keyboard Navigation & Operation Keys and Techniques

- complex numerical informationExploratory
numbers, statistics, or quantitative data that require interpretation, comparison, or multiple steps to understand.

NoteThis includes mental calculation, proportional reasoning, or comparison against an unstated whole.

- complex pointer inputDeveloping
any pointer input other than a simple pointer input

- componentDeveloping
grouping of elements for a distinct function

- conformanceDeveloping
satisfying all the requirements of the guidelines

NoteConformance is an important part of following the guidelines even when not making a formal Conformance Claim

See the Conformance section for more information.

- conformance scopeDeveloping
A product, set of Pages/Views, content, functionality, or components selected to be part of a conformance claim. Where a View or Page is part of a Process, all the Views or Pages in the process must be included.

NoteHow a person or organization selects the set is not defined in WCAG3. There may be informative guidance on selecting a suitable set in future (similar to WCAG-EM), but regional laws or regulations may provide a methodology.

- contentDeveloping
information, sensory experience and interactions conveyed

- content authorExploratory
person or persons responsible for the content presented, including word choice, formatting, images, video, audio, and other elements

- context-sensitive helpDeveloping
help text that provides information related to the function currently being performed

- contrast ratio testExploratory
meeting a sufficient level of contrast between two colors using the relationship of hue, saturation, and lightness values

Editor's noteThe contrast algorithm used in WCAG 3 is yet to be determined.

- conversational supportExploratory
support that is provided in the form of interactive, bi-directional, context-sensitive conversations

- css pixelDeveloping
visual angle of about 0.0213 degrees

NoteA CSS pixel is the canonical unit of measure for all lengths and measurements in CSS. This unit is density-independent, and distinct from actual hardware pixels present in a display. User agents and operating systems should ensure that a CSS pixel is set as closely as possible to the CSS Values and Units Module Level 3 reference pixel [css3-values], which takes into account the physical dimensions of the display and the assumed viewing distance (factors that cannot be determined by content authors).

- custom keyboard commandDeveloping
a keyboard command provided by a content author that is not a standard platform keyboard command

- decorativeDeveloping
serving only an aesthetic purpose, providing no information, and having no functionality

NoteText is only purely decorative if the words can be rearranged or substituted without changing their purpose.

- default orientationExploratory
the orientation of view that is preferred or enforced by the platform

- default visual presentationExploratory
formatting of content defined by the author without any modifications or customizations by the end user

- deprecateDeveloping
declare something outdated and in the process of being phased out, usually in favor of a specified replacement

NoteDeprecated documents are no longer recommended for use and may cease to exist in the future.

- descriptive transcriptDeveloping
A text-based document where the chronological sequence of audio and video information is matched in the text to the sequence of the original media object, combining dialogue and sound tracking with descriptions of meaningful sound and visual actions, information, expressions, and settings.

NoteThis format integrates both auditory and visual descriptions into a single text stream, serving as an accessibility solution for users who cannot access either track, specifically including individuals who are Deafblind.

- dialogue transcriptDeveloping
A text-based alternative for time-based media that provides a readable sequence of spoken dialogue.

- down eventDeveloping
platform event that occurs when the trigger stimulus of a pointer is depressed

NoteThe down event may have different names on different platforms, such as “touchstart” or “mousedown”.

- essential to outcomeDeveloping
always necessary to achieve the same result

NoteIf something is essential to the outcome then: If it were removed, the information or functionality of the content would be fundamentally changed, and the information and functionality cannot be achieved in another way that would conform

- evaluationDeveloping
process of examining content for conformance to these guidelines

NoteDifferent approaches to evaluation include automated evaluation, semi-automated evaluation, human evaluation, and usability testing.

- extended audio descriptionDeveloping
audio description that is added to audiovisual media by pausing the video to allow for additional time to fit in the audio description

NoteThis technique is only used when the sense of the video would be lost without the additional audio description and the pauses between dialogue or narration are too short.

- figure captionDeveloping
title, brief explanation, or comment that accompanies a work of visual media and is always visible on the page

- flashDeveloping
a pair of opposing changes in relative luminance that can cause seizures in some people if it is large enough and in the right frequency range

Note 1See general flash and red flash thresholds for information about types of flash that are not allowed.

Note 2See also blinking.

- focus indicatorDeveloping
pixels that are changed to visually indicate when a user interface component is in a focused state

- functional needDeveloping
statement that describes a specific gap in one’s ability, or a specific mismatch between ability and the designed environment or context

- general flash and red flash thresholdsDeveloping
a flash or rapidly-changing image sequence is below the threshold (that is, content

**passes**) if any of the following are true:- There are no more than three
**general flashes**and / or no more than three**red flashes**within any one-second period; or - The combined area of flashes occurring concurrently occupies no more than a total of .006 steradians within any 10 degree visual field on the screen (25% of any 10 degree visual field on the screen) at typical viewing distance.

where:

- A
**general flash**is defined as a pair of opposing changes in relative luminance of 10% or more of the maximum relative luminance (1.0) where the relative luminance of the darker image is below 0.80; “a pair of opposing changes” is an increase followed by a decrease, or a decrease followed by an increase. - A
**red flash**is defined as any pair of opposing transitions involving a saturated red.

*Exception:*Flashing that is a fine, balanced, pattern such as white noise or an alternating checkerboard pattern with “squares” smaller than 0.1 degree (of visual field at typical viewing distance) on a side does not violate the thresholds.Note 1For general software or web content, using a 341 x 256 pixel rectangle anywhere on the displayed screen area when the content is viewed at 1024 x 768 pixels will provide a good estimate of a 10 degree visual field for standard screen sizes and viewing distances (for example, a 15-17 inch screen at 22-26 inches). This resolution of 75 - 85 ppi is known to be lower, and thus more conservative than the nominal CSS pixel resolution of 96 ppi in CSS specifications. Higher resolution displays showing the same rendering of the content yield smaller and safer images so it is lower resolutions that are used to define the thresholds.

Note 2A transition is the change in relative luminance (or relative luminance/color for red flashing) between adjacent peaks and valleys in a plot of relative luminance (or relative luminance/color for red flashing) measurement against time. A flash consists of two opposing transitions.

Note 3The new working definition in the field for

**“pair of opposing transitions involving a saturated red”**(from WCAG 2.2) is a pair of opposing transitions where, one transition is either to or from a state with a value R/(R + G + B) that is greater than or equal to 0.8, and the difference between states is more than 0.2 (unitless) in the CIE 1976 UCS chromaticity diagram. [ISO_9241-391]Note 4Tools are available that will carry out analysis from video screen capture. However, no tool is necessary to evaluate for this condition if flashing is less than or equal to 3 flashes in any one second. Content automatically passes (see #1 and #2 above).

- There are no more than three
- gestureDeveloping
motion made by the body or a body part used to communicate to technology

- guidelineDeveloping
high-level, plain-language outcome statements used to organize requirements

NoteGuidelines provide high-level, plain-language outcome statements for managers, policymakers, individuals who are new to accessibility, and other individuals who need to understand the concepts but not dive into the technical details. They provide an easy-to-understand way of organizing and presenting the requirements so that non-experts can learn about and understand the concepts.

Each guideline includes a unique, descriptive name along with a high-level plain-language summary. Guidelines address functional needs on specific topics, such as contrast, forms, readability, and more.

Guidelines group related requirements and are technology-independent.

- high-frequency corpusDeveloping
large collections of text (corpora) used in linguistics to identify and analyze words and phrases that appear most often in a language

- human evaluationDeveloping
evaluation conducted by a human, typically to apply human judgement to tests that cannot be fully automatically evaluated

NoteHuman evaluation is contrasted with automated evaluation which is done entirely by machine, though it includes semi-automated evaluation which allows machines to guide humans to areas that need inspection. Human evaluation involves inspection of content features, in contrast with usability testing which directly tests the experience of users with content.

- human languageExploratory
language that is spoken, written, or signed (through visual or tactile means) to communicate with humans

- imagePlaceholder
- Editor's note
To be defined.

- image rolePlaceholder
- Editor's note
To be defined.

- image typePlaceholder
- Editor's note
To be defined.

- infinite scrollingPlaceholder
- Editor's note
To be defined.

- informativeDeveloping
content provided for information purposes and not required for conformance. Also referred to as non-normative

- interactive elementDeveloping
element that responds to user input and has a distinct programmatically determinable name

NoteIn contrast to non-interactive elements. For example, headings or paragraphs.

- interface sound effectDeveloping
a sound that accompanies activation of an interactive element or a notification of a change

- itemsDeveloping
smallest testable unit for testing scope

- keyboard focusDeveloping
point in the content where any keyboard actions would take effect

- keyboard interfaceDeveloping
API (Application Programming Interface) where software gets “keystrokes” from

Note“Keystrokes” that are passed to the software from the “keyboard interface” may come from a wide variety of sources including but not limited to a scanning program, sip-and-puff morse code software, speech recognition software, as well as other keyboard substitutes or special keyboards.

- labelDeveloping
text or other component with a text alternative that is presented to a user to identify a component within web content

Note 1A label is presented to all users whereas the name may be hidden and only exposed by assistive technology. In many (but not all) cases the name and the label are the same.

Note 2The term label is not limited to the label element in HTML.

- legal informationExploratory
content that must be provided to meet statutory or regulatory requirements, or that provides legal protection such as terms and conditions

- long-form text contentExploratory
written material made up of multiple blocks of text, along with structural elements such as headings and lists, that work together to explain, inform, or convey a narrative

NoteLong-form text content is meant to be read as a continuous piece of text, such as an article, report, essay, or guide, rather than as separate or standalone items like product listings on a shopping page.

- meaningful blocks of contentExploratory
Group of related content that represents a distinct topic or function, intended to be perceived as a single unit and capable of being programmatically identified and labeled.

NoteThese blocks are required to be programmatically determinable so that assistive technologies can identify the boundaries and purpose of the information.

- mechanismDeveloping
process or technique for achieving a result

Note 1The mechanism may be explicitly provided in the content, or may be relied upon to be provided by either the platform or by user agents, including assistive technologies.

Note 2The mechanism needs to meet all requirements for the conformance level claimed.

- media alternativeDeveloping
alternative formats, usually text, for audio, video, and audio-video content including captions, audio descriptions, and descriptive transcripts

- methodDeveloping
detailed information, either technology-specific or technology-agnostic, on ways to satisfy the requirement

- minimum bounding boxDeveloping
the smallest enclosing rectangle aligned to the horizontal axis within which all the points of a shape lie

NoteFor components which wrap onto multiple lines as part of a sentence or block of text, such as hypertext links, the bounding box is based on how the component would appear on a single line.

- nested clauseDeveloping
clause that is embedded inside another clause and neither clause can stand alone as a sentence

NoteNested clauses use groups of words that are sometimes called dependent clauses or subordinate clauses.

- non-interactive elementDeveloping
element that does not respond to user input and does not include sub-parts

Note 1If a paragraph included a link, the text either side of the link would be considered a static element, but not the paragraph as a whole.

Note 2Letters within text do not constitute a “smaller part”.

- non-literal languageDeveloping
words or phrases used in a way that are beyond their standard or dictionary meaning to express deeper, more complex ideas

NoteThis is also called figurative language.

To understand the content, users have to interpret the implied meaning behind the words, rather than just their literal or direct meaning.

- non-text contentExploratory
any content that is not a sequence of characters that can be programmatically determinable or where the sequence is not expressing something in human language

NoteThis includes ASCII art (which is a pattern of characters), emoticons, leetspeak (which uses character substitution), and images representing text

- normativeDeveloping
content whose instructions are required for conformance

- pageDeveloping
non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together

NoteWhere a URI is available and represents a unique set of content, that would be the preferred conformance unit.

- Path-based gestureDeveloping
gesture that depends on the path of the pointer input and not just its endpoints

NotePath-based gesture includes both time dependent and non-time dependent path-based gestures.

- platformDeveloping
software, or collection of layers of software, that lies below the subject software and provides services to the subject software and that allows the subject software to be isolated from the hardware, drivers, and other software below

Note 1Platform software both makes it easier for subject software to run on different hardware, and provides the subject software with many services (for example, functions, utilities, libraries) that make the subject software easier to write, keep updated, and work more uniformly with other subject software.

Note 2A particular software component might play the role of a platform in some situations and a client in others. For example a browser is a platform for the content of the page but it also relies on the operating system below it.

Note 3The platform is the context in which the conformance scope exists.

- point of regardDeveloping
position in rendered content that the user is presumed to be viewing, of which the dimensions can vary

NoteThe point of regard is almost always within the viewport, but it can exceed the spatial or temporal dimensions of the viewport. See rendered content for more information about viewport dimensions.

The point of regard can also refer to a particular moment in time for content that changes over time. For example, an audio-only presentation.

User agents can determine the point of regard in a number of ways, including based on viewport position in content, keyboard focus, and selection.

- pointerDeveloping
a hardware-agnostic representation of input devices that can target a specific coordinate (or set of coordinates) on a screen, such as a mouse, pen, or touch contact

- presentationDeveloping
rendering of the content in a form to be perceived by users

- private and sensitive informationExploratory
private and sensitive information

- processDeveloping
series of views or pages associated with user actions, where actions required to complete an activity are performed, often in a certain order, regardless of the technologies used or whether it spans different sites or domains

- programmatically determinableDeveloping
meaning of the content and all its important attributes can be determined by software functionality that is accessibility supported

- pseudo-motionExploratory
static content on the page that gives the user the perception or feeling of motion

- purely decorativeDeveloping
non-text content that serves only an aesthetic purpose, provides no information, and has no functionality, such that it can be ignored by assistive technology without any loss of meaning or context

- relationship of meaningExploratory
Logical associations between elements that convey meaning and are necessary to understand the content

- relative luminanceDeveloping
the relative brightness of any point in a colorspace, normalized to 0 for darkest black and 1 for lightest white

Note 1For the sRGB colorspace, the relative luminance of a color is defined as L = 0.2126 *

**R**+ 0.7152 ***G**+ 0.0722 ***B**where**R**,**G**and**B**are defined as:- if RsRGB <= 0.04045 then
**R**= RsRGB/12.92 else**R**= ((RsRGB+0.055)/1.055) ^ 2.4 - if GsRGB <= 0.04045 then
**G**= GsRGB/12.92 else**G**= ((GsRGB+0.055)/1.055) ^ 2.4 - if BsRGB <= 0.04045 then
**B**= BsRGB/12.92 else**B**= ((BsRGB+0.055)/1.055) ^ 2.4

and RsRGB, GsRGB, and BsRGB are defined as:

- RsRGB = R8bit/255
- GsRGB = G8bit/255
- BsRGB = B8bit/255

The ”^” character is the exponentiation operator. (Formula taken from [SRGB].)

Note 2Before May 2021 the value of 0.04045 in the definition was different (0.03928). It was taken from an older version of the specification and has been updated. It has no practical effect on the calculations in the context of these guidelines.

Note 3Almost all systems used today to view web content assume sRGB encoding. Unless it is known that another color space will be used to process and display the content, authors should evaluate using sRGB colorspace.

Note 4If dithering occurs after delivery, then the source color value is used. For colors that are dithered at the source, the average values of the colors that are dithered should be used (average R, average G, and average B).

Note 5Tools are available that automatically do the calculations when testing contrast and flash.

Editor's noteWCAG 2.2 includes a separate page giving the relative luminance definition using MathML to display the formulas. This will need to be addressed for inclusion in WCAG 3.

- if RsRGB <= 0.04045 then
- rendered contentPlaceholder
- Editor's note
To be defined.

- requirementDeveloping
result of practices that reduce or eliminate barriers that people with disabilities experience

- sectionDeveloping
self-contained portion of content that deals with one or more related topics or thoughts

NoteA section may consist of one or more paragraphs and include graphics, tables, lists and sub-sections.

- semi-automated evaluationDeveloping
evaluation conducted using machines to guide humans to areas that need inspection

NoteSemi-automated evaluation involves components of automated evaluation and human evaluation.

- sign language interpretationDeveloping
translation of one language, generally a spoken language, into a sign language

- simple pointer inputDeveloping
single pointer input event that involves only a single ‘click’ event or a down-up pair of events with no pointer movement required between, and no outcome difference based on length of time between down and up events.

- single pointer inputDeveloping
input modality that only targets a single point on the page/view at a time – such as a mouse, single finger on a touch screen, or stylus

Note 1Single pointer interactions include clicks, double clicks, taps, dragging motions, and single-finger swipe gestures. In contrast, multipoint interactions involve the use of two or more pointers at the same time, such as two-finger interactions on a touchscreen, or the simultaneous use of a mouse and stylus.

Note 2Single pointer input is in contrast to multipoint input such as two, three or more fingers or pointers touching the surface, or gesturing in the air, at the same time.

Note 3Activation is usually by click or tap but can also be by programmatic simulation of a click or tap or other similar simple activation.

- spatial audioDeveloping
sounds that vary in volume and source location to create the illusion of different origin points

- standard platform keyboard commandsDeveloping
keyboard commands that are the same across most or all platforms and are relied upon by users who need to navigate by keyboard alone

NoteA sufficient listing of common keyboard navigation techniques for use by authors can be found in Standard Keyboard Navigation & Operation Keys and Techniques.

- starting pointDeveloping
the home page of a website or a set of web pages in a website

- stateDeveloping
dynamic property expressing characteristics of a user interface component that may change in response to user action or automated processes

NoteStates represent data associated with the component or user interaction possibilities. They do not affect the nature of the component. Examples include focus, hover, select, press, check, visited/unvisited, and expand/collapse.

- structural componentExploratory
a component that provides the same organizational or navigational purpose across multiple pages/views pages/views

- supportPlaceholder
- Editor's note
To be defined.

- synchronized mediaDeveloping
audio or video synchronized with another format for presenting information and/or with time-based interactive components, unless the media is a media alternative for text that is clearly labeled as such

- task flowDeveloping
testing scope that includes a series views that support a specified user activity

- testDeveloping
mechanism to evaluate implementation of a method

- textDeveloping
sequence of characters that can be programmatically determined, where the sequence is expressing something in human language

- text alternativeDeveloping
text that is programmatically associated with non-text content or referred to from text that is programmatically associated with non-text content

- text contentDeveloping
text and formatting that, together with the semantic or hierarchical structure provided by markup, communicate the content and meaning

- transcriptExploratory
a text equivalent of the source material

- unnecessary wordsExploratory
extra words or complicated phrases that can be removed or replaced with simpler ones without changing the meaning of the text content

- up eventDeveloping
platform event that occurs when the trigger stimulus of a pointer is released

NoteThe up event may have different names on different platforms, such as “touchend” or “mouseup”.

- usability testingDeveloping
evaluation of the experience of users using a conformance scope or process by observation and feedback

- user agentDeveloping
any software that retrieves and presents web content for users

- user interface componentPlaceholder
- Editor's note
To be defined.

- user needDeveloping
end goal a user has when starting a process through digital means

- user-manipulable textDeveloping
text which the user can adjust

NoteThis could include, but is not limited to, changing:

- line, word, or letter spacing
- color
- line length — being able to control width of block of text
- typographic alignment — justified, flushed right/left, centered
- wrapping
- columns — number of columns in one-dimensional content
- margins
- underlining, italics, bold
- font face, size, width
- capitalization — all caps, small caps, alternating case
- end of line hyphenation
- links

- variation of product or processPlaceholder
- Editor's note
To be defined.

- videoDeveloping
the technology of moving or sequenced pictures or images

NoteVideo can be made up of animated or photographic images, or both.

- viewDeveloping
content that is actively available in a viewport including that which can be scrolled, zoomed, or panned to, and any additional content that is conditionally shown while leaving the rest of the content in the viewport actively available

- viewportDeveloping
object in which the platform presents content

Note 1The author has no control of the viewport and almost always has no idea what is presented in a viewport (for example, what is on screen) because it is provided by the platform. On browsers the hardware platform is isolated from the content.

Note 2Content can be presented through one or more viewports. Viewports include windows, frames, loudspeakers, and virtual magnifying glasses. A viewport may contain another viewport. For example, nested frames. Interface components created by the user agent such as prompts, menus, and alerts are not viewports.

- visual aidsDeveloping
diagrams, photos, illustrations, or a simplified step process to supplement complex ideas, such as processes, workflows, relationships, or chronological information presented in the text content

- visually collocated withDeveloping
in reasonable proximity within the viewport, regardless of magnification or zoom level, to sufficiently associate the error message to the field in error


Editor's note

The content of this document has not matured enough to identify privacy considerations. Reviewers of this draft should consider whether requirements of the conformance model could impact privacy.

Editor's note

The content of this document has not matured enough to identify security considerations. Reviewers of this draft should consider whether requirements of the conformance model could impact security.

This section shows substantive changes made in WCAG 3 since the First Public Working Draft was published in 21 January 2021.

The full commit history to WCAG 3 and commit history to Silver is available.

- 2025-09-04: Published requirements and assertions that have reached developing; removed exploratory content from draft; and updated assertions section of Explainer for WCAG 3.0.
- 2024-12-12: Reorganized exploratory guidelines; added 3 developing guidelines and accessibility supported; added user agent support, updated conformance section, and moved explanatory content to the Explainer for WCAG 3.0
- 2024-03-15: Updated placeholder guidelines with exploratory guidelines.
- 2023-07-24: Changed approach to WCAG 3 based feedback and removed old material that was not consistent with the new approach. Added WCAG 3 Guideline placeholders to indicate maturity level.
- 2021-12-07: Add Project Manager
- 2021-06-08: Moved explanatory information to Explainer for W3C Accessibility Guidelines (WCAG) 3.0

Additional information about participation in the Accessibility Guidelines Working Group (AGWG) can be found on the Working Group home page.

- Adam Page (Invited Expert)
- Alastair Campbell (Gain)
- Alina Vayntrub (Understood.org)
- Andrew Kirkpatrick (Evinced Inc.)
- Anton Steckert (SAP SE)
- Ashlee Fisher (Invited Expert)
- Ashley Firth (Invited Expert)
- Ben Tillyer (University of Oxford)
- Brian Elton (TPGi)
- Bruce Bailey (Invited Expert)
- Bryan Trogdon (Google LLC)
- Charles Hall (Invited Expert)
- Claire Chang (Invited Expert)
- Daniel Bjorge (Deque Systems, Inc.)
- Detlev Fischer (Invited Expert)
- Dirk Ginader (Google LLC)
- Eloisa Guerrero (Invited Expert)
- Erin Evans (Oracle Corporation)
- Filippo Zorzi (UsableNet)
- Francis Storr (Intel Corporation)
- Frankie Wolf (Invited Expert)
- Gez Lemon (TetraLogical Services Ltd)
- Giacomo Petri (UsableNet)
- Glenda Sims (Deque Systems, Inc.)
- Graham Ritchie (Invited Expert)
- Gregg Vanderheiden (Invited Expert)
- Gundula Niemann (SAP SE)
- Heather Bellis (Invited Expert)
- Helen Burge (Invited Expert)
- Hidde de Vries (Logius)
- Jan Jaap de Groot (Abra)
- Janina Sajka (Level Access)
- Jen Goulden (Crawford Technologies)
- Jennifer Delisi (Invited Expert)
- Jeremy Katherman (Deque Systems, Inc.)
- Jeroen Hulscher (Logius)
- John Kirkwood (Invited Expert)
- John Toles (Rhonda Weiss Center for Accessible IDEA Data)
- Jon Avila (Level Access)
- Jory Cunningham (Amazon)
- Julie Rawe (Understood.org)
- Kathy Eng (Invited Expert)
- Ken Franqueiro (W3C)
- Kevin White (W3C)
- Laura Carlson (Invited Expert)
- Len Beasley (CVS Pharmacy, Inc.)
- Lisa Seeman-Kestenbaum (Invited Expert)
- Lori Oakley (Oracle Corporation)
- Makoto Murata (Information Accessibility Institute)
- Makoto Ueki (Invited Expert)
- Mary Jo Mueller (IBM Corporation)
- Matthew King (Invited Expert)
- Monica Gaines (Oracle Corporation)
- Patrick H. Lauke (TetraLogical Services Ltd)
- Poornima Badhan Subramanian (Invited Expert)
- Rachael Bradley Montgomery (Library of Congress)
- Rashmi Katakwar (Invited Expert)
- Sam Hobson (Intopia)
- Scott O’Hara (Microsoft Corporation)
- Shadi Abou-Zahra (Amazon)
- Shawn Thompson (Shared Services Canada)
- Stephanie-Lee Steer (Invited Expert)
- Steve Faulkner (TetraLogical Services Ltd)
- Steven Hoober (Invited Expert)
- Sydney Coleman (Google LLC)
- Tamsin Ewing (W3C)
- Tayef Farrar (CVS Pharmacy, Inc.)
- Theo Hale (Invited Expert)
- Wendy Reid (Invited Expert)
- Wilco Fiers (Deque Systems, Inc.)

Abi James, Abi Roper, Alexandra Yaneva, Alice Boxhall, Alistair Garrison, Amani Ali, Andrew Somers, Andy Heath, Angela Hooker, Aparna Pasi, Atya Ratcliff, Avneesh Singh, Avon Kuo, Azlan Cuttilan, Betsy Furler, Brooks Newton, Carrie Hall, Caryn Pagel, Charles Nevile, Charu Pandhi, Chris Loiselle, Chris McMeeking, Christian Perera, Christy Owens, Chuck Adams, Cybele Sack, Daniel Henderson-Ede, Darryl Lehmann, David Fazio, David MacDonald, David Sloan, David Swallow, Dean Hamack, DJ Chase, E.A. Draffan, Eleanor Loiacono, Eric Hind, Frederick Boland, Garenne Bigby, Greg Lowney, Illai Zeevi, Imelda Llanos, Irfan Mukhtar, Jaeil Song, JaEun Jemma Ku, Jake Abma, Jamie Herrera, Jan McSorley, Jaunita Flessas, Jaunita George, Jeanne Spellman, Jedi Lin, Jeff Kline, Jennifer Chadwick, Jennifer Strickland, Jennison Asuncion, Jill Power, Jim Allan, Joe Cronin, John Foliot, John McNabb, John Northup, John Rochford, Joshue O’Connor, Judy Brewer, Justine Pascalides, Karen Schriver, Katharina Herzog, Kathleen Wahlbin, Katie Haritos-Shea, Katy Brickley, Kelsey Collister, Kim Dirks, Kimberly McGee, Kimberly Patch, Laura Miller, Léonie Watson, Lori Samuels, Lucy Greco, Luis Garcia, Lyn Muldrow, Marc Johlic, Marie Bergeron, Mark Tanner, Mary Ann Jawili, Matt Garrish, Melanie Philipp, Melina Maria Möhnle, Michael Cooper, Michael Crabb, Michael Elledge, Michael Fairchild, Michael Weiss, Michellanne Li, Michelle Lana, Mike Beganyi, Mike Crabb, Mike Gower, Nat Tarnoff, Nicaise Dogbo, Nicholas Trefonides, Nina Krauß, Omar Bonilla, Paul Adam, Peter Korn, Peter McNally, Pietro Cirrincione, Priti Rohra, Radostina (Ina) Tsvetkova, Rain Breaw Michaels, Ralph de Rooij, Rayianna Daniels-Wynn, Rebecca Monteleone, Reinaldo Ferraz, Rick Boardman, Roberto Scano, Roland Buss, Roldon Brown, Ruoxi Ran, Ruth Spina, Ryan Hemphill, Ryan Romaine, Sailesh Panchang, Sarah Horton, Sarah Pulis, Sazzad Mahamud, Scott Hollier, Shannon Urban, Shari Butler, Shawn Henry, Shawn Lauriat, Sheri Byrne-Haber, Shrirang Sahasrabudhe, Shwetank Dixit, Stacey Lumley, Stein Erik Skotkjerra, Stephen Repsher, Steve Kerr, Steve Lee, Sukriti Chadha, Susi Pallero, Suzanne Taylor, sweta wakodkar, Takayuki Watanabe, Tananda Darling, Thomas Logan, Thomas Westin, Tiffany Burtin, Tim Boland, Todd Libby, Todd Marquis Boutin, Venkata Vemuri, Victoria Clark, Wayne Dick, Wendy Chisholm.

These researchers selected a Silver research question, did the research, and graciously allowed us to use the results.

- David Sloan and Sarah Horton, The Paciello Group,
WCAG Success Criteria Usability Study

- Scott Hollier et al, Curtin University,
Internet of Things (IoT) Education: Implications for Students with Disabilities

- Peter McNally, Bentley University,
WCAG Use by UX Professionals

- Dr. Michael Crabb, University of Dundee, Student research papers on Silver topics
- Eleanor Loiacono, Worcester Polytechnic Institute
Web Accessibility Perceptions

(Student project from Worcester Polytechnic Institute)

This publication has been funded in part with U.S. Federal funds from the Health and Human Services, National Institute on Disability, Independent Living, and Rehabilitation Research (NIDILRR), initially under contract number ED-OSE-10-C-0067, then under contract number HHSP23301500054C, and now under HHS75P00120P00168. The content of this publication does not necessarily reflect the views or policies of the U.S. Department of Health and Human Services or the U.S. Department of Education, nor does mention of trade names, commercial products, or organizations imply endorsement by the U.S. Government.

- [iso-639-2023]
- Code for individual languages and language groups. ISO/TC 37/SC 2. ISO. 2023. International Standard. URL: https://www.iso.org/standard/74575.html
- [RFC2119]
- Key words for use in RFCs to Indicate Requirement Levels. S. Bradner. IETF. March 1997. Best Current Practice. URL: https://www.rfc-editor.org/info/rfc2119/
- [RFC8174]
- Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words. B. Leiba. IETF. May 2017. Best Current Practice. URL: https://www.rfc-editor.org/info/rfc8174/

- [ATAG20]
- Authoring Tool Accessibility Guidelines (ATAG) 2.0. Jan Richards; Jeanne F Spellman; Jutta Treviranus. W3C. 24 September 2015. W3C Recommendation. URL: https://www.w3.org/TR/ATAG20/
- [ISO_9241-391]
- Ergonomics of human-system interaction—Part 391: Requirements, analysis and compliance test methods for the reduction of photosensitive seizures. International Standards Organization. URL: https://www.iso.org/standard/56350.html
- [SRGB]
- Multimedia systems and equipment - Colour measurement and management - Part 2-1: Colour management - Default RGB colour space - sRGB. IEC. URL: https://webstore.iec.ch/publication/6169
- [UAAG20]
- User Agent Accessibility Guidelines (UAAG) 2.0. James Allan; Greg Lowney; Kimberly Patch; Jeanne F Spellman. W3C. 15 December 2015. W3C Working Group Note. URL: https://www.w3.org/TR/UAAG20/
- [WCAG22]
- Web Content Accessibility Guidelines (WCAG) 2.2. Michael Cooper; Andrew Kirkpatrick; Alastair Campbell; Rachael Bradley Montgomery; Charles Adams. W3C. 12 December 2024. W3C Recommendation. URL: https://www.w3.org/TR/WCAG22/

**Referenced in:**

**Referenced in:**

- § 2.1.4 Transcripts
- § 2.1.4.1 Transcripts findable
- § 2.1.4.2 Dialogue transcripts available (prerecorded)
- § 2.1.4.3 Dialogue transcripts available (live)
- § 2.1.4.4 Transcripts equivalent (prerecorded)
- § 2.1.4.5 Descriptive transcripts available
- § 2.1.4.7 Speaker language identified in transcripts
- § 2.1.4.8 Sounds identified in transcripts
- § 2.1.5 Captions
- § 2.1.5.2 Captions available (prerecorded)
- § 2.1.5.3 Captions equivalent (prerecorded)
- § 2.1.5.4 Captions available (live)
- § 2.1.5.8 Captions synchronized
- § 2.1.5.10 Direction indicated (immersive)
- § 2.1.5.12 Speaker language identified in captions
- § 2.1.5.13 Sounds identified in captions
- § 2.1.6.1 Audio descriptions available (prerecorded)
- § 2.1.6.3 Audio descriptions synchronized
- § 2.1.6.5 Extended audio descriptions available
- § 2.1.6.10 Speaker language identified in audio descriptions
- § 2.1.6.11 Sounds identified in audio descriptions
- § 2.1.7.1 Sign language available (prerecorded)
- § 2.1.9.2 Accessible audio player selected
- § 2.4.1.1 Keyboard operable
- § 2.12.4.1 Page/view audio adjustable
- § 5. Glossary (2)

**Referenced in:**

- § 2.1.6 Audio descriptions
- § 2.1.6.1 Audio descriptions available (prerecorded)
- § 2.1.6.2 Audio descriptions equivalent (prerecorded)
- § 2.1.6.3 Audio descriptions synchronized
- § 2.1.6.4 Audio descriptions available (live)
- § 2.1.6.7 Audio description language adjustable
- § 2.1.6.8 Audio descriptions controllable
- § 2.1.6.9 Speakers identified in audio descriptions
- § 2.1.6.10 Speaker language identified in audio descriptions
- § 2.1.6.12 Visual information identified in audio descriptions
- § 2.1.6.13 Audio descriptions style guide
- § 2.1.6.14 Audio descriptions usability testing
- § 2.1.6.15 Audio descriptions reviewed by content authors
- § 2.1.7.1 Sign language available (prerecorded)
- § 2.1.9.1 Accessible video player selected
- § 2.1.9.2 Accessible audio player selected
- § 2.12.4.3 Media alternatives controllable
- § 5. Glossary (2) (3)

**Referenced in:**

**Referenced in:**

**Referenced in:**

- § 2.5.1.3 Errors indicated in multiple ways
- § 2.7.2.2 Location within product review (2)
- § 2.7.2.6 Return to start supported (2) (3)
- § 2.7.2.7 Return to start prominent
- § 2.8.1.1 Consistent structural order
- § 2.8.1.2 Consistent navigation order
- § 2.8.1.3 Consistent navigation labels
- § 2.9.2.4 Time limits conveyed
- § 3.2 Conformance requirements
- § 5. Glossary (2) (3)

**Referenced in:**

- § 2.1.3 Non-text alternatives
- § 2.1.4 Transcripts
- § 2.1.4.1 Transcripts findable
- § 2.1.4.2 Dialogue transcripts available (prerecorded)
- § 2.1.4.3 Dialogue transcripts available (live)
- § 2.1.4.5 Descriptive transcripts available
- § 2.1.4.7 Speaker language identified in transcripts
- § 2.1.4.8 Sounds identified in transcripts
- § 2.1.5 Captions
- § 2.1.5.2 Captions available (prerecorded)
- § 2.1.5.4 Captions available (live)
- § 2.1.5.7 Captions unobstructed
- § 2.1.5.8 Captions synchronized
- § 2.1.5.12 Speaker language identified in captions
- § 2.1.5.13 Sounds identified in captions
- § 2.1.6 Audio descriptions
- § 2.1.6.1 Audio descriptions available (prerecorded)
- § 2.1.6.2 Audio descriptions equivalent (prerecorded)
- § 2.1.6.3 Audio descriptions synchronized
- § 2.1.6.4 Audio descriptions available (live)
- § 2.1.6.6 Extended audio descriptions equivalent
- § 2.1.6.10 Speaker language identified in audio descriptions
- § 2.1.6.11 Sounds identified in audio descriptions
- § 2.1.7 Sign language
- § 2.1.8 Single sense
- § 2.2.2.2 Human language detectable
- § 2.3.3 Navigating content
- § 2.3.3.2 Focus retained
- § 2.3.3.3 Focus order meaningful
- § 2.4.1 Keyboard interface input
- § 2.4.1.2 Keyboard accessible
- § 2.4.1.9 Focus movement relevant
- § 2.4.2.1 Navigation keys described
- § 2.4.5.1 Hover or focus content dismissible
- § 2.4.5.2 Hover content persistent
- § 2.4.5.3 Hover or focus content persistent
- § 2.4.5.5 Input method flexible
- § 2.5.1.2 Error suggestions provided
- § 2.5.1.3 Errors indicated in multiple ways
- § 2.6.1 Avoid physical harm
- § 2.6.1.3 No visual motion
- § 2.6.1.4 No visual motion (no exceptions)
- § 2.6.1.5 Trigger warning available
- § 2.7.2 User orientation
- § 2.7.3 Structure
- § 2.7.4.1 Overlay content dismissible
- § 2.9.2 Adequate time
- § 2.11.1.1 Consistent help available
- § 2.12.1 Assistive technology control
- § 2.12.1.1 Assistive technology supported
- § 2.12.1.2 User settings supported
- § 2.12.1.3 Virtual cursor supported
- § 2.12.3 Adjustable viewport
- § 2.12.3.1 Orientation supported (minimum)
- § 2.12.3.2 Orientation supported (enhanced)
- § 2.12.3.4 Layout reflow supported
- § 2.12.5 Content changes
- § 2.12.5.1 Change of content notified
- § 2.12.5.3 Change of user agent notified
- § 3. Conformance
- § 3.2.2 Defined conformance scope (2)
- § 5. Glossary (2) (3) (4) (5) (6) (7) (8) (9) (10) (11) (12) (13)

**Referenced in:**

**Referenced in:**

**Referenced in:**

- § 2.1.1.1 Images detectable (2)
- § 2.1.1.2 Decorative images hidden
- § 2.1.1.3 Image alternatives available
- § 2.1.1.4 Image alternatives equivalent
- § 2.1.4.1 Transcripts findable
- § 2.1.4.8 Sounds identified in transcripts
- § 2.1.5.13 Sounds identified in captions
- § 2.1.6.11 Sounds identified in audio descriptions
- § 2.1.7.1 Sign language available (prerecorded)

**Referenced in:**

**Referenced in:**

**Referenced in:**

**Referenced in:**

- § 2.4.3.1 Pointer activation controllable
- § 2.4.3.3 Consistent pointer cancellation
- § 2.4.3.4 Pointer pressure not relied on
- § 2.4.3.5 Pointer speed not relied on
- § 2.4.4.1 Speech not relied on
- § 2.4.5.4 Path-based gesture not relied on
- § 2.4.5.5 Input method flexible
- § 2.4.5.6 Body movements not relied on
- § 2.6.1.1 No flashing over threshold
- § 2.6.1.3 No visual motion
- § 2.9.2.1 Timeout adjustable
- § 2.9.2.2 No time limits
- § 2.9.4.1 Going back supported
- § 2.12.3.1 Orientation supported (minimum)
- § 2.12.3.2 Orientation supported (enhanced)

**Referenced in:**

**Referenced in:**

**Referenced in:**

**Referenced in:**

**Referenced in:**

**Referenced in:**

**Referenced in:**

**Referenced in:**

**Referenced in:**

- § 2.2.1.3 Text contrast sufficient (minimum)
- § 2.2.1.7 Text color adjustable
- § 2.2.1.10 Text contrast sufficient (enhanced)
- § 2.3.3 Navigating content
- § 2.3.4 Expected behavior
- § 2.3.4.1 Consistent interactions
- § 2.3.4.2 Consistent control location
- § 2.3.5 Control information
- § 2.3.5.1 Interactive element contrast sufficient
- § 2.3.5.3 Changes to elements notified
- § 2.3.5.6 Roles, values, states, properties available
- § 2.4.2.2 No repetitive adjacent interactive elements
- § 2.4.5.1 Hover or focus content dismissible
- § 2.4.5.2 Hover content persistent
- § 2.4.5.3 Hover or focus content persistent
- § 2.4.5.8 Pointer accessible
- § 2.11.1.3 Disabled controls explained
- § 5. Glossary

**Referenced in:**

**Referenced in:**

**Referenced in:**

**Referenced in:**

- § 2.1.5.5 Caption language adjustable
- § 2.1.5.6 Captions controllable
- § 2.1.6.7 Audio description language adjustable
- § 2.1.6.8 Audio descriptions controllable
- § 2.1.7.2 Sign language controllable
- § 2.4.3.1 Pointer activation controllable
- § 2.4.5.1 Hover or focus content dismissible
- § 2.7.4.1 Overlay content dismissible
- § 2.9.2.1 Timeout adjustable
- § 2.11.2.1 Feedback mechanism available
- § 2.12.1.3 Virtual cursor supported
- § 2.12.4.1 Page/view audio adjustable

**Referenced in:**

**Referenced in:**

**Referenced in:**

- § 2.2.1.3 Text contrast sufficient (minimum)
- § 2.2.1.7 Text color adjustable
- § 2.2.1.10 Text contrast sufficient (enhanced)
- § 2.3.4.2 Consistent control location
- § 2.4.1.1 Keyboard operable
- § 2.4.1.4 Custom keys documented
- § 2.4.1.6 Focus placed
- § 2.4.1.7 No keyboard traps
- § 2.4.2.1 Navigation keys described
- § 2.4.2.2 No repetitive adjacent interactive elements
- § 2.4.3.3 Consistent pointer cancellation
- § 2.4.5.1 Hover or focus content dismissible
- § 2.4.5.2 Hover content persistent
- § 2.4.5.3 Hover or focus content persistent
- § 2.7.2.1 Page/view title available
- § 2.7.2.5 Page/view change notified
- § 2.7.2.6 Return to start supported
- § 2.8.1.1 Consistent structural order (2)
- § 2.8.1.2 Consistent navigation order
- § 2.9.2.4 Time limits conveyed
- § 2.12.3.4 Layout reflow supported
- § 2.12.4.1 Page/view audio adjustable
- § 3. Conformance
- § 3.2.2 Defined conformance scope (2) (3) (4)
- § 5. Glossary (2) (3) (4)

**Referenced in:**

**Referenced in:**

- § 2.3.2 Pointer focus appearance
- § 2.3.2.1 Pointer activation indicated (minimum)
- § 2.3.2.2 Pointer activation indicated (enhanced)
- § 2.3.2.4 Default pointer used
- § 2.3.2.5 Pointer focus indicated
- § 2.3.2.6 Pointer visible
- § 2.3.2.7 Enhanced pointer available
- § 2.4.1.1 Keyboard operable
- § 2.4.1.2 Keyboard accessible
- § 2.4.2.3 Keyboard effort comparable
- § 2.4.3 Pointer input
- § 2.4.3.1 Pointer activation controllable
- § 2.4.3.3 Consistent pointer cancellation
- § 2.4.3.4 Pointer pressure not relied on
- § 2.4.3.5 Pointer speed not relied on
- § 2.4.5.1 Hover or focus content dismissible
- § 2.4.5.3 Hover or focus content persistent
- § 2.4.5.5 Input method flexible

**Referenced in:**

- § 2.4.1.4 Custom keys documented
- § 2.4.1.7 No keyboard traps
- § 2.4.2.1 Navigation keys described
- § 2.7.2.3 All steps listed
- § 2.7.2.4 Current step indicated
- § 2.7.3.5 Order detectable
- § 2.8.1.3 Consistent navigation labels
- § 2.9.1.2 Cognitive test alternatives available
- § 2.9.2.2 No time limits
- § 2.9.2.4 Time limits conveyed
- § 2.9.3.1 Preselections visible
- § 2.9.4.1 Going back supported
- § 2.9.4.2 No redundant entry
- § 2.9.4.3 Progress saved
- § 2.9.5.2 Information requirements available at start
- § 2.9.5.3 Process instructions available
- § 3. Conformance
- § 3.2.2 Defined conformance scope
- § 5. Glossary (2) (3)

**Referenced in:**

- § 2. Guidelines
- § 2.1.1.2 Decorative images hidden
- § 2.2.2.1 Text detectable
- § 2.2.2.2 Human language detectable
- § 2.3.5.2 Interactive element names available
- § 2.3.5.3 Changes to elements notified
- § 2.5.1.1 Error notifications available
- § 2.7.2.3 All steps listed
- § 2.7.2.4 Current step indicated
- § 2.7.2.5 Page/view change notified
- § 2.7.2.7 Return to start prominent
- § 2.7.3.1 Relationships detectable
- § 2.7.3.2 Blocks of content available (minimum)
- § 2.7.3.5 Order detectable
- § 2.9.3.1 Preselections visible
- § 2.12.5.1 Change of content notified
- § 2.12.5.2 Change of focus notified
- § 5. Glossary (2) (3) (4)

**Referenced in:**

**Referenced in:**

**Referenced in:**

**Referenced in:**

**Referenced in:**

- § 2.1.3 Non-text alternatives
- § 2.1.4.5 Descriptive transcripts available
- § 2.1.4.9 Visual information identified in transcripts
- § 2.1.6.12 Visual information identified in audio descriptions
- § 2.2.1 Text appearance
- § 2.2.1.2 Text style readable (minimum)
- § 2.2.1.5 Text style adjustable
- § 2.2.1.9 Text style readable (enhanced)
- § 2.2.2.1 Text detectable
- § 2.4.2.2 No repetitive adjacent interactive elements
- § 2.12.2 Control text
- § 5. Glossary (2) (3) (4)

**Referenced in:**

**Referenced in:**

**Referenced in:**

- § 2.1.4 Transcripts
- § 2.1.4.1 Transcripts findable
- § 2.1.4.4 Transcripts equivalent (prerecorded)
- § 2.1.4.6 Speakers identified in transcripts
- § 2.1.4.7 Speaker language identified in transcripts
- § 2.1.4.8 Sounds identified in transcripts
- § 2.1.4.9 Visual information identified in transcripts
- § 2.1.4.10 Transcripts style guide
- § 2.1.4.11 Transcripts usability testing
- § 2.1.4.12 Transcripts reviewed by content authors
- § 2.1.6.11 Sounds identified in audio descriptions

**Referenced in:**

- § 2.3.1.1 Default focus indicator used
- § 2.3.1.2 Focus indicator contrast sufficient
- § 2.3.1.3 Focus indicator size sufficient
- § 2.3.5.1 Interactive element contrast sufficient
- § 2.4.5.1 Hover or focus content dismissible
- § 2.4.5.2 Hover content persistent
- § 2.4.5.3 Hover or focus content persistent
- § 2.12.1 Assistive technology control
- § 2.12.5.3 Change of user agent notified
- § 3.2.1 Accessibility supported
- § 5. Glossary (2)

**Referenced in:**

- § 2.1.4.1 Transcripts findable
- § 2.1.4.2 Dialogue transcripts available (prerecorded)
- § 2.1.4.3 Dialogue transcripts available (live)
- § 2.1.4.4 Transcripts equivalent (prerecorded)
- § 2.1.4.5 Descriptive transcripts available
- § 2.1.5.3 Captions equivalent (prerecorded)
- § 2.1.5.7 Captions unobstructed
- § 2.1.6 Audio descriptions
- § 2.1.6.1 Audio descriptions available (prerecorded)
- § 2.1.6.3 Audio descriptions synchronized
- § 2.1.6.4 Audio descriptions available (live)
- § 2.1.6.5 Extended audio descriptions available
- § 2.1.9.1 Accessible video player selected
- § 5. Glossary (2)

**Referenced in:**

- § 2.1.5.10 Direction indicated (immersive)
- § 2.2.1.3 Text contrast sufficient (minimum)
- § 2.2.1.7 Text color adjustable
- § 2.2.1.10 Text contrast sufficient (enhanced)
- § 2.2.2.2 Human language detectable
- § 2.3.4.2 Consistent control location
- § 2.4.1.1 Keyboard operable
- § 2.4.1.4 Custom keys documented
- § 2.4.1.6 Focus placed
- § 2.4.1.7 No keyboard traps
- § 2.4.2.1 Navigation keys described
- § 2.4.2.2 No repetitive adjacent interactive elements
- § 2.4.3.3 Consistent pointer cancellation
- § 2.4.5.1 Hover or focus content dismissible
- § 2.4.5.2 Hover content persistent
- § 2.4.5.3 Hover or focus content persistent
- § 2.7.2.1 Page/view title available
- § 2.7.2.5 Page/view change notified
- § 2.7.2.6 Return to start supported
- § 2.8.1.1 Consistent structural order (2)
- § 2.8.1.2 Consistent navigation order
- § 2.9.2.4 Time limits conveyed
- § 2.12.3.4 Layout reflow supported
- § 2.12.4.1 Page/view audio adjustable
- § 3. Conformance
- § 3.2.2 Defined conformance scope (2) (3) (4)
- § 5. Glossary (2) (3) (4) (5)