::: head
[![W3C](https://www.w3.org/StyleSheets/TR/2021/logos/W3C){crossorigin=""
height="48" width="72"}](https://www.w3.org/){.logo}

# Web Content Accessibility Guidelines (WCAG) 2.2 {#title .title}

[W3C Recommendation](https://www.w3.org/standards/types#REC) 12 December
2024

More details about this document

This version:
: [https://www.w3.org/TR/2024/REC-WCAG22-20241212/](https://www.w3.org/TR/2024/REC-WCAG22-20241212/){.u-url}

Latest published version:
: <https://www.w3.org/TR/WCAG22/>

Latest editor\'s draft:
: <https://w3c.github.io/wcag/guidelines/22/>

History:
: <https://www.w3.org/standards/history/WCAG22/>
: [Commit history](https://github.com/w3c/wcag/commits/)

Implementation report:
: <https://www.w3.org/WAI/WCAG22/implementation-report/>

Previous Recommendation:
: <https://www.w3.org/TR/WCAG21/>

Editors:
: [Alastair Campbell](mailto:acampbell@nomensa.com){.ed_mailto .u-email
  .email .p-name} ([Nomensa]{.p-org .org .h-org})
: [Chuck Adams](mailto:charles.adams@oracle.com){.ed_mailto .u-email
  .email .p-name} ([Oracle]{.p-org .org .h-org})
: [Rachael Bradley
  Montgomery](mailto:rachael@accessiblecommunity.org){.ed_mailto
  .u-email .email .p-name} ([Library of Congress]{.p-org .org .h-org})
: [Michael Cooper](https://www.w3.org/People/cooper){.u-url .url .p-name
  .fn} ([W3C]{.p-org .org .h-org})
: [Andrew Kirkpatrick]{.p-name .fn} ([Adobe]{.p-org .org .h-org})

Feedback:
: [GitHub w3c/wcag](https://github.com/w3c/wcag/) ([pull
  requests](https://github.com/w3c/wcag/pulls/), [new
  issue](https://github.com/w3c/wcag/issues/new/choose), [open
  issues](https://github.com/w3c/wcag/issues/))

Errata:
: [Errata exists](https://www.w3.org/WAI/WCAG22/errata/).

See also
[**translations**](https://www.w3.org/Translations/?technology=WCAG22).

[Copyright](https://www.w3.org/policies/#copyright) © 2020-2024 [World
Wide Web Consortium](https://www.w3.org/). [W3C]{.abbr
title="World Wide Web Consortium"}^®^
[liability](https://www.w3.org/policies/#Legal_Disclaimer),
[trademark](https://www.w3.org/policies/#W3C_Trademarks) and [document
use](https://www.w3.org/copyright/document-license/ "W3C Document License"){rel="license"}
rules apply.

------------------------------------------------------------------------
:::

::: {#abstract .section .introductory}
## Abstract

Web Content Accessibility Guidelines (WCAG) 2.2 covers a wide range of
recommendations for making web content more accessible. Following these
guidelines will make content more accessible to a wider range of people
with disabilities, including accommodations for blindness and low
vision, deafness and hearing loss, limited movement, speech
disabilities, photosensitivity, and combinations of these, and some
accommodation for learning disabilities and cognitive limitations; but
will not address every user need for people with these disabilities.
These guidelines address accessibility of web content on any kind of
device (including desktops, laptops, kiosks, and mobile devices).
Following these guidelines will also often make web content more usable
to users in general.

WCAG 2.2 success criteria are written as testable statements that are
not technology-specific. Guidance about satisfying the success criteria
in specific technologies, as well as general information about
interpreting the success criteria, is provided in separate documents.
See [Web Content Accessibility Guidelines (WCAG)
Overview](https://www.w3.org/WAI/standards-guidelines/wcag/) for an
introduction and links to WCAG technical and educational material.

WCAG 2.2 extends [Web Content Accessibility Guidelines
2.1](https://www.w3.org/TR/WCAG21/)
\[[WCAG21](#bib-wcag21 "Web Content Accessibility Guidelines (WCAG) 2.1"){.bibref
link-type="biblio"}\], which was published as a [W3C]{.abbr
title="World Wide Web Consortium"} Recommendation June 2018. Content
that conforms to WCAG 2.2 also conforms to WCAG 2.0 and WCAG 2.1. The WG
intends that for policies requiring conformance to WCAG 2.0 or WCAG 2.1,
WCAG 2.2 can provide an alternate means of conformance. The publication
of WCAG 2.2 does not deprecate or supersede WCAG 2.0 or WCAG 2.1. While
WCAG 2.0 and WCAG 2.1 remain [W3C]{.abbr
title="World Wide Web Consortium"} Recommendations, the [W3C]{.abbr
title="World Wide Web Consortium"} advises the use of WCAG 2.2 to
maximize future applicability of accessibility efforts. The [W3C]{.abbr
title="World Wide Web Consortium"} also encourages use of the most
current version of WCAG when developing or updating web accessibility
policies.
:::

::: {#sotd .section .introductory}
## Status of This Document

*This section describes the status of this document at the time of its
publication. A list of current [W3C]{.abbr
title="World Wide Web Consortium"} publications and the latest revision
of this technical report can be found in the [[W3C]{.abbr
title="World Wide Web Consortium"} technical reports
index](https://www.w3.org/TR/) at https://www.w3.org/TR/.*

To comment, [file an issue in the [W3C]{.abbr
title="World Wide Web Consortium"} WCAG GitHub
repository](https://github.com/w3c/wcag/issues/new). Although the
proposed success criteria in this document reference issues tracking
discussion, the Working Group requests that public comments be filed as
new issues, one issue per discrete comment. It is free to create a
GitHub account to file issues. If filing issues in GitHub is not
feasible, send email to
[public-agwg-comments@w3.org](mailto:public-agwg-comments@w3.org?subject=WCAG%202.2%20public%20comment)
([comment
archive](https://lists.w3.org/Archives/Public/public-agwg-comments/)).

This document was published by the [Accessibility Guidelines Working
Group](https://www.w3.org/groups/wg/ag) as a Recommendation using the
[Recommendation
track](https://www.w3.org/policies/process/20231103/#recs-and-notes).

[W3C]{.abbr title="World Wide Web Consortium"} recommends the wide
deployment of this specification as a standard for the Web.

A [W3C]{.abbr title="World Wide Web Consortium"} Recommendation is a
specification that, after extensive consensus-building, is endorsed by
[W3C]{.abbr title="World Wide Web Consortium"} and its Members, and has
commitments from Working Group members to [royalty-free
licensing](https://www.w3.org/policies/patent-policy/#sec-Requirements)
for implementations.

This document was produced by a group operating under the [[W3C]{.abbr
title="World Wide Web Consortium"} Patent
Policy](https://www.w3.org/policies/patent-policy/). [W3C]{.abbr
title="World Wide Web Consortium"} maintains a [public list of any
patent
disclosures](https://www.w3.org/groups/wg/ag/ipr){rel="disclosure"} made
in connection with the deliverables of the group; that page also
includes instructions for disclosing a patent. An individual who has
actual knowledge of a patent which the individual believes contains
[Essential
Claim(s)](https://www.w3.org/policies/patent-policy/#def-essential) must
disclose the information in accordance with [section 6 of the
[W3C]{.abbr title="World Wide Web Consortium"} Patent
Policy](https://www.w3.org/policies/patent-policy/#sec-Disclosure).

This document is governed by the [03 November 2023 [W3C]{.abbr
title="World Wide Web Consortium"} Process
Document](https://www.w3.org/policies/process/20231103/){#w3c_process_revision}.
:::

## Table of Contents {#table-of-contents .introductory}

1.  [Abstract](#abstract){.tocxref}
2.  [Status of This Document](#sotd){.tocxref}
3.  [Introduction](#intro){.tocxref}
    1.  [Background on WCAG 2](#background-on-wcag-2){.tocxref}
    2.  [WCAG 2 Layers of
        Guidance](#wcag-2-layers-of-guidance){.tocxref}
    3.  [WCAG 2.2 Supporting
        Documents](#wcag-2-2-supporting-documents){.tocxref}
    4.  [Requirements for WCAG
        2.2](#requirements-for-wcag-2-2){.tocxref}
    5.  [Comparison with WCAG 2.1](#comparison-with-wcag-2-1){.tocxref}
        1.  [New Features in WCAG
            2.2](#new-features-in-wcag-2-2){.tocxref}
        2.  [Numbering in WCAG 2.2](#numbering-in-wcag-2-2){.tocxref}
        3.  [Conformance to WCAG
            2.2](#conformance-to-wcag-2-2){.tocxref}
    6.  [Later Versions of Accessibility
        Guidelines](#later-versions-of-accessibility-guidelines){.tocxref}
4.  [1. Perceivable](#perceivable){.tocxref}
    1.  [1.1 Text Alternatives](#text-alternatives){.tocxref}
        1.  [1.1.1 Non-text Content](#non-text-content){.tocxref}
    2.  [1.2 Time-based Media](#time-based-media){.tocxref}
        1.  [1.2.1 Audio-only and Video-only
            (Prerecorded)](#audio-only-and-video-only-prerecorded){.tocxref}
        2.  [1.2.2 Captions
            (Prerecorded)](#captions-prerecorded){.tocxref}
        3.  [1.2.3 Audio Description or Media Alternative
            (Prerecorded)](#audio-description-or-media-alternative-prerecorded){.tocxref}
        4.  [1.2.4 Captions (Live)](#captions-live){.tocxref}
        5.  [1.2.5 Audio Description
            (Prerecorded)](#audio-description-prerecorded){.tocxref}
        6.  [1.2.6 Sign Language
            (Prerecorded)](#sign-language-prerecorded){.tocxref}
        7.  [1.2.7 Extended Audio Description
            (Prerecorded)](#extended-audio-description-prerecorded){.tocxref}
        8.  [1.2.8 Media Alternative
            (Prerecorded)](#media-alternative-prerecorded){.tocxref}
        9.  [1.2.9 Audio-only (Live)](#audio-only-live){.tocxref}
    3.  [1.3 Adaptable](#adaptable){.tocxref}
        1.  [1.3.1 Info and
            Relationships](#info-and-relationships){.tocxref}
        2.  [1.3.2 Meaningful Sequence](#meaningful-sequence){.tocxref}
        3.  [1.3.3 Sensory
            Characteristics](#sensory-characteristics){.tocxref}
        4.  [1.3.4 Orientation](#orientation){.tocxref}
        5.  [1.3.5 Identify Input
            Purpose](#identify-input-purpose){.tocxref}
        6.  [1.3.6 Identify Purpose](#identify-purpose){.tocxref}
    4.  [1.4 Distinguishable](#distinguishable){.tocxref}
        1.  [1.4.1 Use of Color](#use-of-color){.tocxref}
        2.  [1.4.2 Audio Control](#audio-control){.tocxref}
        3.  [1.4.3 Contrast (Minimum)](#contrast-minimum){.tocxref}
        4.  [1.4.4 Resize Text](#resize-text){.tocxref}
        5.  [1.4.5 Images of Text](#images-of-text){.tocxref}
        6.  [1.4.6 Contrast (Enhanced)](#contrast-enhanced){.tocxref}
        7.  [1.4.7 Low or No Background
            Audio](#low-or-no-background-audio){.tocxref}
        8.  [1.4.8 Visual Presentation](#visual-presentation){.tocxref}
        9.  [1.4.9 Images of Text (No
            Exception)](#images-of-text-no-exception){.tocxref}
        10. [1.4.10 Reflow](#reflow){.tocxref}
        11. [1.4.11 Non-text Contrast](#non-text-contrast){.tocxref}
        12. [1.4.12 Text Spacing](#text-spacing){.tocxref}
        13. [1.4.13 Content on Hover or
            Focus](#content-on-hover-or-focus){.tocxref}
5.  [2. Operable](#operable){.tocxref}
    1.  [2.1 Keyboard Accessible](#keyboard-accessible){.tocxref}
        1.  [2.1.1 Keyboard](#keyboard){.tocxref}
        2.  [2.1.2 No Keyboard Trap](#no-keyboard-trap){.tocxref}
        3.  [2.1.3 Keyboard (No
            Exception)](#keyboard-no-exception){.tocxref}
        4.  [2.1.4 Character Key
            Shortcuts](#character-key-shortcuts){.tocxref}
    2.  [2.2 Enough Time](#enough-time){.tocxref}
        1.  [2.2.1 Timing Adjustable](#timing-adjustable){.tocxref}
        2.  [2.2.2 Pause, Stop, Hide](#pause-stop-hide){.tocxref}
        3.  [2.2.3 No Timing](#no-timing){.tocxref}
        4.  [2.2.4 Interruptions](#interruptions){.tocxref}
        5.  [2.2.5 Re-authenticating](#re-authenticating){.tocxref}
        6.  [2.2.6 Timeouts](#timeouts){.tocxref}
    3.  [2.3 Seizures and Physical
        Reactions](#seizures-and-physical-reactions){.tocxref}
        1.  [2.3.1 Three Flashes or Below
            Threshold](#three-flashes-or-below-threshold){.tocxref}
        2.  [2.3.2 Three Flashes](#three-flashes){.tocxref}
        3.  [2.3.3 Animation from
            Interactions](#animation-from-interactions){.tocxref}
    4.  [2.4 Navigable](#navigable){.tocxref}
        1.  [2.4.1 Bypass Blocks](#bypass-blocks){.tocxref}
        2.  [2.4.2 Page Titled](#page-titled){.tocxref}
        3.  [2.4.3 Focus Order](#focus-order){.tocxref}
        4.  [2.4.4 Link Purpose (In
            Context)](#link-purpose-in-context){.tocxref}
        5.  [2.4.5 Multiple Ways](#multiple-ways){.tocxref}
        6.  [2.4.6 Headings and Labels](#headings-and-labels){.tocxref}
        7.  [2.4.7 Focus Visible](#focus-visible){.tocxref}
        8.  [2.4.8 Location](#location){.tocxref}
        9.  [2.4.9 Link Purpose (Link
            Only)](#link-purpose-link-only){.tocxref}
        10. [2.4.10 Section Headings](#section-headings){.tocxref}
        11. [2.4.11 Focus Not Obscured
            (Minimum)](#focus-not-obscured-minimum){.tocxref}
        12. [2.4.12 Focus Not Obscured
            (Enhanced)](#focus-not-obscured-enhanced){.tocxref}
        13. [2.4.13 Focus Appearance](#focus-appearance){.tocxref}
    5.  [2.5 Input Modalities](#input-modalities){.tocxref}
        1.  [2.5.1 Pointer Gestures](#pointer-gestures){.tocxref}
        2.  [2.5.2 Pointer
            Cancellation](#pointer-cancellation){.tocxref}
        3.  [2.5.3 Label in Name](#label-in-name){.tocxref}
        4.  [2.5.4 Motion Actuation](#motion-actuation){.tocxref}
        5.  [2.5.5 Target Size
            (Enhanced)](#target-size-enhanced){.tocxref}
        6.  [2.5.6 Concurrent Input
            Mechanisms](#concurrent-input-mechanisms){.tocxref}
        7.  [2.5.7 Dragging Movements](#dragging-movements){.tocxref}
        8.  [2.5.8 Target Size
            (Minimum)](#target-size-minimum){.tocxref}
6.  [3. Understandable](#understandable){.tocxref}
    1.  [3.1 Readable](#readable){.tocxref}
        1.  [3.1.1 Language of Page](#language-of-page){.tocxref}
        2.  [3.1.2 Language of Parts](#language-of-parts){.tocxref}
        3.  [3.1.3 Unusual Words](#unusual-words){.tocxref}
        4.  [3.1.4 Abbreviations](#abbreviations){.tocxref}
        5.  [3.1.5 Reading Level](#reading-level){.tocxref}
        6.  [3.1.6 Pronunciation](#pronunciation){.tocxref}
    2.  [3.2 Predictable](#predictable){.tocxref}
        1.  [3.2.1 On Focus](#on-focus){.tocxref}
        2.  [3.2.2 On Input](#on-input){.tocxref}
        3.  [3.2.3 Consistent
            Navigation](#consistent-navigation){.tocxref}
        4.  [3.2.4 Consistent
            Identification](#consistent-identification){.tocxref}
        5.  [3.2.5 Change on Request](#change-on-request){.tocxref}
        6.  [3.2.6 Consistent Help](#consistent-help){.tocxref}
    3.  [3.3 Input Assistance](#input-assistance){.tocxref}
        1.  [3.3.1 Error
            Identification](#error-identification){.tocxref}
        2.  [3.3.2 Labels or
            Instructions](#labels-or-instructions){.tocxref}
        3.  [3.3.3 Error Suggestion](#error-suggestion){.tocxref}
        4.  [3.3.4 Error Prevention (Legal, Financial,
            Data)](#error-prevention-legal-financial-data){.tocxref}
        5.  [3.3.5 Help](#help){.tocxref}
        6.  [3.3.6 Error Prevention
            (All)](#error-prevention-all){.tocxref}
        7.  [3.3.7 Redundant Entry](#redundant-entry){.tocxref}
        8.  [3.3.8 Accessible Authentication
            (Minimum)](#accessible-authentication-minimum){.tocxref}
        9.  [3.3.9 Accessible Authentication
            (Enhanced)](#accessible-authentication-enhanced){.tocxref}
7.  [4. Robust](#robust){.tocxref}
    1.  [4.1 Compatible](#compatible){.tocxref}
        1.  [4.1.1 Parsing (Obsolete and removed)](#parsing){.tocxref}
        2.  [4.1.2 Name, Role, Value](#name-role-value){.tocxref}
        3.  [4.1.3 Status Messages](#status-messages){.tocxref}
8.  [5. Conformance](#conformance){.tocxref}
    1.  [5.1 Interpreting Normative
        Requirements](#interpreting-normative-requirements){.tocxref}
    2.  [5.2 Conformance Requirements](#conformance-reqs){.tocxref}
        1.  [5.2.1 Conformance Level](#cc1){.tocxref}
        2.  [5.2.2 Full pages](#cc2){.tocxref}
        3.  [5.2.3 Complete processes](#cc3){.tocxref}
        4.  [5.2.4 Only Accessibility-Supported Ways of Using
            Technologies](#cc4){.tocxref}
        5.  [5.2.5 Non-Interference](#cc5){.tocxref}
    3.  [5.3 Conformance Claims
        (Optional)](#conformance-claims){.tocxref}
        1.  [5.3.1 Required Components of a Conformance
            Claim](#conformance-required){.tocxref}
        2.  [5.3.2 Optional Components of a Conformance
            Claim](#conformance-optional){.tocxref}
    4.  [5.4 Statement of Partial Conformance - Third Party
        Content](#conformance-partial){.tocxref}
    5.  [5.5 Statement of Partial Conformance -
        Language](#conformance-partial-lang){.tocxref}
    6.  [5.6 Privacy Considerations](#privacy-summary){.tocxref}
    7.  [5.7 Security Considerations](#security-summary){.tocxref}
9.  [6. Glossary](#glossary){.tocxref}
10. [7. Input Purposes for User Interface
    Components](#input-purposes){.tocxref}
11. [A. Change Log](#changelog){.tocxref}
12. [B. Acknowledgments](#acknowledgements){.tocxref}
    1.  [B.1 Participants of the AG WG active in the development of this
        document:](#ack_participants-active){.tocxref}
    2.  [B.2 Other previously active WCAG WG participants and other
        contributors to WCAG 2.0, WCAG 2.1, or supporting
        resources](#ack_participants-previous){.tocxref}
    3.  [B.3 Enabling funders](#enabling-funders){.tocxref}
13. [C. References](#references){.tocxref}
    1.  [C.1 Informative references](#informative-references){.tocxref}

:::::::::::::::::::::: {#intro .section .informative .introductory}
::: header-wrapper
## Introduction

[](#intro){.self-link aria-label="Permalink for this Section"}
:::

*This section is non-normative.*

:::: {#background-on-wcag-2 .section}
::: header-wrapper
### Background on WCAG 2 {#background-on-wcag-2-0}

[](#background-on-wcag-2){.self-link
aria-label="Permalink for this Section"}
:::

Web Content Accessibility Guidelines (WCAG) 2.2 defines how to make web
content more accessible to people with disabilities. Accessibility
involves a wide range of disabilities, including visual, auditory,
physical, speech, cognitive, language, learning, and neurological
disabilities. Although these guidelines cover a wide range of issues,
they are not able to address the needs of people with all types,
degrees, and combinations of disability. These guidelines also make web
content more usable by older individuals with changing abilities due to
aging and often improve usability for users in general.

WCAG 2.2 is developed through the [[W3C]{.abbr
title="World Wide Web Consortium"}
process](https://www.w3.org/WAI/standards-guidelines/w3c-process/) in
cooperation with individuals and organizations around the world, with a
goal of providing a shared standard for web content accessibility that
meets the needs of individuals, organizations, and governments
internationally. WCAG 2.2 builds on WCAG 2.0
\[[WCAG20](#bib-wcag20 "Web Content Accessibility Guidelines (WCAG) 2.0"){.bibref
link-type="biblio"}\] and WCAG 2.1
\[[WCAG21](#bib-wcag21 "Web Content Accessibility Guidelines (WCAG) 2.1"){.bibref
link-type="biblio"}\], which in turn built on WCAG 1.0
\[[WAI-WEBCONTENT](#bib-wai-webcontent "Web Content Accessibility Guidelines 1.0"){.bibref
link-type="biblio"}\] and is designed to apply broadly to different web
technologies now and in the future, and to be testable with a
combination of automated testing and human evaluation. For an
introduction to WCAG, see the [Web Content Accessibility Guidelines
(WCAG) Overview](https://www.w3.org/WAI/standards-guidelines/wcag/).

Significant challenges were encountered in defining additional criteria
to address cognitive, language, and learning disabilities, including a
short timeline for development as well as challenges in reaching
consensus on testability, implementability, and international
considerations of proposals. Work will carry on in this area in future
versions of WCAG. We encourage authors to refer to our supplemental
guidance on [improving inclusion for people with disabilities, including
learning and cognitive disabilities, people with low-vision, and
more](https://www.w3.org/WAI/standards-guidelines/wcag/#supplement).

Web accessibility depends not only on accessible content but also on
accessible web browsers and other user agents. Authoring tools also have
an important role in web accessibility. For an overview of how these
components of web development and interaction work together, see:

- **[Essential Components of Web
  Accessibility](https://www.w3.org/WAI/fundamentals/components/)**
- **[User Agent Accessibility Guidelines (UAAG)
  Overview](https://www.w3.org/WAI/standards-guidelines/uaag/)**
- **[Authoring Tool Accessibility Guidelines (ATAG)
  Overview](https://www.w3.org/WAI/standards-guidelines/atag/)**

Where this document refers to "WCAG 2" it is intended to mean any and
all versions of WCAG that start with 2.
::::

:::: {#wcag-2-layers-of-guidance .section}
::: header-wrapper
### WCAG 2 Layers of Guidance {#wcag-2-layers-of-guidance-0}

[](#wcag-2-layers-of-guidance){.self-link
aria-label="Permalink for this Section"}
:::

The individuals and organizations that use WCAG vary widely and include
web designers and developers, policy makers, purchasing agents,
teachers, and students. In order to meet the varying needs of this
audience, several layers of guidance are provided including overall
*principles*, general *guidelines*, testable *success criteria* and a
rich collection of *sufficient techniques*, *advisory techniques*, and
*documented common failures* with examples, resource links and code.

- **Principles** - At the top are four principles that provide the
  foundation for web accessibility: *perceivable, operable,
  understandable, and robust*. See also [Understanding the Four
  Principles of
  Accessibility](https://www.w3.org/WAI/WCAG22/Understanding/intro#understanding-the-four-principles-of-accessibility).

- **Guidelines** - Under the principles are guidelines. The 13
  guidelines provide the basic goals that authors should work toward in
  order to make content more accessible to users with different
  disabilities. The guidelines are not testable, but provide the
  framework and overall objectives to help authors understand the
  success criteria and better implement the techniques.

- **Success Criteria** - For each guideline, testable success criteria
  are provided to allow WCAG 2.2 to be used where requirements and
  conformance testing are necessary such as in design specification,
  purchasing, regulation, and contractual agreements. In order to meet
  the needs of different groups and different situations, three levels
  of conformance are defined: A (lowest), AA, and AAA (highest).
  Additional information on WCAG levels can be found in [Understanding
  Levels of
  Conformance](https://www.w3.org/WAI/WCAG22/Understanding/conformance#levels).

- **Sufficient and Advisory Techniques** - For each of the *guidelines*
  and *success criteria* in the WCAG 2.2 document itself, the working
  group has also documented a wide variety of *techniques*. The
  techniques are informative and fall into two categories: those that
  are *sufficient* for meeting the success criteria and those that are
  *advisory*. The advisory techniques go beyond what is required by the
  individual success criteria and allow authors to better address the
  guidelines. Some advisory techniques address accessibility barriers
  that are not covered by the testable success criteria. Where common
  failures are known, these are also documented. See also [Sufficient
  and Advisory Techniques in Understanding WCAG
  2.2](https://www.w3.org/WAI/WCAG22/Understanding/understanding-techniques).

All of these layers of guidance (principles, guidelines, success
criteria, and sufficient and advisory techniques) work together to
provide guidance on how to make content more accessible. Authors are
encouraged to view and apply all layers that they are able to, including
the advisory techniques, in order to best address the needs of the
widest possible range of users.

Note that even content that conforms at the highest level (AAA) will not
be accessible to individuals with all types, degrees, or combinations of
disability, particularly in the cognitive, language, and learning areas.
Authors are encouraged to consider the full range of techniques,
including the advisory techniques, [Making Content Usable for People
with Cognitive and Learning
Disabilities](https://www.w3.org/TR/coga-usable/), as well as to seek
relevant advice about current best practice to ensure that web content
is accessible, as far as possible, to this community.
[Metadata](https://www.w3.org/WAI/WCAG22/Understanding/understanding-metadata)
may assist users in finding content most suitable for their needs.
::::

:::: {#wcag-2-2-supporting-documents .section}
::: header-wrapper
### WCAG 2.2 Supporting Documents {#wcag-2-2-supporting-documents-0}

[](#wcag-2-2-supporting-documents){.self-link
aria-label="Permalink for this Section"}
:::

The WCAG 2.2 document is designed to meet the needs of those who need a
stable, referenceable technical standard. Other documents, called
supporting documents, are based on the WCAG 2.2 document and address
other important purposes, including the ability to be updated to
describe how WCAG would be applied with new technologies. Supporting
documents include:

1.  **[How to Meet WCAG
    2.2](https://www.w3.org/WAI/WCAG22/quickref/)** - A customizable
    quick reference to WCAG 2.2 that includes all of the guidelines,
    success criteria, and techniques for authors to use as they are
    developing and evaluating web content. This includes content from
    WCAG 2.0, 2.1, and 2.2, and can be filtered in many ways to help
    authors focus on relevant content.

2.  **[Understanding WCAG
    2.2](https://www.w3.org/WAI/WCAG22/Understanding/)** - A guide to
    understanding and implementing WCAG 2.2. There is a short
    \"Understanding\" document for each guideline and success criterion
    in WCAG 2.2 as well as key topics.

3.  **[Techniques for WCAG
    2.2](https://www.w3.org/WAI/WCAG22/Techniques/)** - A collection of
    techniques and common failures, each in a separate document that
    includes a description, examples, code and tests.

4.  **[The WCAG 2
    Documents](https://www.w3.org/WAI/standards-guidelines/wcag/docs/)** -
    A brief introduction to the WCAG 2 supporting documents and
    supplemental guidance.

5.  **[What\'s New in WCAG
    2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)**
    introduces the new success criteria with persona quotes that
    illustrate the accessibility issues.

See [Web Content Accessibility Guidelines (WCAG)
Overview](https://www.w3.org/WAI/standards-guidelines/wcag/) for a
description of the WCAG 2.2 supporting material, including education
resources related to WCAG 2. Additional resources covering topics such
as the business case for web accessibility, planning implementation to
improve the accessibility of websites, and accessibility policies are
listed in [WAI Resources](https://www.w3.org/WAI/Resources/Overview).
::::

:::: {#requirements-for-wcag-2-2 .section}
::: header-wrapper
### Requirements for WCAG 2.2 {#requirements-for-wcag-2-2-0}

[](#requirements-for-wcag-2-2){.self-link
aria-label="Permalink for this Section"}
:::

WCAG 2.2 meets a set of [requirements for WCAG
2.2](https://w3c.github.io/wcag/requirements/22/) which, in turn,
inherit requirements from previous WCAG 2 versions. Requirements
structure the overall framework of guidelines and ensure backwards
compatibility. The Working Group also used a less formal set of
acceptance criteria for success criteria, to help ensure success
criteria are similar in style and quality to those in WCAG 2.0. These
requirements constrained what could be included in WCAG 2.2. This
constraint was important to preserve its nature as a dot-release of WCAG
2.
::::

:::::::::: {#comparison-with-wcag-2-1 .section}
::: header-wrapper
### Comparison with WCAG 2.1 {#comparison-with-wcag-2-1-0}

[](#comparison-with-wcag-2-1){.self-link
aria-label="Permalink for this Section"}
:::

WCAG 2.2 was initiated with the goal to continue the work of WCAG 2.1:
Improving accessibility guidance for three major groups: users with
cognitive or learning disabilities, users with low vision, and users
with disabilities on mobile devices. Many ways to meet these needs were
proposed and evaluated, and a set of these were refined by the Working
Group. Structural requirements inherited from WCAG 2.0, clarity and
impact of proposals, and timeline led to the final set of success
criteria included in this version. The Working Group considers that WCAG
2.2 incrementally advances web content accessibility guidance for all
these areas, but underscores that not all user needs are met by these
guidelines.

WCAG 2.2 builds on and is backwards compatible with WCAG 2.1, meaning
web pages that conform to WCAG 2.2 are at least as accessible as pages
that conform to WCAG 2.1. Requirements have been added that build on 2.1
and 2.0. WCAG 2.2 has removed one success criterion, [4.1.1
Parsing](#parsing). Authors that are required by policy to conform with
WCAG 2.0 or 2.1 will be able to update content to WCAG 2.2, but may need
to continue to test and report 4.1.1. Authors following more than one
version of the guidelines should be aware of the following additions.

:::: {#new-features-in-wcag-2-2 .section}
::: header-wrapper
#### New Features in WCAG 2.2 {#new-features-in-wcag-2-2-0}

[](#new-features-in-wcag-2-2){.self-link
aria-label="Permalink for this Section"}
:::

WCAG 2.2 extends WCAG 2.1 by adding new success criteria, definitions to
support them, and guidelines to organize the additions. This additive
approach helps to make it clear that sites which conform to WCAG 2.2
also conform to WCAG 2.1. The Accessibility Guidelines Working Group
recommends that sites adopt WCAG 2.2 as their new conformance target,
even if formal obligations mention previous versions, to provide
improved accessibility and to anticipate future policy changes.

The following success criteria are new in WCAG 2.2:

- 2.4.11 [Focus Not Obscured (Minimum)](#focus-not-obscured-minimum)
  (AA)
- 2.4.12 [Focus Not Obscured (Enhanced)](#focus-not-obscured-enhanced)
  (AAA)
- 2.4.13 [Focus Appearance](#focus-appearance) (AAA)
- 2.5.7 [Dragging Movements](#dragging-movements) (AA)
- 2.5.8 [Target Size (Minimum)](#target-size-minimum) (AA)
- 3.2.6 [Consistent Help](#consistent-help) (A)
- 3.3.7 [Redundant Entry](#redundant-entry) (A)
- 3.3.8 [Accessible Authentication
  (Minimum)](#accessible-authentication-minimum) (AA)
- 3.3.9 [Accessible Authentication
  (Enhanced)](#accessible-authentication-enhanced) (AAA)

The new success criteria may reference new terms that have also been
added to the glossary and form part of the normative requirements of the
success criteria.

WCAG 2.2 also introduces new sections detailing aspects of the
specification which may impact [privacy](#privacy-summary) and
[security](#security-summary).
::::

:::: {#numbering-in-wcag-2-2 .section}
::: header-wrapper
#### Numbering in WCAG 2.2 {#numbering-in-wcag-2-2-0}

[](#numbering-in-wcag-2-2){.self-link
aria-label="Permalink for this Section"}
:::

In order to avoid confusion for implementers for whom backwards
compatibility to WCAG 2 versions is important, new success criteria in
WCAG 2.2 have been appended to the end of the set of success criteria
within their guideline. This avoids the need to change the section
number of success criteria from WCAG 2, which would be caused by
inserting new success criteria between existing success criteria in the
guideline, but it means success criteria in each guideline are no longer
grouped by conformance level. The order of success criteria within each
guideline does not imply information about conformance level; only the
conformance level indicator (A / AA / AAA) on the success criterion
itself indicates this. The [WCAG 2.2 Quick
Reference](https://www.w3.org/WAI/WCAG22/quickref/) will provide a way
to view success criteria grouped by conformance level, along with many
other filter and sort options.
::::

:::: {#conformance-to-wcag-2-2 .section}
::: header-wrapper
#### Conformance to WCAG 2.2 {#conformance-to-wcag-2-2-0}

[](#conformance-to-wcag-2-2){.self-link
aria-label="Permalink for this Section"}
:::

WCAG 2.2 uses the same conformance model as WCAG 2.0. It is intended
that sites that conform to WCAG 2.2 also conform to WCAG 2.0 and WCAG
2.1, which means they meet the requirements of any policies that
reference WCAG 2.0 or WCAG 2.1, while also better meeting the needs of
users on the current Web.
::::
::::::::::

:::: {#later-versions-of-accessibility-guidelines .section}
::: header-wrapper
### Later Versions of Accessibility Guidelines {#later-versions-of-accessibility-guidelines-0}

[](#later-versions-of-accessibility-guidelines){.self-link
aria-label="Permalink for this Section"}
:::

In parallel with WCAG 2.2, the Accessibility Guidelines Working Group is
developing another major version of accessibility guidelines. The result
of this work is expected to be a more substantial restructuring of web
accessibility guidance than would be realistic for dot-releases of WCAG
2. The work follows a research-focused, user-centered design methodology
to produce the most effective and flexible outcome, including the roles
of content authoring, user agent support, and authoring tool support.
This is a multi-year effort, so WCAG 2.2 is needed as an interim measure
to provide updated web accessibility guidance to reflect changes on the
web since the publication of WCAG 2.0. The Working Group might also
develop additional interim versions, continuing with WCAG 2.2, on a
similar short timeline to provide additional support while the major
version is completed.
::::
::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#perceivable .section .principle}
::: header-wrapper
## 1. Perceivable {#x1-perceivable}

[](#perceivable){.self-link aria-label="Permalink for Section 1."}
:::

Information and user interface components must be presentable to users
in ways they can perceive.

:::::::: {#text-alternatives .section .guideline}
::: header-wrapper
### Guideline 1.1 Text Alternatives {#x1-1-text-alternatives}

[](#text-alternatives){.self-link
aria-label="Permalink for Section 1.1"}
:::

::: doclinks
[Understanding Text
Alternatives](https://www.w3.org/WAI/WCAG22/Understanding/text-alternatives.html)
[\|]{.screenreader}\
[How to Meet Text
Alternatives](https://www.w3.org/WAI/WCAG22/quickref/#text-alternatives)
:::

Provide text alternatives for any non-text content so that it can be
changed into other forms people need, such as large print, braille,
speech, symbols or simpler language.

::::: {#non-text-content .section .guideline}
::: header-wrapper
#### Success Criterion 1.1.1 Non-text Content {#x1-1-1-non-text-content}

[](#non-text-content){.self-link
aria-label="Permalink for Section 1.1.1"}
:::

::: doclinks
[Understanding Non-text
Content](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
[\|]{.screenreader}\
[How to Meet Non-text
Content](https://www.w3.org/WAI/WCAG22/quickref/#non-text-content)
:::

(Level A)

All [non-text
content](#dfn-non-text-content "any content that is not a sequence of characters that can be programmatically determined or where the sequence is not expressing something in human language"){#ref-for-dfn-non-text-content-1
.internalDFN link-type="dfn"} that is presented to the user has a [text
alternative](#dfn-text-alternative "Text that is programmatically associated with non-text content or referred to from text that is programmatically associated with non-text content. Programmatically associated text is text whose location can be programmatically determined from the non-text content."){#ref-for-dfn-text-alternative-1
.internalDFN link-type="dfn"} that serves the equivalent purpose, except
for the situations listed below.

Controls, Input

: If non-text content is a control or accepts user input, then it has a
  [name](#dfn-name "text by which software can identify a component within web content to the user"){#ref-for-dfn-name-1
  .internalDFN link-type="dfn"} that describes its purpose. (Refer to
  [Success Criterion 4.1.2](#name-role-value) for additional
  requirements for controls and content that accepts user input.)

Time-Based Media

: If non-text content is time-based media, then text alternatives at
  least provide descriptive identification of the non-text content.
  (Refer to [Guideline 1.2](#time-based-media) for additional
  requirements for media.)

Test

: If non-text content is a test or exercise that would be invalid if
  presented in
  [text](#dfn-text "sequence of characters that can be programmatically determined, where the sequence is expressing something in human language"){#ref-for-dfn-text-1
  .internalDFN link-type="dfn"}, then text alternatives at least provide
  descriptive identification of the non-text content.

Sensory

: If non-text content is primarily intended to create a [specific
  sensory
  experience](#dfn-specific-sensory-experience "a sensory experience that is not purely decorative and does not primarily convey important information or perform a function"){#ref-for-dfn-specific-sensory-experience-1
  .internalDFN link-type="dfn"}, then text alternatives at least provide
  descriptive identification of the non-text content.

[CAPTCHA](#dfn-captcha "initialism for "Completely Automated Public Turing test to tell Computers and Humans Apart""){#ref-for-dfn-captcha-1 .internalDFN link-type="dfn"}

: If the purpose of non-text content is to confirm that content is being
  accessed by a person rather than a computer, then text alternatives
  that identify and describe the purpose of the non-text content are
  provided, and alternative forms of CAPTCHA using output modes for
  different types of sensory perception are provided to accommodate
  different disabilities.

Decoration, Formatting, Invisible

: If non-text content is [pure
  decoration](#dfn-pure-decoration "serving only an aesthetic purpose, providing no information, and having no functionality"){#ref-for-dfn-pure-decoration-1
  .internalDFN link-type="dfn"}, is used only for visual formatting, or
  is not presented to users, then it is implemented in a way that it can
  be ignored by [assistive
  technology](#dfn-assistive-technologies "hardware and/or software that acts as a user agent, or along with a mainstream user agent, to provide functionality to meet the requirements of users with disabilities that go beyond those offered by mainstream user agents"){#ref-for-dfn-assistive-technologies-1
  .internalDFN link-type="dfn"}.
:::::
::::::::

:::::::::::::::::::::::::::::::: {#time-based-media .section .guideline}
::: header-wrapper
### Guideline 1.2 Time-based Media {#x1-2-time-based-media}

[](#time-based-media){.self-link aria-label="Permalink for Section 1.2"}
:::

::: doclinks
[Understanding Time-based
Media](https://www.w3.org/WAI/WCAG22/Understanding/time-based-media.html)
[\|]{.screenreader}\
[How to Meet Time-based
Media](https://www.w3.org/WAI/WCAG22/quickref/#time-based-media)
:::

Provide alternatives for time-based media.

::::: {#audio-only-and-video-only-prerecorded .section .guideline}
::: header-wrapper
#### Success Criterion 1.2.1 Audio-only and Video-only (Prerecorded) {#x1-2-1-audio-only-and-video-only-prerecorded}

[](#audio-only-and-video-only-prerecorded){.self-link
aria-label="Permalink for Section 1.2.1"}
:::

::: doclinks
[Understanding Audio-only and Video-only
(Prerecorded)](https://www.w3.org/WAI/WCAG22/Understanding/audio-only-and-video-only-prerecorded.html)
[\|]{.screenreader}\
[How to Meet Audio-only and Video-only
(Prerecorded)](https://www.w3.org/WAI/WCAG22/quickref/#audio-only-and-video-only-prerecorded)
:::

(Level A)

For
[prerecorded](#dfn-prerecorded "information that is not live"){#ref-for-dfn-prerecorded-1
.internalDFN link-type="dfn"}
[audio-only](#dfn-audio-only "a time-based presentation that contains only audio (no video and no interaction)"){#ref-for-dfn-audio-only-1
.internalDFN link-type="dfn"} and prerecorded
[video-only](#dfn-video-only "a time-based presentation that contains only video (no audio and no interaction)"){#ref-for-dfn-video-only-1
.internalDFN link-type="dfn"} media, the following are true, except when
the audio or video is a [media alternative for
text](#dfn-media-alternative-for-text "media that presents no more information than is already presented in text (directly or via text alternatives)"){#ref-for-dfn-media-alternative-for-text-1
.internalDFN link-type="dfn"} and is clearly labeled as such:

Prerecorded Audio-only

: An [alternative for time-based
  media](#dfn-alternative-for-time-based-media "document including correctly sequenced text descriptions of time-based visual and auditory information and providing a means for achieving the outcomes of any time-based interaction"){#ref-for-dfn-alternative-for-time-based-media-1
  .internalDFN link-type="dfn"} is provided that presents equivalent
  information for prerecorded audio-only content.

Prerecorded Video-only

: Either an alternative for time-based media or an audio track is
  provided that presents equivalent information for prerecorded
  video-only content.
:::::

::::: {#captions-prerecorded .section .guideline}
::: header-wrapper
#### Success Criterion 1.2.2 Captions (Prerecorded) {#x1-2-2-captions-prerecorded}

[](#captions-prerecorded){.self-link
aria-label="Permalink for Section 1.2.2"}
:::

::: doclinks
[Understanding Captions
(Prerecorded)](https://www.w3.org/WAI/WCAG22/Understanding/captions-prerecorded.html)
[\|]{.screenreader}\
[How to Meet Captions
(Prerecorded)](https://www.w3.org/WAI/WCAG22/quickref/#captions-prerecorded)
:::

(Level A)

[Captions](#dfn-captions "synchronized visual and/or text alternative for both speech and non-speech audio information needed to understand the media content"){#ref-for-dfn-captions-1
.internalDFN link-type="dfn"} are provided for all
[prerecorded](#dfn-prerecorded "information that is not live"){#ref-for-dfn-prerecorded-2
.internalDFN link-type="dfn"}
[audio](#dfn-audio "the technology of sound reproduction"){#ref-for-dfn-audio-1
.internalDFN link-type="dfn"} content in [synchronized
media](#dfn-synchronized-media "audio or video synchronized with another format for presenting information and/or with time-based interactive components, unless the media is a media alternative for text that is clearly labeled as such"){#ref-for-dfn-synchronized-media-1
.internalDFN link-type="dfn"}, except when the media is a [media
alternative for
text](#dfn-media-alternative-for-text "media that presents no more information than is already presented in text (directly or via text alternatives)"){#ref-for-dfn-media-alternative-for-text-2
.internalDFN link-type="dfn"} and is clearly labeled as such.
:::::

::::: {#audio-description-or-media-alternative-prerecorded .section .guideline}
::: header-wrapper
#### Success Criterion 1.2.3 Audio Description or Media Alternative (Prerecorded) {#x1-2-3-audio-description-or-media-alternative-prerecorded}

[](#audio-description-or-media-alternative-prerecorded){.self-link
aria-label="Permalink for Section 1.2.3"}
:::

::: doclinks
[Understanding Audio Description or Media Alternative
(Prerecorded)](https://www.w3.org/WAI/WCAG22/Understanding/audio-description-or-media-alternative-prerecorded.html)
[\|]{.screenreader}\
[How to Meet Audio Description or Media Alternative
(Prerecorded)](https://www.w3.org/WAI/WCAG22/quickref/#audio-description-or-media-alternative-prerecorded)
:::

(Level A)

An [alternative for time-based
media](#dfn-alternative-for-time-based-media "document including correctly sequenced text descriptions of time-based visual and auditory information and providing a means for achieving the outcomes of any time-based interaction"){#ref-for-dfn-alternative-for-time-based-media-2
.internalDFN link-type="dfn"} or [audio
description](#dfn-audio-descriptions "narration added to the soundtrack to describe important visual details that cannot be understood from the main soundtrack alone"){#ref-for-dfn-audio-descriptions-1
.internalDFN link-type="dfn"} of the
[prerecorded](#dfn-prerecorded "information that is not live"){#ref-for-dfn-prerecorded-3
.internalDFN link-type="dfn"}
[video](#dfn-video "the technology of moving or sequenced pictures or images"){#ref-for-dfn-video-1
.internalDFN link-type="dfn"} content is provided for [synchronized
media](#dfn-synchronized-media "audio or video synchronized with another format for presenting information and/or with time-based interactive components, unless the media is a media alternative for text that is clearly labeled as such"){#ref-for-dfn-synchronized-media-2
.internalDFN link-type="dfn"}, except when the media is a [media
alternative for
text](#dfn-media-alternative-for-text "media that presents no more information than is already presented in text (directly or via text alternatives)"){#ref-for-dfn-media-alternative-for-text-3
.internalDFN link-type="dfn"} and is clearly labeled as such.
:::::

::::: {#captions-live .section .guideline}
::: header-wrapper
#### Success Criterion 1.2.4 Captions (Live) {#x1-2-4-captions-live}

[](#captions-live){.self-link aria-label="Permalink for Section 1.2.4"}
:::

::: doclinks
[Understanding Captions
(Live)](https://www.w3.org/WAI/WCAG22/Understanding/captions-live.html)
[\|]{.screenreader}\
[How to Meet Captions
(Live)](https://www.w3.org/WAI/WCAG22/quickref/#captions-live)
:::

(Level AA)

[Captions](#dfn-captions "synchronized visual and/or text alternative for both speech and non-speech audio information needed to understand the media content"){#ref-for-dfn-captions-2
.internalDFN link-type="dfn"} are provided for all
[live](#dfn-live "information captured from a real-world event and transmitted to the receiver with no more than a broadcast delay"){#ref-for-dfn-live-1
.internalDFN link-type="dfn"}
[audio](#dfn-audio "the technology of sound reproduction"){#ref-for-dfn-audio-2
.internalDFN link-type="dfn"} content in [synchronized
media](#dfn-synchronized-media "audio or video synchronized with another format for presenting information and/or with time-based interactive components, unless the media is a media alternative for text that is clearly labeled as such"){#ref-for-dfn-synchronized-media-3
.internalDFN link-type="dfn"}.
:::::

::::: {#audio-description-prerecorded .section .guideline}
::: header-wrapper
#### Success Criterion 1.2.5 Audio Description (Prerecorded) {#x1-2-5-audio-description-prerecorded}

[](#audio-description-prerecorded){.self-link
aria-label="Permalink for Section 1.2.5"}
:::

::: doclinks
[Understanding Audio Description
(Prerecorded)](https://www.w3.org/WAI/WCAG22/Understanding/audio-description-prerecorded.html)
[\|]{.screenreader}\
[How to Meet Audio Description
(Prerecorded)](https://www.w3.org/WAI/WCAG22/quickref/#audio-description-prerecorded)
:::

(Level AA)

[Audio
description](#dfn-audio-descriptions "narration added to the soundtrack to describe important visual details that cannot be understood from the main soundtrack alone"){#ref-for-dfn-audio-descriptions-2
.internalDFN link-type="dfn"} is provided for all
[prerecorded](#dfn-prerecorded "information that is not live"){#ref-for-dfn-prerecorded-4
.internalDFN link-type="dfn"}
[video](#dfn-video "the technology of moving or sequenced pictures or images"){#ref-for-dfn-video-2
.internalDFN link-type="dfn"} content in [synchronized
media](#dfn-synchronized-media "audio or video synchronized with another format for presenting information and/or with time-based interactive components, unless the media is a media alternative for text that is clearly labeled as such"){#ref-for-dfn-synchronized-media-4
.internalDFN link-type="dfn"}.
:::::

::::: {#sign-language-prerecorded .section .guideline}
::: header-wrapper
#### Success Criterion 1.2.6 Sign Language (Prerecorded) {#x1-2-6-sign-language-prerecorded}

[](#sign-language-prerecorded){.self-link
aria-label="Permalink for Section 1.2.6"}
:::

::: doclinks
[Understanding Sign Language
(Prerecorded)](https://www.w3.org/WAI/WCAG22/Understanding/sign-language-prerecorded.html)
[\|]{.screenreader}\
[How to Meet Sign Language
(Prerecorded)](https://www.w3.org/WAI/WCAG22/quickref/#sign-language-prerecorded)
:::

(Level AAA)

[Sign language
interpretation](#dfn-sign-language-interpretation "translation of one language, generally a spoken language, into a sign language"){#ref-for-dfn-sign-language-interpretation-1
.internalDFN link-type="dfn"} is provided for all
[prerecorded](#dfn-prerecorded "information that is not live"){#ref-for-dfn-prerecorded-5
.internalDFN link-type="dfn"}
[audio](#dfn-audio "the technology of sound reproduction"){#ref-for-dfn-audio-3
.internalDFN link-type="dfn"} content in [synchronized
media](#dfn-synchronized-media "audio or video synchronized with another format for presenting information and/or with time-based interactive components, unless the media is a media alternative for text that is clearly labeled as such"){#ref-for-dfn-synchronized-media-5
.internalDFN link-type="dfn"}.
:::::

::::: {#extended-audio-description-prerecorded .section .guideline}
::: header-wrapper
#### Success Criterion 1.2.7 Extended Audio Description (Prerecorded) {#x1-2-7-extended-audio-description-prerecorded}

[](#extended-audio-description-prerecorded){.self-link
aria-label="Permalink for Section 1.2.7"}
:::

::: doclinks
[Understanding Extended Audio Description
(Prerecorded)](https://www.w3.org/WAI/WCAG22/Understanding/extended-audio-description-prerecorded.html)
[\|]{.screenreader}\
[How to Meet Extended Audio Description
(Prerecorded)](https://www.w3.org/WAI/WCAG22/quickref/#extended-audio-description-prerecorded)
:::

(Level AAA)

Where pauses in foreground audio are insufficient to allow [audio
descriptions](#dfn-audio-descriptions "narration added to the soundtrack to describe important visual details that cannot be understood from the main soundtrack alone"){#ref-for-dfn-audio-descriptions-3
.internalDFN link-type="dfn"} to convey the sense of the video,
[extended audio
description](#dfn-extended-audio-description "audio description that is added to an audiovisual presentation by pausing the video so that there is time to add additional description"){#ref-for-dfn-extended-audio-description-1
.internalDFN link-type="dfn"} is provided for all
[prerecorded](#dfn-prerecorded "information that is not live"){#ref-for-dfn-prerecorded-6
.internalDFN link-type="dfn"}
[video](#dfn-video "the technology of moving or sequenced pictures or images"){#ref-for-dfn-video-3
.internalDFN link-type="dfn"} content in [synchronized
media](#dfn-synchronized-media "audio or video synchronized with another format for presenting information and/or with time-based interactive components, unless the media is a media alternative for text that is clearly labeled as such"){#ref-for-dfn-synchronized-media-6
.internalDFN link-type="dfn"}.
:::::

::::: {#media-alternative-prerecorded .section .guideline}
::: header-wrapper
#### Success Criterion 1.2.8 Media Alternative (Prerecorded) {#x1-2-8-media-alternative-prerecorded}

[](#media-alternative-prerecorded){.self-link
aria-label="Permalink for Section 1.2.8"}
:::

::: doclinks
[Understanding Media Alternative
(Prerecorded)](https://www.w3.org/WAI/WCAG22/Understanding/media-alternative-prerecorded.html)
[\|]{.screenreader}\
[How to Meet Media Alternative
(Prerecorded)](https://www.w3.org/WAI/WCAG22/quickref/#media-alternative-prerecorded)
:::

(Level AAA)

An [alternative for time-based
media](#dfn-alternative-for-time-based-media "document including correctly sequenced text descriptions of time-based visual and auditory information and providing a means for achieving the outcomes of any time-based interaction"){#ref-for-dfn-alternative-for-time-based-media-3
.internalDFN link-type="dfn"} is provided for all
[prerecorded](#dfn-prerecorded "information that is not live"){#ref-for-dfn-prerecorded-7
.internalDFN link-type="dfn"} [synchronized
media](#dfn-synchronized-media "audio or video synchronized with another format for presenting information and/or with time-based interactive components, unless the media is a media alternative for text that is clearly labeled as such"){#ref-for-dfn-synchronized-media-7
.internalDFN link-type="dfn"} and for all prerecorded
[video-only](#dfn-video-only "a time-based presentation that contains only video (no audio and no interaction)"){#ref-for-dfn-video-only-2
.internalDFN link-type="dfn"} media.
:::::

::::: {#audio-only-live .section .guideline}
::: header-wrapper
#### Success Criterion 1.2.9 Audio-only (Live) {#x1-2-9-audio-only-live}

[](#audio-only-live){.self-link
aria-label="Permalink for Section 1.2.9"}
:::

::: doclinks
[Understanding Audio-only
(Live)](https://www.w3.org/WAI/WCAG22/Understanding/audio-only-live.html)
[\|]{.screenreader}\
[How to Meet Audio-only
(Live)](https://www.w3.org/WAI/WCAG22/quickref/#audio-only-live)
:::

(Level AAA)

An [alternative for time-based
media](#dfn-alternative-for-time-based-media "document including correctly sequenced text descriptions of time-based visual and auditory information and providing a means for achieving the outcomes of any time-based interaction"){#ref-for-dfn-alternative-for-time-based-media-4
.internalDFN link-type="dfn"} that presents equivalent information for
[live](#dfn-live "information captured from a real-world event and transmitted to the receiver with no more than a broadcast delay"){#ref-for-dfn-live-2
.internalDFN link-type="dfn"}
[audio-only](#dfn-audio-only "a time-based presentation that contains only audio (no video and no interaction)"){#ref-for-dfn-audio-only-2
.internalDFN link-type="dfn"} content is provided.
:::::
::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::: {#adaptable .section .guideline}
::: header-wrapper
### Guideline 1.3 Adaptable {#x1-3-adaptable}

[](#adaptable){.self-link aria-label="Permalink for Section 1.3"}
:::

::: doclinks
[Understanding
Adaptable](https://www.w3.org/WAI/WCAG22/Understanding/adaptable.html)
[\|]{.screenreader}\
[How to Meet
Adaptable](https://www.w3.org/WAI/WCAG22/quickref/#adaptable)
:::

Create content that can be presented in different ways (for example
simpler layout) without losing information or structure.

::::: {#info-and-relationships .section .guideline}
::: header-wrapper
#### Success Criterion 1.3.1 Info and Relationships {#x1-3-1-info-and-relationships}

[](#info-and-relationships){.self-link
aria-label="Permalink for Section 1.3.1"}
:::

::: doclinks
[Understanding Info and
Relationships](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html)
[\|]{.screenreader}\
[How to Meet Info and
Relationships](https://www.w3.org/WAI/WCAG22/quickref/#info-and-relationships)
:::

(Level A)

Information,
[structure](#dfn-structure "The way the parts of a web page are organized in relation to each other; and The way a collection of web pages is organized"){#ref-for-dfn-structure-1
.internalDFN link-type="dfn"}, and
[relationships](#dfn-relationships "meaningful associations between distinct pieces of content"){#ref-for-dfn-relationships-1
.internalDFN link-type="dfn"} conveyed through
[presentation](#dfn-presentation "rendering of the content in a form to be perceived by users"){#ref-for-dfn-presentation-1
.internalDFN link-type="dfn"} can be [programmatically
determined](#dfn-programmatically-determinable "determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities"){#ref-for-dfn-programmatically-determinable-1
.internalDFN link-type="dfn"} or are available in text.
:::::

::::: {#meaningful-sequence .section .guideline}
::: header-wrapper
#### Success Criterion 1.3.2 Meaningful Sequence {#x1-3-2-meaningful-sequence}

[](#meaningful-sequence){.self-link
aria-label="Permalink for Section 1.3.2"}
:::

::: doclinks
[Understanding Meaningful
Sequence](https://www.w3.org/WAI/WCAG22/Understanding/meaningful-sequence.html)
[\|]{.screenreader}\
[How to Meet Meaningful
Sequence](https://www.w3.org/WAI/WCAG22/quickref/#meaningful-sequence)
:::

(Level A)

When the sequence in which content is presented affects its meaning, a
[correct reading
sequence](#dfn-correct-reading-sequence "any sequence where words and paragraphs are presented in an order that does not change the meaning of the content"){#ref-for-dfn-correct-reading-sequence-1
.internalDFN link-type="dfn"} can be [programmatically
determined](#dfn-programmatically-determinable "determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities"){#ref-for-dfn-programmatically-determinable-2
.internalDFN link-type="dfn"}.
:::::

::::::: {#sensory-characteristics .section .guideline}
::: header-wrapper
#### Success Criterion 1.3.3 Sensory Characteristics {#x1-3-3-sensory-characteristics}

[](#sensory-characteristics){.self-link
aria-label="Permalink for Section 1.3.3"}
:::

::: doclinks
[Understanding Sensory
Characteristics](https://www.w3.org/WAI/WCAG22/Understanding/sensory-characteristics.html)
[\|]{.screenreader}\
[How to Meet Sensory
Characteristics](https://www.w3.org/WAI/WCAG22/quickref/#sensory-characteristics)
:::

(Level A)

Instructions provided for understanding and operating content do not
rely solely on sensory characteristics of components such as shape,
color, size, visual location, orientation, or sound.

:::: {#issue-container-generatedID .note role="note"}
::: {#h-note .note-title .marker role="heading" aria-level="5"}
Note
:::

For requirements related to color, refer to [Guideline
1.4](#distinguishable).
::::
:::::::

::::::: {#orientation .section .guideline}
::: header-wrapper
#### Success Criterion 1.3.4 Orientation {#x1-3-4-orientation}

[](#orientation){.self-link aria-label="Permalink for Section 1.3.4"}
:::

::: doclinks
[Understanding
Orientation](https://www.w3.org/WAI/WCAG22/Understanding/orientation.html)
[\|]{.screenreader}\
[How to Meet
Orientation](https://www.w3.org/WAI/WCAG22/quickref/#orientation)
:::

(Level AA)

Content does not restrict its view and operation to a single display
orientation, such as portrait or landscape, unless a specific display
orientation is
[essential](#dfn-essential "if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform"){#ref-for-dfn-essential-1
.internalDFN link-type="dfn"}.

:::: {#issue-container-generatedID-0 .note role="note"}
::: {#h-note-0 .note-title .marker role="heading" aria-level="5"}
Note
:::

Examples where a particular display orientation may be essential are a
bank check, a piano application, slides for a projector or television,
or virtual reality content where content is not necessarily restricted
to landscape or portrait display orientation.
::::
:::::::

::::: {#identify-input-purpose .section .guideline}
::: header-wrapper
#### Success Criterion 1.3.5 Identify Input Purpose {#x1-3-5-identify-input-purpose}

[](#identify-input-purpose){.self-link
aria-label="Permalink for Section 1.3.5"}
:::

::: doclinks
[Understanding Identify Input
Purpose](https://www.w3.org/WAI/WCAG22/Understanding/identify-input-purpose.html)
[\|]{.screenreader}\
[How to Meet Identify Input
Purpose](https://www.w3.org/WAI/WCAG22/quickref/#identify-input-purpose)
:::

(Level AA)

The purpose of each input field collecting information about the user
can be [programmatically
determined](#dfn-programmatically-determinable "determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities"){#ref-for-dfn-programmatically-determinable-3
.internalDFN link-type="dfn"} when:

- The input field serves a purpose identified in the [Input Purposes for
  user interface components section](#input-purposes); and
- The content is implemented using technologies with support for
  identifying the expected meaning for form input data.
:::::

::::: {#identify-purpose .section .guideline}
::: header-wrapper
#### Success Criterion 1.3.6 Identify Purpose {#x1-3-6-identify-purpose}

[](#identify-purpose){.self-link
aria-label="Permalink for Section 1.3.6"}
:::

::: doclinks
[Understanding Identify
Purpose](https://www.w3.org/WAI/WCAG22/Understanding/identify-purpose.html)
[\|]{.screenreader}\
[How to Meet Identify
Purpose](https://www.w3.org/WAI/WCAG22/quickref/#identify-purpose)
:::

(Level AAA)

In content implemented using markup languages, the purpose of [user
interface
components](#dfn-user-interface-components "a part of the content that is perceived by users as a single control for a distinct function"){#ref-for-dfn-user-interface-components-1
.internalDFN link-type="dfn"}, icons, and
[regions](#dfn-regions "perceivable, programmatically determined section of content"){#ref-for-dfn-regions-1
.internalDFN link-type="dfn"} can be [programmatically
determined](#dfn-programmatically-determinable "determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities"){#ref-for-dfn-programmatically-determinable-4
.internalDFN link-type="dfn"}.
:::::
:::::::::::::::::::::::::::

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#distinguishable .section .guideline}
::: header-wrapper
### Guideline 1.4 Distinguishable {#x1-4-distinguishable}

[](#distinguishable){.self-link aria-label="Permalink for Section 1.4"}
:::

::: doclinks
[Understanding
Distinguishable](https://www.w3.org/WAI/WCAG22/Understanding/distinguishable.html)
[\|]{.screenreader}\
[How to Meet
Distinguishable](https://www.w3.org/WAI/WCAG22/quickref/#distinguishable)
:::

Make it easier for users to see and hear content including separating
foreground from background.

::::::: {#use-of-color .section .guideline}
::: header-wrapper
#### Success Criterion 1.4.1 Use of Color {#x1-4-1-use-of-color}

[](#use-of-color){.self-link aria-label="Permalink for Section 1.4.1"}
:::

::: doclinks
[Understanding Use of
Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)
[\|]{.screenreader}\
[How to Meet Use of
Color](https://www.w3.org/WAI/WCAG22/quickref/#use-of-color)
:::

(Level A)

Color is not used as the only visual means of conveying information,
indicating an action, prompting a response, or distinguishing a visual
element.

:::: {#issue-container-generatedID-1 .note role="note"}
::: {#h-note-1 .note-title .marker role="heading" aria-level="5"}
Note
:::

This success criterion addresses color perception specifically. Other
forms of perception are covered in [Guideline 1.3](#adaptable) including
programmatic access to color and other visual presentation coding.
::::
:::::::

::::::: {#audio-control .section .guideline}
::: header-wrapper
#### Success Criterion 1.4.2 Audio Control {#x1-4-2-audio-control}

[](#audio-control){.self-link aria-label="Permalink for Section 1.4.2"}
:::

::: doclinks
[Understanding Audio
Control](https://www.w3.org/WAI/WCAG22/Understanding/audio-control.html)
[\|]{.screenreader}\
[How to Meet Audio
Control](https://www.w3.org/WAI/WCAG22/quickref/#audio-control)
:::

(Level A)

If any audio on a web page plays automatically for more than 3 seconds,
either a
[mechanism](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-1
.internalDFN link-type="dfn"} is available to
[pause](#dfn-pause "stopped by user request and not resumed until requested by user"){#ref-for-dfn-pause-1
.internalDFN link-type="dfn"} or stop the audio, or a mechanism is
available to control audio volume independently from the overall system
volume level.

:::: {#issue-container-generatedID-2 .note role="note"}
::: {#h-note-2 .note-title .marker role="heading" aria-level="5"}
Note
:::

Since any content that does not meet this success criterion can
interfere with a user\'s ability to use the whole page, all content on
the web page (whether or not it is used to meet other success criteria)
must meet this success criterion. See [Conformance Requirement 5:
Non-Interference](#cc5).
::::
:::::::

::::: {#contrast-minimum .section .guideline}
::: header-wrapper
#### Success Criterion 1.4.3 Contrast (Minimum) {#x1-4-3-contrast-minimum}

[](#contrast-minimum){.self-link
aria-label="Permalink for Section 1.4.3"}
:::

::: doclinks
[Understanding Contrast
(Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
[\|]{.screenreader}\
[How to Meet Contrast
(Minimum)](https://www.w3.org/WAI/WCAG22/quickref/#contrast-minimum)
:::

(Level AA)

The visual presentation of
[text](#dfn-text "sequence of characters that can be programmatically determined, where the sequence is expressing something in human language"){#ref-for-dfn-text-2
.internalDFN link-type="dfn"} and [images of
text](#dfn-images-of-text "text that has been rendered in a non-text form (e.g., an image) in order to achieve a particular visual effect"){#ref-for-dfn-images-of-text-1
.internalDFN link-type="dfn"} has a [contrast
ratio](#dfn-contrast-ratio "(L1 + 0.05) / (L2 + 0.05), where"){#ref-for-dfn-contrast-ratio-1
.internalDFN link-type="dfn"} of at least 4.5:1, except for the
following:

Large Text

: [Large-scale](#dfn-large-scale "with at least 18 point or 14 point bold or font size that would yield equivalent size for Chinese, Japanese and Korean (CJK) fonts"){#ref-for-dfn-large-scale-1
  .internalDFN link-type="dfn"} text and images of large-scale text have
  a contrast ratio of at least 3:1;

Incidental

: Text or images of text that are part of an inactive [user interface
  component](#dfn-user-interface-components "a part of the content that is perceived by users as a single control for a distinct function"){#ref-for-dfn-user-interface-components-2
  .internalDFN link-type="dfn"}, that are [pure
  decoration](#dfn-pure-decoration "serving only an aesthetic purpose, providing no information, and having no functionality"){#ref-for-dfn-pure-decoration-2
  .internalDFN link-type="dfn"}, that are not visible to anyone, or that
  are part of a picture that contains significant other visual content,
  have no contrast requirement.

Logotypes

: Text that is part of a logo or brand name has no contrast requirement.
:::::

::::: {#resize-text .section .guideline}
::: header-wrapper
#### Success Criterion 1.4.4 Resize Text {#x1-4-4-resize-text}

[](#resize-text){.self-link aria-label="Permalink for Section 1.4.4"}
:::

::: doclinks
[Understanding Resize
Text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html)
[\|]{.screenreader}\
[How to Meet Resize
Text](https://www.w3.org/WAI/WCAG22/quickref/#resize-text)
:::

(Level AA)

Except for
[captions](#dfn-captions "synchronized visual and/or text alternative for both speech and non-speech audio information needed to understand the media content"){#ref-for-dfn-captions-3
.internalDFN link-type="dfn"} and [images of
text](#dfn-images-of-text "text that has been rendered in a non-text form (e.g., an image) in order to achieve a particular visual effect"){#ref-for-dfn-images-of-text-2
.internalDFN link-type="dfn"},
[text](#dfn-text "sequence of characters that can be programmatically determined, where the sequence is expressing something in human language"){#ref-for-dfn-text-3
.internalDFN link-type="dfn"} can be resized without [assistive
technology](#dfn-assistive-technologies "hardware and/or software that acts as a user agent, or along with a mainstream user agent, to provide functionality to meet the requirements of users with disabilities that go beyond those offered by mainstream user agents"){#ref-for-dfn-assistive-technologies-2
.internalDFN link-type="dfn"} up to 200 percent without loss of content
or functionality.
:::::

::::::: {#images-of-text .section .guideline}
::: header-wrapper
#### Success Criterion 1.4.5 Images of Text {#x1-4-5-images-of-text}

[](#images-of-text){.self-link aria-label="Permalink for Section 1.4.5"}
:::

::: doclinks
[Understanding Images of
Text](https://www.w3.org/WAI/WCAG22/Understanding/images-of-text.html)
[\|]{.screenreader}\
[How to Meet Images of
Text](https://www.w3.org/WAI/WCAG22/quickref/#images-of-text)
:::

(Level AA)

If the technologies being used can achieve the visual presentation,
[text](#dfn-text "sequence of characters that can be programmatically determined, where the sequence is expressing something in human language"){#ref-for-dfn-text-4
.internalDFN link-type="dfn"} is used to convey information rather than
[images of
text](#dfn-images-of-text "text that has been rendered in a non-text form (e.g., an image) in order to achieve a particular visual effect"){#ref-for-dfn-images-of-text-3
.internalDFN link-type="dfn"} except for the following:

Customizable

: The image of text can be [visually
  customized](#dfn-visually-customized "the font, size, color, and background can be set"){#ref-for-dfn-visually-customized-1
  .internalDFN link-type="dfn"} to the user\'s requirements;

Essential

: A particular presentation of text is
  [essential](#dfn-essential "if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform"){#ref-for-dfn-essential-2
  .internalDFN link-type="dfn"} to the information being conveyed.

:::: {#issue-container-generatedID-3 .note role="note"}
::: {#h-note-3 .note-title .marker role="heading" aria-level="5"}
Note
:::

Logotypes (text that is part of a logo or brand name) are considered
essential.
::::
:::::::

::::: {#contrast-enhanced .section .guideline}
::: header-wrapper
#### Success Criterion 1.4.6 Contrast (Enhanced) {#x1-4-6-contrast-enhanced}

[](#contrast-enhanced){.self-link
aria-label="Permalink for Section 1.4.6"}
:::

::: doclinks
[Understanding Contrast
(Enhanced)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-enhanced.html)
[\|]{.screenreader}\
[How to Meet Contrast
(Enhanced)](https://www.w3.org/WAI/WCAG22/quickref/#contrast-enhanced)
:::

(Level AAA)

The visual presentation of
[text](#dfn-text "sequence of characters that can be programmatically determined, where the sequence is expressing something in human language"){#ref-for-dfn-text-5
.internalDFN link-type="dfn"} and [images of
text](#dfn-images-of-text "text that has been rendered in a non-text form (e.g., an image) in order to achieve a particular visual effect"){#ref-for-dfn-images-of-text-4
.internalDFN link-type="dfn"} has a [contrast
ratio](#dfn-contrast-ratio "(L1 + 0.05) / (L2 + 0.05), where"){#ref-for-dfn-contrast-ratio-2
.internalDFN link-type="dfn"} of at least 7:1, except for the following:

Large Text

: [Large-scale](#dfn-large-scale "with at least 18 point or 14 point bold or font size that would yield equivalent size for Chinese, Japanese and Korean (CJK) fonts"){#ref-for-dfn-large-scale-2
  .internalDFN link-type="dfn"} text and images of large-scale text have
  a contrast ratio of at least 4.5:1;

Incidental

: Text or images of text that are part of an inactive [user interface
  component](#dfn-user-interface-components "a part of the content that is perceived by users as a single control for a distinct function"){#ref-for-dfn-user-interface-components-3
  .internalDFN link-type="dfn"}, that are [pure
  decoration](#dfn-pure-decoration "serving only an aesthetic purpose, providing no information, and having no functionality"){#ref-for-dfn-pure-decoration-3
  .internalDFN link-type="dfn"}, that are not visible to anyone, or that
  are part of a picture that contains significant other visual content,
  have no contrast requirement.

Logotypes

: Text that is part of a logo or brand name has no contrast requirement.
:::::

::::: {#low-or-no-background-audio .section .guideline}
::: header-wrapper
#### Success Criterion 1.4.7 Low or No Background Audio {#x1-4-7-low-or-no-background-audio}

[](#low-or-no-background-audio){.self-link
aria-label="Permalink for Section 1.4.7"}
:::

::: doclinks
[Understanding Low or No Background
Audio](https://www.w3.org/WAI/WCAG22/Understanding/low-or-no-background-audio.html)
[\|]{.screenreader}\
[How to Meet Low or No Background
Audio](https://www.w3.org/WAI/WCAG22/quickref/#low-or-no-background-audio)
:::

(Level AAA)

For
[prerecorded](#dfn-prerecorded "information that is not live"){#ref-for-dfn-prerecorded-8
.internalDFN link-type="dfn"}
[audio-only](#dfn-audio-only "a time-based presentation that contains only audio (no video and no interaction)"){#ref-for-dfn-audio-only-3
.internalDFN link-type="dfn"} content that (1) contains primarily speech
in the foreground, (2) is not an audio
[CAPTCHA](#dfn-captcha "initialism for "Completely Automated Public Turing test to tell Computers and Humans Apart""){#ref-for-dfn-captcha-2
.internalDFN link-type="dfn"} or audio logo, and (3) is not vocalization
intended to be primarily musical expression such as singing or rapping,
at least one of the following is true:

No Background

: The audio does not contain background sounds.

Turn Off

: The background sounds can be turned off.

20 dB

: The background sounds are at least 20 decibels lower than the
  foreground speech content, with the exception of occasional sounds
  that last for only one or two seconds.

  :::: {#issue-container-generatedID-4 .note role="note"}
  ::: {#h-note-4 .note-title .marker role="heading" aria-level="5"}
  Note
  :::

  Per the definition of \"decibel,\" background sound that meets this
  requirement will be approximately four times quieter than the
  foreground speech content.
  ::::
:::::

::::::::: {#visual-presentation .section .guideline}
::: header-wrapper
#### Success Criterion 1.4.8 Visual Presentation {#x1-4-8-visual-presentation}

[](#visual-presentation){.self-link
aria-label="Permalink for Section 1.4.8"}
:::

::: doclinks
[Understanding Visual
Presentation](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
[\|]{.screenreader}\
[How to Meet Visual
Presentation](https://www.w3.org/WAI/WCAG22/quickref/#visual-presentation)
:::

(Level AAA)

For the visual presentation of [blocks of
text](#dfn-blocks-of-text "more than one sentence of text"){#ref-for-dfn-blocks-of-text-1
.internalDFN link-type="dfn"}, a
[mechanism](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-2
.internalDFN link-type="dfn"} is available to achieve the following:

- Foreground and background colors can be selected by the user.
- Width is no more than 80 characters or glyphs (40 if CJK).
- Text is not justified (aligned to both the left and the right
  margins).
- Line spacing (leading) is at least space-and-a-half within paragraphs,
  and paragraph spacing is at least 1.5 times larger than the line
  spacing.
- Text can be resized without [assistive
  technology](#dfn-assistive-technologies "hardware and/or software that acts as a user agent, or along with a mainstream user agent, to provide functionality to meet the requirements of users with disabilities that go beyond those offered by mainstream user agents"){#ref-for-dfn-assistive-technologies-3
  .internalDFN link-type="dfn"} up to 200 percent in a way that does not
  require the user to scroll horizontally to read a line of text [on a
  full-screen
  window](#dfn-on-a-full-screen-window "on the most common sized desktop/laptop display with the viewport maximized"){#ref-for-dfn-on-a-full-screen-window-1
  .internalDFN link-type="dfn"}.

:::: {#issue-container-generatedID-5 .note role="note"}
::: {#h-note-5 .note-title .marker role="heading" aria-level="5"}
Note 1
:::

Content is not required to use these values. The requirement is that a
mechanism is available for users to change these presentation aspects.
The mechanism can be provided by the browser or other user agent.
Content is not required to provide the mechanism.
::::

:::: {#issue-container-generatedID-6 .note role="note"}
::: {#h-note-6 .note-title .marker role="heading" aria-level="5"}
Note 2
:::

Writing systems for some languages use different presentation aspects to
improve readability and legibility. If a presentation aspect in this
success criterion is not used in a writing system, content in that
writing system does not need to use that presentation setting and can
conform without it. Authors are encouraged to follow guidance for
improving readability and legibility of text in their writing system.
::::
:::::::::

::::::: {#images-of-text-no-exception .section .guideline}
::: header-wrapper
#### Success Criterion 1.4.9 Images of Text (No Exception) {#x1-4-9-images-of-text-no-exception}

[](#images-of-text-no-exception){.self-link
aria-label="Permalink for Section 1.4.9"}
:::

::: doclinks
[Understanding Images of Text (No
Exception)](https://www.w3.org/WAI/WCAG22/Understanding/images-of-text-no-exception.html)
[\|]{.screenreader}\
[How to Meet Images of Text (No
Exception)](https://www.w3.org/WAI/WCAG22/quickref/#images-of-text-no-exception)
:::

(Level AAA)

[Images of
text](#dfn-images-of-text "text that has been rendered in a non-text form (e.g., an image) in order to achieve a particular visual effect"){#ref-for-dfn-images-of-text-5
.internalDFN link-type="dfn"} are only used for [pure
decoration](#dfn-pure-decoration "serving only an aesthetic purpose, providing no information, and having no functionality"){#ref-for-dfn-pure-decoration-4
.internalDFN link-type="dfn"} or where a particular presentation of
[text](#dfn-text "sequence of characters that can be programmatically determined, where the sequence is expressing something in human language"){#ref-for-dfn-text-6
.internalDFN link-type="dfn"} is
[essential](#dfn-essential "if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform"){#ref-for-dfn-essential-3
.internalDFN link-type="dfn"} to the information being conveyed.

:::: {#issue-container-generatedID-7 .note role="note"}
::: {#h-note-7 .note-title .marker role="heading" aria-level="5"}
Note
:::

Logotypes (text that is part of a logo or brand name) are considered
essential.
::::
:::::::

::::::::: {#reflow .section .guideline}
::: header-wrapper
#### Success Criterion 1.4.10 Reflow {#x1-4-10-reflow}

[](#reflow){.self-link aria-label="Permalink for Section 1.4.10"}
:::

::: doclinks
[Understanding
Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)
[\|]{.screenreader}\
[How to Meet Reflow](https://www.w3.org/WAI/WCAG22/quickref/#reflow)
:::

(Level AA)

Content can be presented without loss of information or functionality,
and without requiring scrolling in two dimensions for:

- Vertical scrolling content at a width equivalent to 320 [CSS
  pixels](#dfn-css-pixels "visual angle of about 0.0213 degrees"){#ref-for-dfn-css-pixels-1
  .internalDFN link-type="dfn"};
- Horizontal scrolling content at a height equivalent to 256 [CSS
  pixels](#dfn-css-pixels "visual angle of about 0.0213 degrees"){#ref-for-dfn-css-pixels-2
  .internalDFN link-type="dfn"}.

Except for parts of the content which require two-dimensional layout for
usage or meaning.

:::: {#issue-container-generatedID-8 .note role="note"}
::: {#h-note-8 .note-title .marker role="heading" aria-level="5"}
Note 1
:::

320 CSS pixels is equivalent to a starting
[viewport](#dfn-viewport "object in which the user agent presents content"){#ref-for-dfn-viewport-1
.internalDFN link-type="dfn"} width of 1280 CSS pixels wide at 400%
zoom. For web content which is designed to scroll horizontally (e.g.,
with vertical text), 256 CSS pixels is equivalent to a starting viewport
height of 1024 CSS pixels at 400% zoom.
::::

:::: {#issue-container-generatedID-9 .note role="note"}
::: {#h-note-9 .note-title .marker role="heading" aria-level="5"}
Note 2
:::

Examples of content which requires two-dimensional layout are images
required for understanding (such as maps and diagrams), video, games,
presentations, data tables (not individual cells), and interfaces where
it is necessary to keep toolbars in view while manipulating content. It
is acceptable to provide two-dimensional scrolling for such parts of the
content.
::::
:::::::::

::::: {#non-text-contrast .section .guideline}
::: header-wrapper
#### Success Criterion 1.4.11 Non-text Contrast {#x1-4-11-non-text-contrast}

[](#non-text-contrast){.self-link
aria-label="Permalink for Section 1.4.11"}
:::

::: doclinks
[Understanding Non-text
Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
[\|]{.screenreader}\
[How to Meet Non-text
Contrast](https://www.w3.org/WAI/WCAG22/quickref/#non-text-contrast)
:::

(Level AA)

The visual
[presentation](#dfn-presentation "rendering of the content in a form to be perceived by users"){#ref-for-dfn-presentation-2
.internalDFN link-type="dfn"} of the following have a [contrast
ratio](#dfn-contrast-ratio "(L1 + 0.05) / (L2 + 0.05), where"){#ref-for-dfn-contrast-ratio-3
.internalDFN link-type="dfn"} of at least 3:1 against adjacent color(s):

User Interface Components
: Visual information required to identify [user interface
  components](#dfn-user-interface-components "a part of the content that is perceived by users as a single control for a distinct function"){#ref-for-dfn-user-interface-components-4
  .internalDFN link-type="dfn"} and
  [states](#dfn-states "dynamic property expressing characteristics of a user interface component that may change in response to user action or automated processes"){#ref-for-dfn-states-1
  .internalDFN link-type="dfn"}, except for inactive components or where
  the appearance of the component is determined by the [user
  agent](#dfn-user-agents "any software that retrieves and presents web content for users"){#ref-for-dfn-user-agents-1
  .internalDFN link-type="dfn"} and not modified by the author;

Graphical Objects
: Parts of graphics required to understand the content, except when a
  particular presentation of graphics is
  [essential](#dfn-essential "if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform"){#ref-for-dfn-essential-4
  .internalDFN link-type="dfn"} to the information being conveyed.
:::::

::::::::: {#text-spacing .section .guideline}
::: header-wrapper
#### Success Criterion 1.4.12 Text Spacing {#x1-4-12-text-spacing}

[](#text-spacing){.self-link aria-label="Permalink for Section 1.4.12"}
:::

::: doclinks
[Understanding Text
Spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)
[\|]{.screenreader}\
[How to Meet Text
Spacing](https://www.w3.org/WAI/WCAG22/quickref/#text-spacing)
:::

(Level AA)

In content implemented using markup languages that support the following
[text](#dfn-text "sequence of characters that can be programmatically determined, where the sequence is expressing something in human language"){#ref-for-dfn-text-7
.internalDFN link-type="dfn"} [style
properties](#dfn-style-properties "property whose value determines the presentation (e.g. font, color, size, location, padding, volume, synthesized speech prosody) of content elements as they are rendered (e.g. onscreen, via loudspeaker, via braille display) by user agents"){#ref-for-dfn-style-properties-1
.internalDFN link-type="dfn"}, no loss of content or functionality
occurs by setting all of the following and by changing no other style
property:

- Line height (line spacing) to at least 1.5 times the font size;
- Spacing following paragraphs to at least 2 times the font size;
- Letter spacing (tracking) to at least 0.12 times the font size;
- Word spacing to at least 0.16 times the font size.

Exception: [Human
languages](#dfn-human-language-s "language that is spoken, written or signed (through visual or tactile means) to communicate with humans"){#ref-for-dfn-human-language-s-1
.internalDFN link-type="dfn"} and scripts that do not make use of one or
more of these text style properties in written text can conform using
only the properties that exist for that combination of language and
script.

:::: {#issue-container-generatedID-10 .note role="note"}
::: {#h-note-10 .note-title .marker role="heading" aria-level="5"}
Note 1
:::

Content is not required to use these text spacing values. The
requirement is to ensure that when a user overrides the authored text
spacing, content or functionality is not lost.
::::

:::: {#issue-container-generatedID-11 .note role="note"}
::: {#h-note-11 .note-title .marker role="heading" aria-level="5"}
Note 2
:::

Writing systems for some languages use different text spacing settings,
such as paragraph start indent. Authors are encouraged to follow locally
available guidance for improving readability and legibility of text in
their writing system.
::::
:::::::::

::::::::::: {#content-on-hover-or-focus .section .guideline}
::: header-wrapper
#### Success Criterion 1.4.13 Content on Hover or Focus {#x1-4-13-content-on-hover-or-focus}

[](#content-on-hover-or-focus){.self-link
aria-label="Permalink for Section 1.4.13"}
:::

::: doclinks
[Understanding Content on Hover or
Focus](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html)
[\|]{.screenreader}\
[How to Meet Content on Hover or
Focus](https://www.w3.org/WAI/WCAG22/quickref/#content-on-hover-or-focus)
:::

(Level AA)

Where receiving and then removing pointer hover or keyboard focus
triggers additional content to become visible and then hidden, the
following are true:

Dismissible
: A
  [mechanism](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-3
  .internalDFN link-type="dfn"} is available to dismiss the additional
  content without moving pointer hover or keyboard focus, unless the
  additional content communicates an [input
  error](#dfn-input-error "information provided by the user that is not accepted"){#ref-for-dfn-input-error-1
  .internalDFN link-type="dfn"} or does not obscure or replace other
  content;

Hoverable
: If pointer hover can trigger the additional content, then the pointer
  can be moved over the additional content without the additional
  content disappearing;

Persistent
: The additional content remains visible until the hover or focus
  trigger is removed, the user dismisses it, or its information is no
  longer valid.

Exception: The visual presentation of the additional content is
controlled by the [user
agent](#dfn-user-agents "any software that retrieves and presents web content for users"){#ref-for-dfn-user-agents-2
.internalDFN link-type="dfn"} and is not modified by the author.

:::: {#issue-container-generatedID-12 .note role="note"}
::: {#h-note-12 .note-title .marker role="heading" aria-level="5"}
Note 1
:::

Examples of additional content controlled by the user agent include
browser tooltips created through use of the [HTML]{.abbr
title="HyperText Markup Language"} [`title`
attribute](https://html.spec.whatwg.org/multipage/dom.html#the-title-attribute)
\[[HTML](#bib-html "HTML Standard"){.bibref link-type="biblio"}\].
::::

:::: {#issue-container-generatedID-13 .note role="note"}
::: {#h-note-13 .note-title .marker role="heading" aria-level="5"}
Note 2
:::

Custom tooltips, sub-menus, and other nonmodal popups that display on
hover and focus are examples of additional content covered by this
criterion.
::::

:::: {#issue-container-generatedID-14 .note role="note"}
::: {#h-note-14 .note-title .marker role="heading" aria-level="5"}
Note 3
:::

This criterion applies to content that appears in addition to the
triggering component itself. Since hidden components that are made
visible on keyboard focus (such as links used to skip to another part of
a page) do not present additional content they are not covered by this
criterion.
::::
:::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#operable .section .principle}
::: header-wrapper
## 2. Operable {#x2-operable}

[](#operable){.self-link aria-label="Permalink for Section 2."}
:::

User interface components and navigation must be operable.

::::::::::::::::::::::: {#keyboard-accessible .section .guideline}
::: header-wrapper
### Guideline 2.1 Keyboard Accessible {#x2-1-keyboard-accessible}

[](#keyboard-accessible){.self-link
aria-label="Permalink for Section 2.1"}
:::

::: doclinks
[Understanding Keyboard
Accessible](https://www.w3.org/WAI/WCAG22/Understanding/keyboard-accessible.html)
[\|]{.screenreader}\
[How to Meet Keyboard
Accessible](https://www.w3.org/WAI/WCAG22/quickref/#keyboard-accessible)
:::

Make all functionality available from a keyboard.

::::::::: {#keyboard .section .guideline}
::: header-wrapper
#### Success Criterion 2.1.1 Keyboard {#x2-1-1-keyboard}

[](#keyboard){.self-link aria-label="Permalink for Section 2.1.1"}
:::

::: doclinks
[Understanding
Keyboard](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html)
[\|]{.screenreader}\
[How to Meet Keyboard](https://www.w3.org/WAI/WCAG22/quickref/#keyboard)
:::

(Level A)

All
[functionality](#dfn-functionality "processes and outcomes achievable through user action"){#ref-for-dfn-functionality-1
.internalDFN link-type="dfn"} of the content is operable through a
[keyboard
interface](#dfn-keyboard-interface "interface used by software to obtain keystroke input"){#ref-for-dfn-keyboard-interface-1
.internalDFN link-type="dfn"} without requiring specific timings for
individual keystrokes, except where the underlying function requires
input that depends on the path of the user\'s movement and not just the
endpoints.

:::: {#issue-container-generatedID-15 .note role="note"}
::: {#h-note-15 .note-title .marker role="heading" aria-level="5"}
Note 1
:::

This exception relates to the underlying function, not the input
technique. For example, if using handwriting to enter text, the input
technique (handwriting) requires path-dependent input but the underlying
function (text input) does not.
::::

:::: {#issue-container-generatedID-16 .note role="note"}
::: {#h-note-16 .note-title .marker role="heading" aria-level="5"}
Note 2
:::

This does not forbid and should not discourage providing mouse input or
other input methods in addition to keyboard operation.
::::
:::::::::

::::::: {#no-keyboard-trap .section .guideline}
::: header-wrapper
#### Success Criterion 2.1.2 No Keyboard Trap {#x2-1-2-no-keyboard-trap}

[](#no-keyboard-trap){.self-link
aria-label="Permalink for Section 2.1.2"}
:::

::: doclinks
[Understanding No Keyboard
Trap](https://www.w3.org/WAI/WCAG22/Understanding/no-keyboard-trap.html)
[\|]{.screenreader}\
[How to Meet No Keyboard
Trap](https://www.w3.org/WAI/WCAG22/quickref/#no-keyboard-trap)
:::

(Level A)

If keyboard focus can be moved to a component of the page using a
[keyboard
interface](#dfn-keyboard-interface "interface used by software to obtain keystroke input"){#ref-for-dfn-keyboard-interface-2
.internalDFN link-type="dfn"}, then focus can be moved away from that
component using only a keyboard interface, and, if it requires more than
unmodified arrow or tab keys or other standard exit methods, the user is
advised of the method for moving focus away.

:::: {#issue-container-generatedID-17 .note role="note"}
::: {#h-note-17 .note-title .marker role="heading" aria-level="5"}
Note
:::

Since any content that does not meet this success criterion can
interfere with a user\'s ability to use the whole page, all content on
the web page (whether it is used to meet other success criteria or not)
must meet this success criterion. See [Conformance Requirement 5:
Non-Interference](#cc5).
::::
:::::::

::::: {#keyboard-no-exception .section .guideline}
::: header-wrapper
#### Success Criterion 2.1.3 Keyboard (No Exception) {#x2-1-3-keyboard-no-exception}

[](#keyboard-no-exception){.self-link
aria-label="Permalink for Section 2.1.3"}
:::

::: doclinks
[Understanding Keyboard (No
Exception)](https://www.w3.org/WAI/WCAG22/Understanding/keyboard-no-exception.html)
[\|]{.screenreader}\
[How to Meet Keyboard (No
Exception)](https://www.w3.org/WAI/WCAG22/quickref/#keyboard-no-exception)
:::

(Level AAA)

All
[functionality](#dfn-functionality "processes and outcomes achievable through user action"){#ref-for-dfn-functionality-2
.internalDFN link-type="dfn"} of the content is operable through a
[keyboard
interface](#dfn-keyboard-interface "interface used by software to obtain keystroke input"){#ref-for-dfn-keyboard-interface-3
.internalDFN link-type="dfn"} without requiring specific timings for
individual keystrokes.
:::::

::::: {#character-key-shortcuts .section .guideline}
::: header-wrapper
#### Success Criterion 2.1.4 Character Key Shortcuts {#x2-1-4-character-key-shortcuts}

[](#character-key-shortcuts){.self-link
aria-label="Permalink for Section 2.1.4"}
:::

::: doclinks
[Understanding Character Key
Shortcuts](https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts.html)
[\|]{.screenreader}\
[How to Meet Character Key
Shortcuts](https://www.w3.org/WAI/WCAG22/quickref/#character-key-shortcuts)
:::

(Level A)

If a [keyboard
shortcut](#dfn-keyboard-shortcuts "alternative means of triggering an action by the pressing of one or more keys"){#ref-for-dfn-keyboard-shortcuts-1
.internalDFN link-type="dfn"} is implemented in content using only
letter (including upper- and lower-case letters), punctuation, number,
or symbol characters, then at least one of the following is true:

Turn off
: A
  [mechanism](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-4
  .internalDFN link-type="dfn"} is available to turn the shortcut off;

Remap
: A mechanism is available to remap the shortcut to include one or more
  non-printable keyboard keys (e.g., Ctrl, Alt);

Active only on focus
: The keyboard shortcut for a [user interface
  component](#dfn-user-interface-components "a part of the content that is perceived by users as a single control for a distinct function"){#ref-for-dfn-user-interface-components-5
  .internalDFN link-type="dfn"} is only active when that component has
  focus.
:::::
:::::::::::::::::::::::

::::::::::::::::::::::::::::::::::: {#enough-time .section .guideline}
::: header-wrapper
### Guideline 2.2 Enough Time {#x2-2-enough-time}

[](#enough-time){.self-link aria-label="Permalink for Section 2.2"}
:::

::: doclinks
[Understanding Enough
Time](https://www.w3.org/WAI/WCAG22/Understanding/enough-time.html)
[\|]{.screenreader}\
[How to Meet Enough
Time](https://www.w3.org/WAI/WCAG22/quickref/#enough-time)
:::

Provide users enough time to read and use content.

::::::: {#timing-adjustable .section .guideline}
::: header-wrapper
#### Success Criterion 2.2.1 Timing Adjustable {#x2-2-1-timing-adjustable}

[](#timing-adjustable){.self-link
aria-label="Permalink for Section 2.2.1"}
:::

::: doclinks
[Understanding Timing
Adjustable](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html)
[\|]{.screenreader}\
[How to Meet Timing
Adjustable](https://www.w3.org/WAI/WCAG22/quickref/#timing-adjustable)
:::

(Level A)

For each time limit that is set by the content, at least one of the
following is true:

Turn off

: The user is allowed to turn off the time limit before encountering it;
  or

Adjust

: The user is allowed to adjust the time limit before encountering it
  over a wide range that is at least ten times the length of the default
  setting; or

Extend

: The user is warned before time expires and given at least 20 seconds
  to extend the time limit with a simple action (for example, \"press
  the space bar\"), and the user is allowed to extend the time limit at
  least ten times; or

Real-time Exception

: The time limit is a required part of a [real-time
  event](#dfn-real-time-events "event that a) occurs at the same time as the viewing and b) is not completely generated by the content"){#ref-for-dfn-real-time-events-1
  .internalDFN link-type="dfn"} (for example, an auction), and no
  alternative to the time limit is possible; or

Essential Exception

: The time limit is
  [essential](#dfn-essential "if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform"){#ref-for-dfn-essential-5
  .internalDFN link-type="dfn"} and extending it would invalidate the
  activity; or

20 Hour Exception

: The time limit is longer than 20 hours.

:::: {#issue-container-generatedID-18 .note role="note"}
::: {#h-note-18 .note-title .marker role="heading" aria-level="5"}
Note
:::

This success criterion helps ensure that users can complete tasks
without unexpected changes in content or context that are a result of a
time limit. This success criterion should be considered in conjunction
with [Success Criterion 3.2.1](#on-focus), which puts limits on changes
of content or context as a result of user action.
::::
:::::::

::::::::::::: {#pause-stop-hide .section .guideline}
::: header-wrapper
#### Success Criterion 2.2.2 Pause, Stop, Hide {#x2-2-2-pause-stop-hide}

[](#pause-stop-hide){.self-link
aria-label="Permalink for Section 2.2.2"}
:::

::: doclinks
[Understanding Pause, Stop,
Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)
[\|]{.screenreader}\
[How to Meet Pause, Stop,
Hide](https://www.w3.org/WAI/WCAG22/quickref/#pause-stop-hide)
:::

(Level A)

For moving,
[blinking](#dfn-blinking "switch back and forth between two visual states in a way that is meant to draw attention"){#ref-for-dfn-blinking-1
.internalDFN link-type="dfn"}, scrolling, or auto-updating information,
all of the following are true:

Moving, blinking, scrolling

: For any moving, blinking or scrolling information that (1) starts
  automatically, (2) lasts more than five seconds, and (3) is presented
  in parallel with other content, there is a
  [mechanism](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-5
  .internalDFN link-type="dfn"} for the user to
  [pause](#dfn-pause "stopped by user request and not resumed until requested by user"){#ref-for-dfn-pause-2
  .internalDFN link-type="dfn"}, stop, or hide it unless the movement,
  blinking, or scrolling is part of an activity where it is
  [essential](#dfn-essential "if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform"){#ref-for-dfn-essential-6
  .internalDFN link-type="dfn"}; and

Auto-updating

: For any auto-updating information that (1) starts automatically
  and (2) is presented in parallel with other content, there is a
  mechanism for the user to pause, stop, or hide it or to control the
  frequency of the update unless the auto-updating is part of an
  activity where it is essential.

:::: {#issue-container-generatedID-19 .note role="note"}
::: {#h-note-19 .note-title .marker role="heading" aria-level="5"}
Note 1
:::

For requirements related to flickering or flashing content, refer to
[Guideline 2.3](#seizures-and-physical-reactions).
::::

:::: {#issue-container-generatedID-20 .note role="note"}
::: {#h-note-20 .note-title .marker role="heading" aria-level="5"}
Note 2
:::

Since any content that does not meet this success criterion can
interfere with a user\'s ability to use the whole page, all content on
the web page (whether it is used to meet other success criteria or not)
must meet this success criterion. See [Conformance Requirement 5:
Non-Interference](#cc5).
::::

:::: {#issue-container-generatedID-21 .note role="note"}
::: {#h-note-21 .note-title .marker role="heading" aria-level="5"}
Note 3
:::

Content that is updated periodically by software or that is streamed to
the user agent is not required to preserve or present information that
is generated or received between the initiation of the pause and
resuming presentation, as this may not be technically possible, and in
many situations could be misleading to do so.
::::

:::: {#issue-container-generatedID-22 .note role="note"}
::: {#h-note-22 .note-title .marker role="heading" aria-level="5"}
Note 4
:::

An animation that occurs as part of a preload phase or similar situation
can be considered essential if interaction cannot occur during that
phase for all users and if not indicating progress could confuse users
or cause them to think that content was frozen or broken.
::::
:::::::::::::

::::: {#no-timing .section .guideline}
::: header-wrapper
#### Success Criterion 2.2.3 No Timing {#x2-2-3-no-timing}

[](#no-timing){.self-link aria-label="Permalink for Section 2.2.3"}
:::

::: doclinks
[Understanding No
Timing](https://www.w3.org/WAI/WCAG22/Understanding/no-timing.html)
[\|]{.screenreader}\
[How to Meet No
Timing](https://www.w3.org/WAI/WCAG22/quickref/#no-timing)
:::

(Level AAA)

Timing is not an
[essential](#dfn-essential "if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform"){#ref-for-dfn-essential-7
.internalDFN link-type="dfn"} part of the event or activity presented by
the content, except for non-interactive [synchronized
media](#dfn-synchronized-media "audio or video synchronized with another format for presenting information and/or with time-based interactive components, unless the media is a media alternative for text that is clearly labeled as such"){#ref-for-dfn-synchronized-media-8
.internalDFN link-type="dfn"} and [real-time
events](#dfn-real-time-events "event that a) occurs at the same time as the viewing and b) is not completely generated by the content"){#ref-for-dfn-real-time-events-2
.internalDFN link-type="dfn"}.
:::::

::::: {#interruptions .section .guideline}
::: header-wrapper
#### Success Criterion 2.2.4 Interruptions {#x2-2-4-interruptions}

[](#interruptions){.self-link aria-label="Permalink for Section 2.2.4"}
:::

::: doclinks
[Understanding
Interruptions](https://www.w3.org/WAI/WCAG22/Understanding/interruptions.html)
[\|]{.screenreader}\
[How to Meet
Interruptions](https://www.w3.org/WAI/WCAG22/quickref/#interruptions)
:::

(Level AAA)

Interruptions can be postponed or suppressed by the user, except
interruptions involving an
[emergency](#dfn-emergency "a sudden, unexpected situation or occurrence that requires immediate action to preserve health, safety, or property"){#ref-for-dfn-emergency-1
.internalDFN link-type="dfn"}.
:::::

::::: {#re-authenticating .section .guideline}
::: header-wrapper
#### Success Criterion 2.2.5 Re-authenticating {#x2-2-5-re-authenticating}

[](#re-authenticating){.self-link
aria-label="Permalink for Section 2.2.5"}
:::

::: doclinks
[Understanding
Re-authenticating](https://www.w3.org/WAI/WCAG22/Understanding/re-authenticating.html)
[\|]{.screenreader}\
[How to Meet
Re-authenticating](https://www.w3.org/WAI/WCAG22/quickref/#re-authenticating)
:::

(Level AAA)

When an authenticated session expires, the user can continue the
activity without loss of data after re-authenticating.
:::::

::::::: {#timeouts .section .guideline}
::: header-wrapper
#### Success Criterion 2.2.6 Timeouts {#x2-2-6-timeouts}

[](#timeouts){.self-link aria-label="Permalink for Section 2.2.6"}
:::

::: doclinks
[Understanding
Timeouts](https://www.w3.org/WAI/WCAG22/Understanding/timeouts.html)
[\|]{.screenreader}\
[How to Meet Timeouts](https://www.w3.org/WAI/WCAG22/quickref/#timeouts)
:::

(Level AAA)

Users are warned of the duration of any [user
inactivity](#dfn-user-inactivity "any continuous period of time where no user actions occur"){#ref-for-dfn-user-inactivity-1
.internalDFN link-type="dfn"} that could cause data loss, unless the
data is preserved for more than 20 hours when the user does not take any
actions.

:::: {#issue-container-generatedID-23 .note role="note"}
::: {#h-note-23 .note-title .marker role="heading" aria-level="5"}
Note
:::

Privacy regulations may require explicit user consent before user
identification has been authenticated and before user data is preserved.
In cases where the user is a minor, explicit consent may not be
solicited in most jurisdictions, countries or regions. Consultation with
privacy professionals and legal counsel is advised when considering data
preservation as an approach to satisfy this success criterion.
::::
:::::::
:::::::::::::::::::::::::::::::::::

:::::::::::::::: {#seizures-and-physical-reactions .section .guideline}
::: header-wrapper
### Guideline 2.3 Seizures and Physical Reactions {#x2-3-seizures-and-physical-reactions}

[](#seizures-and-physical-reactions){.self-link
aria-label="Permalink for Section 2.3"}
:::

::: doclinks
[Understanding Seizures and Physical
Reactions](https://www.w3.org/WAI/WCAG22/Understanding/seizures-and-physical-reactions.html)
[\|]{.screenreader}\
[How to Meet Seizures and Physical
Reactions](https://www.w3.org/WAI/WCAG22/quickref/#seizures-and-physical-reactions)
:::

Do not design content in a way that is known to cause seizures or
physical reactions.

::::::: {#three-flashes-or-below-threshold .section .guideline}
::: header-wrapper
#### Success Criterion 2.3.1 Three Flashes or Below Threshold {#x2-3-1-three-flashes-or-below-threshold}

[](#three-flashes-or-below-threshold){.self-link
aria-label="Permalink for Section 2.3.1"}
:::

::: doclinks
[Understanding Three Flashes or Below
Threshold](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)
[\|]{.screenreader}\
[How to Meet Three Flashes or Below
Threshold](https://www.w3.org/WAI/WCAG22/quickref/#three-flashes-or-below-threshold)
:::

(Level A)

[Web
pages](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-1
.internalDFN link-type="dfn"} do not contain anything that flashes more
than three times in any one second period, or the
[flash](#dfn-flashes "a pair of opposing changes in relative luminance that can cause seizures in some people if it is large enough and in the right frequency range"){#ref-for-dfn-flashes-1
.internalDFN link-type="dfn"} is below the [general flash and red flash
thresholds](#dfn-general-flash-and-red-flash-thresholds "a flash or rapidly changing image sequence is below the threshold (i.e., content passes) if any of the following are true:"){#ref-for-dfn-general-flash-and-red-flash-thresholds-1
.internalDFN link-type="dfn"}.

:::: {#issue-container-generatedID-24 .note role="note"}
::: {#h-note-24 .note-title .marker role="heading" aria-level="5"}
Note
:::

Since any content that does not meet this success criterion can
interfere with a user\'s ability to use the whole page, all content on
the web page (whether it is used to meet other success criteria or not)
must meet this success criterion. See [Conformance Requirement 5:
Non-Interference](#cc5).
::::
:::::::

::::: {#three-flashes .section .guideline}
::: header-wrapper
#### Success Criterion 2.3.2 Three Flashes {#x2-3-2-three-flashes}

[](#three-flashes){.self-link aria-label="Permalink for Section 2.3.2"}
:::

::: doclinks
[Understanding Three
Flashes](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes.html)
[\|]{.screenreader}\
[How to Meet Three
Flashes](https://www.w3.org/WAI/WCAG22/quickref/#three-flashes)
:::

(Level AAA)

[Web
pages](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-2
.internalDFN link-type="dfn"} do not contain anything that
[flashes](#dfn-flashes "a pair of opposing changes in relative luminance that can cause seizures in some people if it is large enough and in the right frequency range"){#ref-for-dfn-flashes-2
.internalDFN link-type="dfn"} more than three times in any one second
period.
:::::

::::: {#animation-from-interactions .section .guideline}
::: header-wrapper
#### Success Criterion 2.3.3 Animation from Interactions {#x2-3-3-animation-from-interactions}

[](#animation-from-interactions){.self-link
aria-label="Permalink for Section 2.3.3"}
:::

::: doclinks
[Understanding Animation from
Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)
[\|]{.screenreader}\
[How to Meet Animation from
Interactions](https://www.w3.org/WAI/WCAG22/quickref/#animation-from-interactions)
:::

(Level AAA)

[Motion
animation](#dfn-motion-animation "addition of steps between conditions to create the illusion of movement or to give a sense of a smooth transition"){#ref-for-dfn-motion-animation-1
.internalDFN link-type="dfn"} triggered by interaction can be disabled,
unless the animation is
[essential](#dfn-essential "if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform"){#ref-for-dfn-essential-8
.internalDFN link-type="dfn"} to the functionality or the information
being conveyed.
:::::
::::::::::::::::

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#navigable .section .guideline}
::: header-wrapper
### Guideline 2.4 Navigable {#x2-4-navigable}

[](#navigable){.self-link aria-label="Permalink for Section 2.4"}
:::

::: doclinks
[Understanding
Navigable](https://www.w3.org/WAI/WCAG22/Understanding/navigable.html)
[\|]{.screenreader}\
[How to Meet
Navigable](https://www.w3.org/WAI/WCAG22/quickref/#navigable)
:::

Provide ways to help users navigate, find content, and determine where
they are.

::::: {#bypass-blocks .section .guideline}
::: header-wrapper
#### Success Criterion 2.4.1 Bypass Blocks {#x2-4-1-bypass-blocks}

[](#bypass-blocks){.self-link aria-label="Permalink for Section 2.4.1"}
:::

::: doclinks
[Understanding Bypass
Blocks](https://www.w3.org/WAI/WCAG22/Understanding/bypass-blocks.html)
[\|]{.screenreader}\
[How to Meet Bypass
Blocks](https://www.w3.org/WAI/WCAG22/quickref/#bypass-blocks)
:::

(Level A)

A
[mechanism](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-6
.internalDFN link-type="dfn"} is available to bypass blocks of content
that are repeated on multiple [web
pages](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-3
.internalDFN link-type="dfn"}.
:::::

::::: {#page-titled .section .guideline}
::: header-wrapper
#### Success Criterion 2.4.2 Page Titled {#x2-4-2-page-titled}

[](#page-titled){.self-link aria-label="Permalink for Section 2.4.2"}
:::

::: doclinks
[Understanding Page
Titled](https://www.w3.org/WAI/WCAG22/Understanding/page-titled.html)
[\|]{.screenreader}\
[How to Meet Page
Titled](https://www.w3.org/WAI/WCAG22/quickref/#page-titled)
:::

(Level A)

[Web
pages](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-4
.internalDFN link-type="dfn"} have titles that describe topic or
purpose.
:::::

::::: {#focus-order .section .guideline}
::: header-wrapper
#### Success Criterion 2.4.3 Focus Order {#x2-4-3-focus-order}

[](#focus-order){.self-link aria-label="Permalink for Section 2.4.3"}
:::

::: doclinks
[Understanding Focus
Order](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html)
[\|]{.screenreader}\
[How to Meet Focus
Order](https://www.w3.org/WAI/WCAG22/quickref/#focus-order)
:::

(Level A)

If a [web
page](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-5
.internalDFN link-type="dfn"} can be [navigated
sequentially](#dfn-navigated-sequentially "navigated in the order defined for advancing focus (from one element to the next) using a keyboard interface"){#ref-for-dfn-navigated-sequentially-1
.internalDFN link-type="dfn"} and the navigation sequences affect
meaning or operation, focusable components receive focus in an order
that preserves meaning and operability.
:::::

::::: {#link-purpose-in-context .section .guideline}
::: header-wrapper
#### Success Criterion 2.4.4 Link Purpose (In Context) {#x2-4-4-link-purpose-in-context}

[](#link-purpose-in-context){.self-link
aria-label="Permalink for Section 2.4.4"}
:::

::: doclinks
[Understanding Link Purpose (In
Context)](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html)
[\|]{.screenreader}\
[How to Meet Link Purpose (In
Context)](https://www.w3.org/WAI/WCAG22/quickref/#link-purpose-in-context)
:::

(Level A)

The [purpose of each
link](#dfn-purpose-of-each-link "nature of the result obtained by activating a hyperlink"){#ref-for-dfn-purpose-of-each-link-1
.internalDFN link-type="dfn"} can be determined from the link text alone
or from the link text together with its [programmatically determined
link
context](#dfn-programmatically-determined-link-context "additional information that can be programmatically determined from relationships with a link, combined with the link text, and presented to users in different modalities"){#ref-for-dfn-programmatically-determined-link-context-1
.internalDFN link-type="dfn"}, except where the purpose of the link
would be [ambiguous to users in
general](#dfn-ambiguous-to-users-in-general "the purpose cannot be determined from the link and all information of the web page presented to the user simultaneously with the link (i.e., readers without disabilities would not know what a link would do until they activated it)"){#ref-for-dfn-ambiguous-to-users-in-general-1
.internalDFN link-type="dfn"}.
:::::

::::: {#multiple-ways .section .guideline}
::: header-wrapper
#### Success Criterion 2.4.5 Multiple Ways {#x2-4-5-multiple-ways}

[](#multiple-ways){.self-link aria-label="Permalink for Section 2.4.5"}
:::

::: doclinks
[Understanding Multiple
Ways](https://www.w3.org/WAI/WCAG22/Understanding/multiple-ways.html)
[\|]{.screenreader}\
[How to Meet Multiple
Ways](https://www.w3.org/WAI/WCAG22/quickref/#multiple-ways)
:::

(Level AA)

More than one way is available to locate a [web
page](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-6
.internalDFN link-type="dfn"} within a [set of web
pages](#dfn-set-of-web-pages "collection of web pages that share a common purpose and that are created by the same author, group or organization"){#ref-for-dfn-set-of-web-pages-1
.internalDFN link-type="dfn"} except where the web page is the result
of, or a step in, a
[process](#dfn-processes "series of user actions where each action is required in order to complete an activity"){#ref-for-dfn-processes-1
.internalDFN link-type="dfn"}.
:::::

::::: {#headings-and-labels .section .guideline}
::: header-wrapper
#### Success Criterion 2.4.6 Headings and Labels {#x2-4-6-headings-and-labels}

[](#headings-and-labels){.self-link
aria-label="Permalink for Section 2.4.6"}
:::

::: doclinks
[Understanding Headings and
Labels](https://www.w3.org/WAI/WCAG22/Understanding/headings-and-labels.html)
[\|]{.screenreader}\
[How to Meet Headings and
Labels](https://www.w3.org/WAI/WCAG22/quickref/#headings-and-labels)
:::

(Level AA)

Headings and
[labels](#dfn-labels "text or other component with a text alternative that is presented to a user to identify a component within web content"){#ref-for-dfn-labels-1
.internalDFN link-type="dfn"} describe topic or purpose.
:::::

::::: {#focus-visible .section .guideline}
::: header-wrapper
#### Success Criterion 2.4.7 Focus Visible {#x2-4-7-focus-visible}

[](#focus-visible){.self-link aria-label="Permalink for Section 2.4.7"}
:::

::: doclinks
[Understanding Focus
Visible](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html)
[\|]{.screenreader}\
[How to Meet Focus
Visible](https://www.w3.org/WAI/WCAG22/quickref/#focus-visible)
:::

(Level AA)

Any keyboard operable user interface has a mode of operation where the
keyboard [focus
indicator](#dfn-focus-indicator "New"){#ref-for-dfn-focus-indicator-1
.internalDFN link-type="dfn"} is visible.
:::::

::::: {#location .section .guideline}
::: header-wrapper
#### Success Criterion 2.4.8 Location {#x2-4-8-location}

[](#location){.self-link aria-label="Permalink for Section 2.4.8"}
:::

::: doclinks
[Understanding
Location](https://www.w3.org/WAI/WCAG22/Understanding/location.html)
[\|]{.screenreader}\
[How to Meet Location](https://www.w3.org/WAI/WCAG22/quickref/#location)
:::

(Level AAA)

Information about the user\'s location within a [set of web
pages](#dfn-set-of-web-pages "collection of web pages that share a common purpose and that are created by the same author, group or organization"){#ref-for-dfn-set-of-web-pages-2
.internalDFN link-type="dfn"} is available.
:::::

::::: {#link-purpose-link-only .section .guideline}
::: header-wrapper
#### Success Criterion 2.4.9 Link Purpose (Link Only) {#x2-4-9-link-purpose-link-only}

[](#link-purpose-link-only){.self-link
aria-label="Permalink for Section 2.4.9"}
:::

::: doclinks
[Understanding Link Purpose (Link
Only)](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-link-only.html)
[\|]{.screenreader}\
[How to Meet Link Purpose (Link
Only)](https://www.w3.org/WAI/WCAG22/quickref/#link-purpose-link-only)
:::

(Level AAA)

A
[mechanism](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-7
.internalDFN link-type="dfn"} is available to allow the [purpose of each
link](#dfn-purpose-of-each-link "nature of the result obtained by activating a hyperlink"){#ref-for-dfn-purpose-of-each-link-2
.internalDFN link-type="dfn"} to be identified from link text alone,
except where the purpose of the link would be [ambiguous to users in
general](#dfn-ambiguous-to-users-in-general "the purpose cannot be determined from the link and all information of the web page presented to the user simultaneously with the link (i.e., readers without disabilities would not know what a link would do until they activated it)"){#ref-for-dfn-ambiguous-to-users-in-general-2
.internalDFN link-type="dfn"}.
:::::

::::::::: {#section-headings .section .guideline}
::: header-wrapper
#### Success Criterion 2.4.10 Section Headings {#x2-4-10-section-headings}

[](#section-headings){.self-link
aria-label="Permalink for Section 2.4.10"}
:::

::: doclinks
[Understanding Section
Headings](https://www.w3.org/WAI/WCAG22/Understanding/section-headings.html)
[\|]{.screenreader}\
[How to Meet Section
Headings](https://www.w3.org/WAI/WCAG22/quickref/#section-headings)
:::

(Level AAA)

[Section](#dfn-section "a self-contained portion of written content that deals with one or more related topics or thoughts"){#ref-for-dfn-section-1
.internalDFN link-type="dfn"} headings are used to organize the content.

:::: {#issue-container-generatedID-25 .note role="note"}
::: {#h-note-25 .note-title .marker role="heading" aria-level="5"}
Note 1
:::

\"Heading\" is used in its general sense and includes titles and other
ways to add a heading to different types of content.
::::

:::: {#issue-container-generatedID-26 .note role="note"}
::: {#h-note-26 .note-title .marker role="heading" aria-level="5"}
Note 2
:::

This success criterion covers sections within writing, not [user
interface
components](#dfn-user-interface-components "a part of the content that is perceived by users as a single control for a distinct function"){#ref-for-dfn-user-interface-components-6
.internalDFN link-type="dfn"}. User interface components are covered
under [Success Criterion 4.1.2](#name-role-value).
::::
:::::::::

::::::::: {#focus-not-obscured-minimum .section .guideline}
::: header-wrapper
#### Success Criterion 2.4.11 Focus Not Obscured (Minimum) {#x2-4-11-focus-not-obscured-minimum}

[](#focus-not-obscured-minimum){.self-link
aria-label="Permalink for Section 2.4.11"}
:::

::: doclinks
[Understanding Focus Not Obscured
(Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html)
[\|]{.screenreader}\
[How to Meet Focus Not Obscured
(Minimum)](https://www.w3.org/WAI/WCAG22/quickref/#focus-not-obscured-minimum)
:::

(Level AA)

New

When a [user interface
component](#dfn-user-interface-components "a part of the content that is perceived by users as a single control for a distinct function"){#ref-for-dfn-user-interface-components-7
.internalDFN link-type="dfn"} receives keyboard focus, the component is
not entirely hidden due to author-created content.

:::: {#issue-container-generatedID-27 .note role="note"}
::: {#h-note-27 .note-title .marker role="heading" aria-level="5"}
Note 1
:::

Where content in a configurable interface can be repositioned by the
user, then only the initial positions of user-movable content are
considered for testing and conformance of this success criterion.
::::

:::: {#issue-container-generatedID-28 .note role="note"}
::: {#h-note-28 .note-title .marker role="heading" aria-level="5"}
Note 2
:::

Content opened by the *user* may obscure the component receiving focus.
If the user can reveal the focused component without advancing the
keyboard focus, the component with focus is not considered visually
hidden due to author-created content.
::::
:::::::::

::::: {#focus-not-obscured-enhanced .section .guideline}
::: header-wrapper
#### Success Criterion 2.4.12 Focus Not Obscured (Enhanced) {#x2-4-12-focus-not-obscured-enhanced}

[](#focus-not-obscured-enhanced){.self-link
aria-label="Permalink for Section 2.4.12"}
:::

::: doclinks
[Understanding Focus Not Obscured
(Enhanced)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-enhanced.html)
[\|]{.screenreader}\
[How to Meet Focus Not Obscured
(Enhanced)](https://www.w3.org/WAI/WCAG22/quickref/#focus-not-obscured-enhanced)
:::

(Level AAA)

New

When a [user interface
component](#dfn-user-interface-components "a part of the content that is perceived by users as a single control for a distinct function"){#ref-for-dfn-user-interface-components-8
.internalDFN link-type="dfn"} receives keyboard focus, no part of the
component is hidden by author-created content.
:::::

::::::::::: {#focus-appearance .section .guideline}
::: header-wrapper
#### Success Criterion 2.4.13 Focus Appearance {#x2-4-13-focus-appearance}

[](#focus-appearance){.self-link
aria-label="Permalink for Section 2.4.13"}
:::

::: doclinks
[Understanding Focus
Appearance](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html)
[\|]{.screenreader}\
[How to Meet Focus
Appearance](https://www.w3.org/WAI/WCAG22/quickref/#focus-appearance)
:::

(Level AAA)

New

When the keyboard [focus
indicator](#dfn-focus-indicator "New"){#ref-for-dfn-focus-indicator-2
.internalDFN link-type="dfn"} is visible, an area of the focus indicator
meets all the following:

- is at least as large as the area of a 2 [CSS
  pixel](#dfn-css-pixels "visual angle of about 0.0213 degrees"){#ref-for-dfn-css-pixels-3
  .internalDFN link-type="dfn"} thick
  [perimeter](#dfn-perimeter "New"){#ref-for-dfn-perimeter-1
  .internalDFN link-type="dfn"} of the unfocused component or
  sub-component, and
- has a contrast ratio of at least 3:1 between the same pixels in the
  focused and unfocused states.

Exceptions:

- The focus indicator is determined by the [user
  agent](#dfn-user-agents "any software that retrieves and presents web content for users"){#ref-for-dfn-user-agents-3
  .internalDFN link-type="dfn"} and cannot be adjusted by the author, or
- The focus indicator and the indicator\'s background color are not
  modified by the author.

:::: {#issue-container-generatedID-29 .note role="note"}
::: {#h-note-29 .note-title .marker role="heading" aria-level="5"}
Note 1
:::

What is perceived as the user interface component or sub-component (to
determine the perimeter) depends on its visual
[presentation](#dfn-presentation "rendering of the content in a form to be perceived by users"){#ref-for-dfn-presentation-3
.internalDFN link-type="dfn"}. The visual presentation includes the
component\'s visible
[content](#dfn-content "information and sensory experience to be communicated to the user by means of a user agent, including code or markup that defines the content's structure, presentation, and interactions"){#ref-for-dfn-content-1
.internalDFN link-type="dfn"}, border, and component-specific
background. It does not include shadow and glow effects outside the
component\'s content, background, or border.
::::

:::: {#issue-container-generatedID-30 .note role="note"}
::: {#h-note-30 .note-title .marker role="heading" aria-level="5"}
Note 2
:::

Examples of sub-components that may receive a focus indicator are menu
items in an opened drop-down menu, or focusable cells in a grid.
::::

:::: {#issue-container-generatedID-31 .note role="note"}
::: {#h-note-31 .note-title .marker role="heading" aria-level="5"}
Note 3
:::

Contrast calculations can be based on colors defined within the
[technology](#dfn-technologies "mechanism for encoding instructions to be rendered, played or executed by user agents"){#ref-for-dfn-technologies-1
.internalDFN link-type="dfn"} (such as [HTML]{.abbr
title="HyperText Markup Language"}, CSS, and SVG). Pixels modified by
user agent resolution enhancements and anti-aliasing can be ignored.
::::
:::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::::::::: {#input-modalities .section .guideline}
::: header-wrapper
### Guideline 2.5 Input Modalities {#x2-5-input-modalities}

[](#input-modalities){.self-link aria-label="Permalink for Section 2.5"}
:::

::: doclinks
[Understanding Input
Modalities](https://www.w3.org/WAI/WCAG22/Understanding/input-modalities.html)
[\|]{.screenreader}\
[How to Meet Input
Modalities](https://www.w3.org/WAI/WCAG22/quickref/#input-modalities)
:::

Make it easier for users to operate functionality through various inputs
beyond keyboard.

::::::: {#pointer-gestures .section .guideline}
::: header-wrapper
#### Success Criterion 2.5.1 Pointer Gestures {#x2-5-1-pointer-gestures}

[](#pointer-gestures){.self-link
aria-label="Permalink for Section 2.5.1"}
:::

::: doclinks
[Understanding Pointer
Gestures](https://www.w3.org/WAI/WCAG22/Understanding/pointer-gestures.html)
[\|]{.screenreader}\
[How to Meet Pointer
Gestures](https://www.w3.org/WAI/WCAG22/quickref/#pointer-gestures)
:::

(Level A)

All
[functionality](#dfn-functionality "processes and outcomes achievable through user action"){#ref-for-dfn-functionality-3
.internalDFN link-type="dfn"} that uses multipoint or path-based
gestures for operation can be operated with a [single
pointer](#dfn-single-pointer "an input modality that only targets a single point on the page/screen at a time – such as a mouse, single finger on a touch screen, or stylus."){#ref-for-dfn-single-pointer-1
.internalDFN link-type="dfn"} without a path-based gesture, unless a
multipoint or path-based gesture is
[essential](#dfn-essential "if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform"){#ref-for-dfn-essential-9
.internalDFN link-type="dfn"}.

:::: {#issue-container-generatedID-32 .note role="note"}
::: {#h-note-32 .note-title .marker role="heading" aria-level="5"}
Note
:::

This requirement applies to web content that interprets pointer actions
(i.e., this does not apply to actions that are required to operate the
user agent or assistive technology).
::::
:::::::

::::::::: {#pointer-cancellation .section .guideline}
::: header-wrapper
#### Success Criterion 2.5.2 Pointer Cancellation {#x2-5-2-pointer-cancellation}

[](#pointer-cancellation){.self-link
aria-label="Permalink for Section 2.5.2"}
:::

::: doclinks
[Understanding Pointer
Cancellation](https://www.w3.org/WAI/WCAG22/Understanding/pointer-cancellation.html)
[\|]{.screenreader}\
[How to Meet Pointer
Cancellation](https://www.w3.org/WAI/WCAG22/quickref/#pointer-cancellation)
:::

(Level A)

For
[functionality](#dfn-functionality "processes and outcomes achievable through user action"){#ref-for-dfn-functionality-4
.internalDFN link-type="dfn"} that can be operated using a [single
pointer](#dfn-single-pointer "an input modality that only targets a single point on the page/screen at a time – such as a mouse, single finger on a touch screen, or stylus."){#ref-for-dfn-single-pointer-2
.internalDFN link-type="dfn"}, at least one of the following is true:

No Down-Event
: The
  [down-event](#dfn-down-event "platform event that occurs when the trigger stimulus of a pointer is depressed"){#ref-for-dfn-down-event-1
  .internalDFN link-type="dfn"} of the pointer is not used to execute
  any part of the function;

Abort or Undo
: Completion of the function is on the
  [up-event](#dfn-up-event "platform event that occurs when the trigger stimulus of a pointer is released"){#ref-for-dfn-up-event-1
  .internalDFN link-type="dfn"}, and a
  [mechanism](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-8
  .internalDFN link-type="dfn"} is available to abort the function
  before completion or to undo the function after completion;

Up Reversal
: The up-event reverses any outcome of the preceding down-event;

Essential
: Completing the function on the down-event is
  [essential](#dfn-essential "if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform"){#ref-for-dfn-essential-10
  .internalDFN link-type="dfn"}.

:::: {#issue-container-generatedID-33 .note role="note"}
::: {#h-note-33 .note-title .marker role="heading" aria-level="5"}
Note 1
:::

Functions that emulate a keyboard or numeric keypad key press are
considered essential.
::::

:::: {#issue-container-generatedID-34 .note role="note"}
::: {#h-note-34 .note-title .marker role="heading" aria-level="5"}
Note 2
:::

This requirement applies to web content that interprets pointer actions
(i.e., this does not apply to actions that are required to operate the
user agent or assistive technology).
::::
:::::::::

::::::: {#label-in-name .section .guideline}
::: header-wrapper
#### Success Criterion 2.5.3 Label in Name {#x2-5-3-label-in-name}

[](#label-in-name){.self-link aria-label="Permalink for Section 2.5.3"}
:::

::: doclinks
[Understanding Label in
Name](https://www.w3.org/WAI/WCAG22/Understanding/label-in-name.html)
[\|]{.screenreader}\
[How to Meet Label in
Name](https://www.w3.org/WAI/WCAG22/quickref/#label-in-name)
:::

(Level A)

For [user interface
components](#dfn-user-interface-components "a part of the content that is perceived by users as a single control for a distinct function"){#ref-for-dfn-user-interface-components-9
.internalDFN link-type="dfn"} with
[labels](#dfn-labels "text or other component with a text alternative that is presented to a user to identify a component within web content"){#ref-for-dfn-labels-2
.internalDFN link-type="dfn"} that include
[text](#dfn-text "sequence of characters that can be programmatically determined, where the sequence is expressing something in human language"){#ref-for-dfn-text-8
.internalDFN link-type="dfn"} or [images of
text](#dfn-images-of-text "text that has been rendered in a non-text form (e.g., an image) in order to achieve a particular visual effect"){#ref-for-dfn-images-of-text-6
.internalDFN link-type="dfn"}, the
[name](#dfn-name "text by which software can identify a component within web content to the user"){#ref-for-dfn-name-2
.internalDFN link-type="dfn"} contains the text that is presented
visually.

:::: {#issue-container-generatedID-35 .note role="note"}
::: {#h-note-35 .note-title .marker role="heading" aria-level="5"}
Note
:::

A best practice is to have the text of the label at the start of the
name.
::::
:::::::

::::: {#motion-actuation .section .guideline}
::: header-wrapper
#### Success Criterion 2.5.4 Motion Actuation {#x2-5-4-motion-actuation}

[](#motion-actuation){.self-link
aria-label="Permalink for Section 2.5.4"}
:::

::: doclinks
[Understanding Motion
Actuation](https://www.w3.org/WAI/WCAG22/Understanding/motion-actuation.html)
[\|]{.screenreader}\
[How to Meet Motion
Actuation](https://www.w3.org/WAI/WCAG22/quickref/#motion-actuation)
:::

(Level A)

[Functionality](#dfn-functionality "processes and outcomes achievable through user action"){#ref-for-dfn-functionality-5
.internalDFN link-type="dfn"} that can be operated by device motion or
user motion can also be operated by [user interface
components](#dfn-user-interface-components "a part of the content that is perceived by users as a single control for a distinct function"){#ref-for-dfn-user-interface-components-10
.internalDFN link-type="dfn"} and responding to the motion can be
disabled to prevent accidental actuation, except when:

Supported Interface
: The motion is used to operate functionality through an [accessibility
  supported](#dfn-accessibility-supported "supported by users' assistive technologies as well as the accessibility features in browsers and other user agents"){#ref-for-dfn-accessibility-supported-1
  .internalDFN link-type="dfn"} interface;

Essential
: The motion is
  [essential](#dfn-essential "if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform"){#ref-for-dfn-essential-11
  .internalDFN link-type="dfn"} for the function and doing so would
  invalidate the activity.
:::::

::::: {#target-size-enhanced .section .guideline}
::: header-wrapper
#### Success Criterion 2.5.5 Target Size (Enhanced) {#x2-5-5-target-size-enhanced}

[](#target-size-enhanced){.self-link
aria-label="Permalink for Section 2.5.5"}
:::

::: doclinks
[Understanding Target Size
(Enhanced)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html)
[\|]{.screenreader}\
[How to Meet Target Size
(Enhanced)](https://www.w3.org/WAI/WCAG22/quickref/#target-size-enhanced)
:::

(Level AAA)

The size of the
[target](#dfn-targets "region of the display that will accept a pointer action, such as the interactive area of a user interface component"){#ref-for-dfn-targets-1
.internalDFN link-type="dfn"} for [pointer
inputs](#dfn-pointer-inputs "input from a device that can target a specific coordinate (or set of coordinates) on a screen, such as a mouse, pen, or touch contact"){#ref-for-dfn-pointer-inputs-1
.internalDFN link-type="dfn"} is at least 44 by 44 [CSS
pixels](#dfn-css-pixels "visual angle of about 0.0213 degrees"){#ref-for-dfn-css-pixels-4
.internalDFN link-type="dfn"} except when:

Equivalent
: The target is available through an equivalent link or control on the
  same page that is at least 44 by 44 CSS pixels;

Inline
: The target is in a sentence or [block of
  text](#dfn-blocks-of-text "more than one sentence of text"){#ref-for-dfn-blocks-of-text-2
  .internalDFN link-type="dfn"};

User Agent Control
: The size of the target is determined by the [user
  agent](#dfn-user-agents "any software that retrieves and presents web content for users"){#ref-for-dfn-user-agents-4
  .internalDFN link-type="dfn"} and is not modified by the author;

Essential
: A particular
  [presentation](#dfn-presentation "rendering of the content in a form to be perceived by users"){#ref-for-dfn-presentation-4
  .internalDFN link-type="dfn"} of the target is
  [essential](#dfn-essential "if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform"){#ref-for-dfn-essential-12
  .internalDFN link-type="dfn"} to the information being conveyed.
:::::

::::: {#concurrent-input-mechanisms .section .guideline}
::: header-wrapper
#### Success Criterion 2.5.6 Concurrent Input Mechanisms {#x2-5-6-concurrent-input-mechanisms}

[](#concurrent-input-mechanisms){.self-link
aria-label="Permalink for Section 2.5.6"}
:::

::: doclinks
[Understanding Concurrent Input
Mechanisms](https://www.w3.org/WAI/WCAG22/Understanding/concurrent-input-mechanisms.html)
[\|]{.screenreader}\
[How to Meet Concurrent Input
Mechanisms](https://www.w3.org/WAI/WCAG22/quickref/#concurrent-input-mechanisms)
:::

(Level AAA)

Web content does not restrict use of input modalities available on a
platform except where the restriction is
[essential](#dfn-essential "if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform"){#ref-for-dfn-essential-13
.internalDFN link-type="dfn"}, required to ensure the security of the
content, or required to respect user settings.
:::::

::::::: {#dragging-movements .section .guideline}
::: header-wrapper
#### Success Criterion 2.5.7 Dragging Movements {#x2-5-7-dragging-movements}

[](#dragging-movements){.self-link
aria-label="Permalink for Section 2.5.7"}
:::

::: doclinks
[Understanding Dragging
Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)
[\|]{.screenreader}\
[How to Meet Dragging
Movements](https://www.w3.org/WAI/WCAG22/quickref/#dragging-movements)
:::

(Level AA)

New

All
[functionality](#dfn-functionality "processes and outcomes achievable through user action"){#ref-for-dfn-functionality-6
.internalDFN link-type="dfn"} that uses a [dragging
movement](#dfn-dragging-movements "New"){#ref-for-dfn-dragging-movements-1
.internalDFN link-type="dfn"} for operation can be achieved by a [single
pointer](#dfn-single-pointer "an input modality that only targets a single point on the page/screen at a time – such as a mouse, single finger on a touch screen, or stylus."){#ref-for-dfn-single-pointer-3
.internalDFN link-type="dfn"} without dragging, unless dragging is
[essential](#dfn-essential "if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform"){#ref-for-dfn-essential-14
.internalDFN link-type="dfn"} or the functionality is determined by the
[user
agent](#dfn-user-agents "any software that retrieves and presents web content for users"){#ref-for-dfn-user-agents-5
.internalDFN link-type="dfn"} and not modified by the author.

:::: {#issue-container-generatedID-36 .note role="note"}
::: {#h-note-36 .note-title .marker role="heading" aria-level="5"}
Note
:::

This requirement applies to web content that interprets pointer actions
(i.e., this does not apply to actions that are required to operate the
user agent or assistive technology).
::::
:::::::

::::::::: {#target-size-minimum .section .guideline}
::: header-wrapper
#### Success Criterion 2.5.8 Target Size (Minimum) {#x2-5-8-target-size-minimum}

[](#target-size-minimum){.self-link
aria-label="Permalink for Section 2.5.8"}
:::

::: doclinks
[Understanding Target Size
(Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)
[\|]{.screenreader}\
[How to Meet Target Size
(Minimum)](https://www.w3.org/WAI/WCAG22/quickref/#target-size-minimum)
:::

(Level AA)

New

The size of the
[target](#dfn-targets "region of the display that will accept a pointer action, such as the interactive area of a user interface component"){#ref-for-dfn-targets-2
.internalDFN link-type="dfn"} for [pointer
inputs](#dfn-pointer-inputs "input from a device that can target a specific coordinate (or set of coordinates) on a screen, such as a mouse, pen, or touch contact"){#ref-for-dfn-pointer-inputs-2
.internalDFN link-type="dfn"} is at least 24 by 24 [CSS
pixels](#dfn-css-pixels "visual angle of about 0.0213 degrees"){#ref-for-dfn-css-pixels-5
.internalDFN link-type="dfn"}, except when:

Spacing
: Undersized targets (those less than 24 by 24 CSS pixels) are
  positioned so that if a 24 CSS pixel diameter circle is centered on
  the [bounding
  box](#dfn-bounding-boxes "New"){#ref-for-dfn-bounding-boxes-1
  .internalDFN link-type="dfn"} of each, the circles do not intersect
  another target or the circle for another undersized target;

Equivalent
: The function can be achieved through a different control on the same
  page that meets this criterion;

Inline
: The target is in a sentence or its size is otherwise constrained by
  the line-height of non-target text;

User Agent Control
: The size of the target is determined by the [user
  agent](#dfn-user-agents "any software that retrieves and presents web content for users"){#ref-for-dfn-user-agents-6
  .internalDFN link-type="dfn"} and is not modified by the author;

Essential
: A particular
  [presentation](#dfn-presentation "rendering of the content in a form to be perceived by users"){#ref-for-dfn-presentation-5
  .internalDFN link-type="dfn"} of the target is
  [essential](#dfn-essential "if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform"){#ref-for-dfn-essential-15
  .internalDFN link-type="dfn"} or is legally required for the
  information being conveyed.

:::: {#issue-container-generatedID-37 .note role="note"}
::: {#h-note-37 .note-title .marker role="heading" aria-level="5"}
Note 1
:::

Targets that allow for values to be selected spatially based on position
within the target are considered one target for the purpose of the
success criterion. Examples include sliders, color pickers displaying a
gradient of colors, or editable areas where you position the cursor.
::::

:::: {#issue-container-generatedID-38 .note role="note"}
::: {#h-note-38 .note-title .marker role="heading" aria-level="5"}
Note 2
:::

For inline targets the line-height should be interpreted as
perpendicular to the flow of text. For example, in a language displayed
vertically, the line-height would be horizontal.
::::
:::::::::
:::::::::::::::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#understandable .section .principle}
::: header-wrapper
## 3. Understandable {#x3-understandable}

[](#understandable){.self-link aria-label="Permalink for Section 3."}
:::

Information and the operation of the user interface must be
understandable.

::::::::::::::::::::::: {#readable .section .guideline}
::: header-wrapper
### Guideline 3.1 Readable {#x3-1-readable}

[](#readable){.self-link aria-label="Permalink for Section 3.1"}
:::

::: doclinks
[Understanding
Readable](https://www.w3.org/WAI/WCAG22/Understanding/readable.html)
[\|]{.screenreader}\
[How to Meet Readable](https://www.w3.org/WAI/WCAG22/quickref/#readable)
:::

Make text content readable and understandable.

::::: {#language-of-page .section .guideline}
::: header-wrapper
#### Success Criterion 3.1.1 Language of Page {#x3-1-1-language-of-page}

[](#language-of-page){.self-link
aria-label="Permalink for Section 3.1.1"}
:::

::: doclinks
[Understanding Language of
Page](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
[\|]{.screenreader}\
[How to Meet Language of
Page](https://www.w3.org/WAI/WCAG22/quickref/#language-of-page)
:::

(Level A)

The default [human
language](#dfn-human-language-s "language that is spoken, written or signed (through visual or tactile means) to communicate with humans"){#ref-for-dfn-human-language-s-2
.internalDFN link-type="dfn"} of each [web
page](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-7
.internalDFN link-type="dfn"} can be [programmatically
determined](#dfn-programmatically-determinable "determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities"){#ref-for-dfn-programmatically-determinable-5
.internalDFN link-type="dfn"}.
:::::

::::: {#language-of-parts .section .guideline}
::: header-wrapper
#### Success Criterion 3.1.2 Language of Parts {#x3-1-2-language-of-parts}

[](#language-of-parts){.self-link
aria-label="Permalink for Section 3.1.2"}
:::

::: doclinks
[Understanding Language of
Parts](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html)
[\|]{.screenreader}\
[How to Meet Language of
Parts](https://www.w3.org/WAI/WCAG22/quickref/#language-of-parts)
:::

(Level AA)

The [human
language](#dfn-human-language-s "language that is spoken, written or signed (through visual or tactile means) to communicate with humans"){#ref-for-dfn-human-language-s-3
.internalDFN link-type="dfn"} of each passage or phrase in the content
can be [programmatically
determined](#dfn-programmatically-determinable "determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities"){#ref-for-dfn-programmatically-determinable-6
.internalDFN link-type="dfn"} except for proper names, technical terms,
words of indeterminate language, and words or phrases that have become
part of the vernacular of the immediately surrounding
[text](#dfn-text "sequence of characters that can be programmatically determined, where the sequence is expressing something in human language"){#ref-for-dfn-text-9
.internalDFN link-type="dfn"}.
:::::

::::: {#unusual-words .section .guideline}
::: header-wrapper
#### Success Criterion 3.1.3 Unusual Words {#x3-1-3-unusual-words}

[](#unusual-words){.self-link aria-label="Permalink for Section 3.1.3"}
:::

::: doclinks
[Understanding Unusual
Words](https://www.w3.org/WAI/WCAG22/Understanding/unusual-words.html)
[\|]{.screenreader}\
[How to Meet Unusual
Words](https://www.w3.org/WAI/WCAG22/quickref/#unusual-words)
:::

(Level AAA)

A
[mechanism](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-9
.internalDFN link-type="dfn"} is available for identifying specific
definitions of words or phrases [used in an unusual or restricted
way](#dfn-used-in-an-unusual-or-restricted-way "words used in such a way that requires users to know exactly which definition to apply in order to understand the content correctly"){#ref-for-dfn-used-in-an-unusual-or-restricted-way-1
.internalDFN link-type="dfn"}, including
[idioms](#dfn-idioms "phrase whose meaning cannot be deduced from the meaning of the individual words and the specific words cannot be changed without losing the meaning"){#ref-for-dfn-idioms-1
.internalDFN link-type="dfn"} and
[jargon](#dfn-jargon "words used in a particular way by people in a particular field"){#ref-for-dfn-jargon-1
.internalDFN link-type="dfn"}.
:::::

::::: {#abbreviations .section .guideline}
::: header-wrapper
#### Success Criterion 3.1.4 Abbreviations {#x3-1-4-abbreviations}

[](#abbreviations){.self-link aria-label="Permalink for Section 3.1.4"}
:::

::: doclinks
[Understanding
Abbreviations](https://www.w3.org/WAI/WCAG22/Understanding/abbreviations.html)
[\|]{.screenreader}\
[How to Meet
Abbreviations](https://www.w3.org/WAI/WCAG22/quickref/#abbreviations)
:::

(Level AAA)

A
[mechanism](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-10
.internalDFN link-type="dfn"} for identifying the expanded form or
meaning of
[abbreviations](#dfn-abbreviations "shortened form of a word, phrase, or name where the abbreviation has not become part of the language"){#ref-for-dfn-abbreviations-1
.internalDFN link-type="dfn"} is available.
:::::

::::: {#reading-level .section .guideline}
::: header-wrapper
#### Success Criterion 3.1.5 Reading Level {#x3-1-5-reading-level}

[](#reading-level){.self-link aria-label="Permalink for Section 3.1.5"}
:::

::: doclinks
[Understanding Reading
Level](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html)
[\|]{.screenreader}\
[How to Meet Reading
Level](https://www.w3.org/WAI/WCAG22/quickref/#reading-level)
:::

(Level AAA)

When text requires reading ability more advanced than the [lower
secondary education
level](#dfn-lower-secondary-education-level "the two or three year period of education that begins after completion of six years of school and ends nine years after the beginning of primary education"){#ref-for-dfn-lower-secondary-education-level-1
.internalDFN link-type="dfn"} after removal of proper names and titles,
[supplemental
content](#dfn-supplementary-content "additional content that illustrates or clarifies the primary content"){#ref-for-dfn-supplementary-content-1
.internalDFN link-type="dfn"}, or a version that does not require
reading ability more advanced than the lower secondary education level,
is available.
:::::

::::: {#pronunciation .section .guideline}
::: header-wrapper
#### Success Criterion 3.1.6 Pronunciation {#x3-1-6-pronunciation}

[](#pronunciation){.self-link aria-label="Permalink for Section 3.1.6"}
:::

::: doclinks
[Understanding
Pronunciation](https://www.w3.org/WAI/WCAG22/Understanding/pronunciation.html)
[\|]{.screenreader}\
[How to Meet
Pronunciation](https://www.w3.org/WAI/WCAG22/quickref/#pronunciation)
:::

(Level AAA)

A
[mechanism](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-11
.internalDFN link-type="dfn"} is available for identifying specific
pronunciation of words where meaning of the words, in context, is
ambiguous without knowing the pronunciation.
:::::
:::::::::::::::::::::::

::::::::::::::::::::::::::: {#predictable .section .guideline}
::: header-wrapper
### Guideline 3.2 Predictable {#x3-2-predictable}

[](#predictable){.self-link aria-label="Permalink for Section 3.2"}
:::

::: doclinks
[Understanding
Predictable](https://www.w3.org/WAI/WCAG22/Understanding/predictable.html)
[\|]{.screenreader}\
[How to Meet
Predictable](https://www.w3.org/WAI/WCAG22/quickref/#predictable)
:::

Make web pages appear and operate in predictable ways.

::::: {#on-focus .section .guideline}
::: header-wrapper
#### Success Criterion 3.2.1 On Focus {#x3-2-1-on-focus}

[](#on-focus){.self-link aria-label="Permalink for Section 3.2.1"}
:::

::: doclinks
[Understanding On
Focus](https://www.w3.org/WAI/WCAG22/Understanding/on-focus.html)
[\|]{.screenreader}\
[How to Meet On Focus](https://www.w3.org/WAI/WCAG22/quickref/#on-focus)
:::

(Level A)

When any [user interface
component](#dfn-user-interface-components "a part of the content that is perceived by users as a single control for a distinct function"){#ref-for-dfn-user-interface-components-11
.internalDFN link-type="dfn"} receives focus, it does not initiate a
[change of
context](#dfn-change-of-context "major changes that, if made without user awareness, can disorient users who are not able to view the entire page simultaneously"){#ref-for-dfn-change-of-context-1
.internalDFN link-type="dfn"}.
:::::

::::: {#on-input .section .guideline}
::: header-wrapper
#### Success Criterion 3.2.2 On Input {#x3-2-2-on-input}

[](#on-input){.self-link aria-label="Permalink for Section 3.2.2"}
:::

::: doclinks
[Understanding On
Input](https://www.w3.org/WAI/WCAG22/Understanding/on-input.html)
[\|]{.screenreader}\
[How to Meet On Input](https://www.w3.org/WAI/WCAG22/quickref/#on-input)
:::

(Level A)

Changing the setting of any [user interface
component](#dfn-user-interface-components "a part of the content that is perceived by users as a single control for a distinct function"){#ref-for-dfn-user-interface-components-12
.internalDFN link-type="dfn"} does not automatically cause a [change of
context](#dfn-change-of-context "major changes that, if made without user awareness, can disorient users who are not able to view the entire page simultaneously"){#ref-for-dfn-change-of-context-2
.internalDFN link-type="dfn"} unless the user has been advised of the
behavior before using the component.
:::::

::::: {#consistent-navigation .section .guideline}
::: header-wrapper
#### Success Criterion 3.2.3 Consistent Navigation {#x3-2-3-consistent-navigation}

[](#consistent-navigation){.self-link
aria-label="Permalink for Section 3.2.3"}
:::

::: doclinks
[Understanding Consistent
Navigation](https://www.w3.org/WAI/WCAG22/Understanding/consistent-navigation.html)
[\|]{.screenreader}\
[How to Meet Consistent
Navigation](https://www.w3.org/WAI/WCAG22/quickref/#consistent-navigation)
:::

(Level AA)

Navigational mechanisms that are repeated on multiple [web
pages](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-8
.internalDFN link-type="dfn"} within a [set of web
pages](#dfn-set-of-web-pages "collection of web pages that share a common purpose and that are created by the same author, group or organization"){#ref-for-dfn-set-of-web-pages-3
.internalDFN link-type="dfn"} occur in the [same relative
order](#dfn-same-relative-order "same position relative to other items"){#ref-for-dfn-same-relative-order-1
.internalDFN link-type="dfn"} each time they are repeated, unless a
change is initiated by the user.
:::::

::::: {#consistent-identification .section .guideline}
::: header-wrapper
#### Success Criterion 3.2.4 Consistent Identification {#x3-2-4-consistent-identification}

[](#consistent-identification){.self-link
aria-label="Permalink for Section 3.2.4"}
:::

::: doclinks
[Understanding Consistent
Identification](https://www.w3.org/WAI/WCAG22/Understanding/consistent-identification.html)
[\|]{.screenreader}\
[How to Meet Consistent
Identification](https://www.w3.org/WAI/WCAG22/quickref/#consistent-identification)
:::

(Level AA)

Components that have the [same
functionality](#dfn-same-functionality "same result when used"){#ref-for-dfn-same-functionality-1
.internalDFN link-type="dfn"} within a [set of web
pages](#dfn-set-of-web-pages "collection of web pages that share a common purpose and that are created by the same author, group or organization"){#ref-for-dfn-set-of-web-pages-4
.internalDFN link-type="dfn"} are identified consistently.
:::::

::::: {#change-on-request .section .guideline}
::: header-wrapper
#### Success Criterion 3.2.5 Change on Request {#x3-2-5-change-on-request}

[](#change-on-request){.self-link
aria-label="Permalink for Section 3.2.5"}
:::

::: doclinks
[Understanding Change on
Request](https://www.w3.org/WAI/WCAG22/Understanding/change-on-request.html)
[\|]{.screenreader}\
[How to Meet Change on
Request](https://www.w3.org/WAI/WCAG22/quickref/#change-on-request)
:::

(Level AAA)

[Changes of
context](#dfn-change-of-context "major changes that, if made without user awareness, can disorient users who are not able to view the entire page simultaneously"){#ref-for-dfn-change-of-context-3
.internalDFN link-type="dfn"} are initiated only by user request or a
[mechanism](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-12
.internalDFN link-type="dfn"} is available to turn off such changes.
:::::

::::::::: {#consistent-help .section .guideline}
::: header-wrapper
#### Success Criterion 3.2.6 Consistent Help {#x3-2-6-consistent-help}

[](#consistent-help){.self-link
aria-label="Permalink for Section 3.2.6"}
:::

::: doclinks
[Understanding Consistent
Help](https://www.w3.org/WAI/WCAG22/Understanding/consistent-help.html)
[\|]{.screenreader}\
[How to Meet Consistent
Help](https://www.w3.org/WAI/WCAG22/quickref/#consistent-help)
:::

(Level A)

New

If a [web
page](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-9
.internalDFN link-type="dfn"} contains any of the following help
[mechanisms](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-13
.internalDFN link-type="dfn"}, and those mechanisms are repeated on
multiple web pages within a [set of web
pages](#dfn-set-of-web-pages "collection of web pages that share a common purpose and that are created by the same author, group or organization"){#ref-for-dfn-set-of-web-pages-5
.internalDFN link-type="dfn"}, they occur in the same order relative to
other page content, unless a change is initiated by the user:

- Human contact details;
- Human contact mechanism;
- Self-help option;
- A fully automated contact mechanism.

:::: {#issue-container-generatedID-39 .note role="note"}
::: {#h-note-39 .note-title .marker role="heading" aria-level="5"}
Note 1
:::

Help mechanisms may be provided directly on the page, or may be provided
via a direct link to a different page containing the information.
::::

:::: {#issue-container-generatedID-40 .note role="note"}
::: {#h-note-40 .note-title .marker role="heading" aria-level="5"}
Note 2
:::

For this success criterion, \"the same order relative to other page
content\" can be thought of as how the content is ordered when the page
is serialized. The visual position of a help mechanism is likely to be
consistent across pages for the same page variation (e.g., CSS
break-point). The user can initiate a change, such as changing the
page\'s zoom or orientation, which may trigger a different page
variation. This criterion is concerned with relative order across pages
displayed in the same page variation (e.g., same zoom level and
orientation).
::::
:::::::::
:::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: {#input-assistance .section .guideline}
::: header-wrapper
### Guideline 3.3 Input Assistance {#x3-3-input-assistance}

[](#input-assistance){.self-link aria-label="Permalink for Section 3.3"}
:::

::: doclinks
[Understanding Input
Assistance](https://www.w3.org/WAI/WCAG22/Understanding/input-assistance.html)
[\|]{.screenreader}\
[How to Meet Input
Assistance](https://www.w3.org/WAI/WCAG22/quickref/#input-assistance)
:::

Help users avoid and correct mistakes.

::::: {#error-identification .section .guideline}
::: header-wrapper
#### Success Criterion 3.3.1 Error Identification {#x3-3-1-error-identification}

[](#error-identification){.self-link
aria-label="Permalink for Section 3.3.1"}
:::

::: doclinks
[Understanding Error
Identification](https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html)
[\|]{.screenreader}\
[How to Meet Error
Identification](https://www.w3.org/WAI/WCAG22/quickref/#error-identification)
:::

(Level A)

If an [input
error](#dfn-input-error "information provided by the user that is not accepted"){#ref-for-dfn-input-error-2
.internalDFN link-type="dfn"} is automatically detected, the item that
is in error is identified and the error is described to the user in
text.
:::::

::::: {#labels-or-instructions .section .guideline}
::: header-wrapper
#### Success Criterion 3.3.2 Labels or Instructions {#x3-3-2-labels-or-instructions}

[](#labels-or-instructions){.self-link
aria-label="Permalink for Section 3.3.2"}
:::

::: doclinks
[Understanding Labels or
Instructions](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
[\|]{.screenreader}\
[How to Meet Labels or
Instructions](https://www.w3.org/WAI/WCAG22/quickref/#labels-or-instructions)
:::

(Level A)

[Labels](#dfn-labels "text or other component with a text alternative that is presented to a user to identify a component within web content"){#ref-for-dfn-labels-3
.internalDFN link-type="dfn"} or instructions are provided when content
requires user input.
:::::

::::: {#error-suggestion .section .guideline}
::: header-wrapper
#### Success Criterion 3.3.3 Error Suggestion {#x3-3-3-error-suggestion}

[](#error-suggestion){.self-link
aria-label="Permalink for Section 3.3.3"}
:::

::: doclinks
[Understanding Error
Suggestion](https://www.w3.org/WAI/WCAG22/Understanding/error-suggestion.html)
[\|]{.screenreader}\
[How to Meet Error
Suggestion](https://www.w3.org/WAI/WCAG22/quickref/#error-suggestion)
:::

(Level AA)

If an [input
error](#dfn-input-error "information provided by the user that is not accepted"){#ref-for-dfn-input-error-3
.internalDFN link-type="dfn"} is automatically detected and suggestions
for correction are known, then the suggestions are provided to the user,
unless it would jeopardize the security or purpose of the content.
:::::

::::: {#error-prevention-legal-financial-data .section .guideline}
::: header-wrapper
#### Success Criterion 3.3.4 Error Prevention (Legal, Financial, Data) {#x3-3-4-error-prevention-legal-financial-data}

[](#error-prevention-legal-financial-data){.self-link
aria-label="Permalink for Section 3.3.4"}
:::

::: doclinks
[Understanding Error Prevention (Legal, Financial,
Data)](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data.html)
[\|]{.screenreader}\
[How to Meet Error Prevention (Legal, Financial,
Data)](https://www.w3.org/WAI/WCAG22/quickref/#error-prevention-legal-financial-data)
:::

(Level AA)

For [web
pages](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-10
.internalDFN link-type="dfn"} that cause [legal
commitments](#dfn-legal-commitments "transactions where the person incurs a legally binding obligation or benefit"){#ref-for-dfn-legal-commitments-1
.internalDFN link-type="dfn"} or financial transactions for the user to
occur, that modify or delete
[user-controllable](#dfn-user-controllable "data that is intended to be accessed by users"){#ref-for-dfn-user-controllable-1
.internalDFN link-type="dfn"} data in data storage systems, or that
submit user test responses, at least one of the following is true:

Reversible
: Submissions are reversible.

Checked
: Data entered by the user is checked for [input
  errors](#dfn-input-error "information provided by the user that is not accepted"){#ref-for-dfn-input-error-4
  .internalDFN link-type="dfn"} and the user is provided an opportunity
  to correct them.

Confirmed
: A
  [mechanism](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-14
  .internalDFN link-type="dfn"} is available for reviewing, confirming,
  and correcting information before finalizing the submission.
:::::

::::: {#help .section .guideline}
::: header-wrapper
#### Success Criterion 3.3.5 Help {#x3-3-5-help}

[](#help){.self-link aria-label="Permalink for Section 3.3.5"}
:::

::: doclinks
[Understanding
Help](https://www.w3.org/WAI/WCAG22/Understanding/help.html)
[\|]{.screenreader}\
[How to Meet Help](https://www.w3.org/WAI/WCAG22/quickref/#help)
:::

(Level AAA)

[Context-sensitive
help](#dfn-context-sensitive-help "help text that provides information related to the function currently being performed"){#ref-for-dfn-context-sensitive-help-1
.internalDFN link-type="dfn"} is available.
:::::

::::: {#error-prevention-all .section .guideline}
::: header-wrapper
#### Success Criterion 3.3.6 Error Prevention (All) {#x3-3-6-error-prevention-all}

[](#error-prevention-all){.self-link
aria-label="Permalink for Section 3.3.6"}
:::

::: doclinks
[Understanding Error Prevention
(All)](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-all.html)
[\|]{.screenreader}\
[How to Meet Error Prevention
(All)](https://www.w3.org/WAI/WCAG22/quickref/#error-prevention-all)
:::

(Level AAA)

For [web
pages](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-11
.internalDFN link-type="dfn"} that require the user to submit
information, at least one of the following is true:

Reversible
: Submissions are reversible.

Checked
: Data entered by the user is checked for [input
  errors](#dfn-input-error "information provided by the user that is not accepted"){#ref-for-dfn-input-error-5
  .internalDFN link-type="dfn"} and the user is provided an opportunity
  to correct them.

Confirmed
: A
  [mechanism](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-15
  .internalDFN link-type="dfn"} is available for reviewing, confirming,
  and correcting information before finalizing the submission.
:::::

::::: {#redundant-entry .section .guideline}
::: header-wrapper
#### Success Criterion 3.3.7 Redundant Entry {#x3-3-7-redundant-entry}

[](#redundant-entry){.self-link
aria-label="Permalink for Section 3.3.7"}
:::

::: doclinks
[Understanding Redundant
Entry](https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry.html)
[\|]{.screenreader}\
[How to Meet Redundant
Entry](https://www.w3.org/WAI/WCAG22/quickref/#redundant-entry)
:::

(Level A)

New

Information previously entered by or provided to the user that is
required to be entered again in the same
[process](#dfn-processes "series of user actions where each action is required in order to complete an activity"){#ref-for-dfn-processes-2
.internalDFN link-type="dfn"} is either:

- auto-populated, or
- available for the user to select.

Except when:

- re-entering the information is
  [essential](#dfn-essential "if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform"){#ref-for-dfn-essential-16
  .internalDFN link-type="dfn"},
- the information is required to ensure the security of the content, or
- previously entered information is no longer valid.
:::::

:::::::::: {#accessible-authentication-minimum .section .guideline}
::: header-wrapper
#### Success Criterion 3.3.8 Accessible Authentication (Minimum) {#x3-3-8-accessible-authentication-minimum}

[](#accessible-authentication-minimum){.self-link
aria-label="Permalink for Section 3.3.8"}
:::

::: doclinks
[Understanding Accessible Authentication
(Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html)
[\|]{.screenreader}\
[How to Meet Accessible Authentication
(Minimum)](https://www.w3.org/WAI/WCAG22/quickref/#accessible-authentication-minimum)
:::

(Level AA)

New

A [cognitive function
test](#dfn-cognitive-function-test "New"){#ref-for-dfn-cognitive-function-test-1
.internalDFN link-type="dfn"} (such as remembering a password or solving
a puzzle) is not required for any step in an authentication
[process](#dfn-processes "series of user actions where each action is required in order to complete an activity"){#ref-for-dfn-processes-3
.internalDFN link-type="dfn"} unless that step provides at least one of
the following:

Alternative
: Another authentication method that does not rely on a cognitive
  function test.

Mechanism
: A
  [mechanism](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-16
  .internalDFN link-type="dfn"} is available to assist the user in
  completing the cognitive function test.

Object Recognition
: The cognitive function test is to recognize objects.

Personal Content
: The cognitive function test is to identify [non-text
  content](#dfn-non-text-content "any content that is not a sequence of characters that can be programmatically determined or where the sequence is not expressing something in human language"){#ref-for-dfn-non-text-content-2
  .internalDFN link-type="dfn"} the user provided to the website.

:::: {#issue-container-generatedID-41 .note role="note"}
::: {#h-note-41 .note-title .marker role="heading" aria-level="5"}
Note 1
:::

\"Object recognition\" and \"Personal content\" may be represented by
images, video, or audio.
::::

::::: {#issue-container-generatedID-42 .note role="note"}
::: {#h-note-42 .note-title .marker role="heading" aria-level="5"}
Note 2
:::

::: {}
Examples of mechanisms that satisfy this criterion include:

- support for password entry by password managers to reduce memory need,
  and
- copy and paste to reduce the cognitive burden of re-typing.
:::
:::::
::::::::::

::::: {#accessible-authentication-enhanced .section .guideline}
::: header-wrapper
#### Success Criterion 3.3.9 Accessible Authentication (Enhanced) {#x3-3-9-accessible-authentication-enhanced}

[](#accessible-authentication-enhanced){.self-link
aria-label="Permalink for Section 3.3.9"}
:::

::: doclinks
[Understanding Accessible Authentication
(Enhanced)](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-enhanced.html)
[\|]{.screenreader}\
[How to Meet Accessible Authentication
(Enhanced)](https://www.w3.org/WAI/WCAG22/quickref/#accessible-authentication-enhanced)
:::

(Level AAA)

New

A [cognitive function
test](#dfn-cognitive-function-test "New"){#ref-for-dfn-cognitive-function-test-2
.internalDFN link-type="dfn"} (such as remembering a password or solving
a puzzle) is not required for any step in an authentication
[process](#dfn-processes "series of user actions where each action is required in order to complete an activity"){#ref-for-dfn-processes-4
.internalDFN link-type="dfn"} unless that step provides at least one of
the following:

Alternative
: Another authentication method that does not rely on a cognitive
  function test.

Mechanism
: A
  [mechanism](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-17
  .internalDFN link-type="dfn"} is available to assist the user in
  completing the cognitive function test.
:::::
:::::::::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

:::::::::::::::::::: {#robust .section .principle}
::: header-wrapper
## 4. Robust {#x4-robust}

[](#robust){.self-link aria-label="Permalink for Section 4."}
:::

Content must be robust enough that it can be interpreted by a wide
variety of user agents, including assistive technologies.

:::::::::::::::::: {#compatible .section .guideline}
::: header-wrapper
### Guideline 4.1 Compatible {#x4-1-compatible}

[](#compatible){.self-link aria-label="Permalink for Section 4.1"}
:::

::: doclinks
[Understanding
Compatible](https://www.w3.org/WAI/WCAG22/Understanding/compatible.html)
[\|]{.screenreader}\
[How to Meet
Compatible](https://www.w3.org/WAI/WCAG22/quickref/#compatible)
:::

Maximize compatibility with current and future user agents, including
assistive technologies.

::::::: {#parsing .section .guideline}
::: header-wrapper
#### Success Criterion 4.1.1 Parsing (Obsolete and removed) {#x4-1-1-parsing-obsolete-and-removed}

[](#parsing){.self-link aria-label="Permalink for Section 4.1.1"}
:::

::: doclinks
[Understanding Parsing (Obsolete and
removed)](https://www.w3.org/WAI/WCAG22/Understanding/parsing.html)
[\|]{.screenreader}\
[How to Meet Parsing (Obsolete and
removed)](https://www.w3.org/WAI/WCAG22/quickref/#parsing)
:::

:::: {#issue-container-generatedID-43 .note role="note"}
::: {#h-note-43 .note-title .marker role="heading" aria-level="5"}
Note
:::

This criterion was originally adopted to address problems that assistive
technology had directly parsing [HTML]{.abbr
title="HyperText Markup Language"}. Assistive technology no longer has
any need to directly parse [HTML]{.abbr
title="HyperText Markup Language"}. Consequently, these problems either
no longer exist or are addressed by other criteria. This criterion no
longer has utility and is removed.
::::
:::::::

::::::: {#name-role-value .section .guideline}
::: header-wrapper
#### Success Criterion 4.1.2 Name, Role, Value {#x4-1-2-name-role-value}

[](#name-role-value){.self-link
aria-label="Permalink for Section 4.1.2"}
:::

::: doclinks
[Understanding Name, Role,
Value](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html)
[\|]{.screenreader}\
[How to Meet Name, Role,
Value](https://www.w3.org/WAI/WCAG22/quickref/#name-role-value)
:::

(Level A)

For all [user interface
components](#dfn-user-interface-components "a part of the content that is perceived by users as a single control for a distinct function"){#ref-for-dfn-user-interface-components-13
.internalDFN link-type="dfn"} (including but not limited to: form
elements, links and components generated by scripts), the
[name](#dfn-name "text by which software can identify a component within web content to the user"){#ref-for-dfn-name-3
.internalDFN link-type="dfn"} and
[role](#dfn-role "text or number by which software can identify the function of a component within Web content"){#ref-for-dfn-role-1
.internalDFN link-type="dfn"} can be [programmatically
determined](#dfn-programmatically-determinable "determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities"){#ref-for-dfn-programmatically-determinable-7
.internalDFN link-type="dfn"};
[states](#dfn-states "dynamic property expressing characteristics of a user interface component that may change in response to user action or automated processes"){#ref-for-dfn-states-2
.internalDFN link-type="dfn"}, properties, and values that can be set by
the user can be [programmatically
set](#dfn-programmatically-set "set by software using methods that are supported by user agents, including assistive technologies"){#ref-for-dfn-programmatically-set-1
.internalDFN link-type="dfn"}; and notification of changes to these
items is available to [user
agents](#dfn-user-agents "any software that retrieves and presents web content for users"){#ref-for-dfn-user-agents-7
.internalDFN link-type="dfn"}, including [assistive
technologies](#dfn-assistive-technologies "hardware and/or software that acts as a user agent, or along with a mainstream user agent, to provide functionality to meet the requirements of users with disabilities that go beyond those offered by mainstream user agents"){#ref-for-dfn-assistive-technologies-4
.internalDFN link-type="dfn"}.

:::: {#issue-container-generatedID-44 .note role="note"}
::: {#h-note-44 .note-title .marker role="heading" aria-level="5"}
Note
:::

This success criterion is primarily for web authors who develop or
script their own user interface components. For example, standard
[HTML]{.abbr title="HyperText Markup Language"} controls already meet
this success criterion when used according to specification.
::::
:::::::

::::: {#status-messages .section .guideline}
::: header-wrapper
#### Success Criterion 4.1.3 Status Messages {#x4-1-3-status-messages}

[](#status-messages){.self-link
aria-label="Permalink for Section 4.1.3"}
:::

::: doclinks
[Understanding Status
Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)
[\|]{.screenreader}\
[How to Meet Status
Messages](https://www.w3.org/WAI/WCAG22/quickref/#status-messages)
:::

(Level AA)

In content implemented using markup languages, [status
messages](#dfn-status-messages "change in content that is not a change of context, and that provides information to the user on the success or results of an action, on the waiting state of an application, on the progress of a process, or on the existence of errors"){#ref-for-dfn-status-messages-1
.internalDFN link-type="dfn"} can be [programmatically
determined](#dfn-programmatically-determinable "determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities"){#ref-for-dfn-programmatically-determinable-8
.internalDFN link-type="dfn"} through
[role](#dfn-role "text or number by which software can identify the function of a component within Web content"){#ref-for-dfn-role-2
.internalDFN link-type="dfn"} or properties such that they can be
presented to the user by [assistive
technologies](#dfn-assistive-technologies "hardware and/or software that acts as a user agent, or along with a mainstream user agent, to provide functionality to meet the requirements of users with disabilities that go beyond those offered by mainstream user agents"){#ref-for-dfn-assistive-technologies-5
.internalDFN link-type="dfn"} without receiving focus.
:::::
::::::::::::::::::
::::::::::::::::::::

:::::::::::::::::::::::::::::::::::::::::::::::::::: {#conformance .section}
::: header-wrapper
## 5. Conformance {#x5-conformance}

[](#conformance){.self-link aria-label="Permalink for Section 5."}
:::

This section lists requirements for
[conformance](#dfn-conform "satisfying all the requirements of a given standard, guideline or specification"){#ref-for-dfn-conform-1
.internalDFN link-type="dfn"} to WCAG 2.2. It also gives information
about how to make conformance claims, which are optional. Finally, it
describes what it means to be [accessibility
supported](#dfn-accessibility-supported "supported by users' assistive technologies as well as the accessibility features in browsers and other user agents"){#ref-for-dfn-accessibility-supported-2
.internalDFN link-type="dfn"}, since only accessibility-supported ways
of using technologies can be [relied
upon](#dfn-relied-upon "the content would not conform if that technology is turned off or is not supported"){#ref-for-dfn-relied-upon-1
.internalDFN link-type="dfn"} for conformance. [Understanding
Conformance](https://www.w3.org/WAI/WCAG22/Understanding/conformance)
includes further explanation of the accessibility-supported concept.

:::: {#interpreting-normative-requirements .section}
::: header-wrapper
### 5.1 Interpreting Normative Requirements {#x5-1-interpreting-normative-requirements}

[](#interpreting-normative-requirements){.self-link
aria-label="Permalink for Section 5.1"}
:::

The main content of WCAG 2.2 is
[normative](#dfn-normative "required for conformance"){#ref-for-dfn-normative-1
.internalDFN link-type="dfn"} and defines requirements that impact
conformance claims. Introductory material, appendices, sections marked
as \"non-normative\", diagrams, examples, and notes are
[informative](#dfn-informative "for information purposes and not required for conformance"){#ref-for-dfn-informative-1
.internalDFN link-type="dfn"} (non-normative). Non-normative material
provides advisory information to help interpret the guidelines but does
not create requirements that impact a conformance claim.

The key words *MAY*, *MUST*, *MUST NOT*, *NOT RECOMMENDED*,
*RECOMMENDED*, *SHOULD*, and *SHOULD NOT* are to be interpreted as
described in
\[[RFC2119](#bib-rfc2119 "Key words for use in RFCs to Indicate Requirement Levels"){.bibref
link-type="biblio"}\].
::::

:::::::::::::::::::::::::::: {#conformance-reqs .section}
::: header-wrapper
### 5.2 Conformance Requirements {#x5-2-conformance-requirements}

[](#conformance-reqs){.self-link aria-label="Permalink for Section 5.2"}
:::

In order for a web page to conform to WCAG 2.2, all of the following
conformance requirements must be satisfied:

:::::::: {#cc1 .section}
::: header-wrapper
#### 5.2.1 Conformance Level {#x5-2-1-conformance-level}

[](#cc1){.self-link aria-label="Permalink for Section 5.2.1"}
:::

One of the following levels of conformance is met in full.

- [For Level A conformance (the minimum level of conformance), the [web
  page](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-12
  .internalDFN link-type="dfn"}
  [satisfies](#dfn-satisfies "the success criterion does not evaluate to 'false' when applied to the page"){#ref-for-dfn-satisfies-1
  .internalDFN link-type="dfn"} all the Level A success criteria, or a
  [conforming alternate
  version](#dfn-conforming-alternate-versions "version that"){#ref-for-dfn-conforming-alternate-versions-1
  .internalDFN link-type="dfn"} is provided.]{#cc1_A}
- [For Level AA conformance, the web page satisfies all the Level A and
  Level AA success criteria, or a Level AA conforming alternate version
  is provided.]{#cc1_AA}
- [For Level AAA conformance, the web page satisfies all the Level A,
  Level AA and Level AAA success criteria, or a Level AAA conforming
  alternate version is provided.]{#cc1_AAA}

:::: {#issue-container-generatedID-45 .note role="note"}
::: {#h-note-45 .note-title .marker role="heading" aria-level="5"}
Note 1
:::

Although conformance can only be achieved at the stated levels, authors
are encouraged to report (in their claim) any progress toward meeting
success criteria from all levels beyond the achieved level of
conformance.
::::

:::: {#issue-container-generatedID-46 .note role="note"}
::: {#h-note-46 .note-title .marker role="heading" aria-level="5"}
Note 2
:::

It is not recommended that Level AAA conformance be required as a
general policy for entire sites because it is not possible to satisfy
all Level AAA success criteria for some content.
::::
::::::::

:::::::::: {#cc2 .section}
::: header-wrapper
#### 5.2.2 Full pages {#x5-2-2-full-pages}

[](#cc2){.self-link aria-label="Permalink for Section 5.2.2"}
:::

[Conformance](#dfn-conform "satisfying all the requirements of a given standard, guideline or specification"){#ref-for-dfn-conform-2
.internalDFN link-type="dfn"} (and conformance level) is for full [web
page(s)](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-13
.internalDFN link-type="dfn"} only, and cannot be achieved if part of a
web page is excluded.

:::: {#issue-container-generatedID-47 .note role="note"}
::: {#h-note-47 .note-title .marker role="heading" aria-level="5"}
Note 1
:::

For the purpose of determining conformance, alternatives to part of a
page\'s content are considered part of the page when the alternatives
can be obtained directly from the page, e.g., a long description or an
alternative presentation of a video.
::::

:::: {#issue-container-generatedID-48 .note role="note"}
::: {#h-note-48 .note-title .marker role="heading" aria-level="5"}
Note 2
:::

Authors of web pages that cannot conform due to content outside of the
author\'s control may consider a [Statement of Partial
Conformance](#conformance-partial).
::::

:::: {#issue-container-generatedID-49 .note role="note"}
::: {#h-note-49 .note-title .marker role="heading" aria-level="5"}
Note 3
:::

A full page includes each variation of the page that is automatically
presented by the page for various screen sizes (e.g. variations in a
responsive web page). Each of these variations needs to conform (or
needs to have a conforming alternate version) in order for the entire
page to conform.
::::
::::::::::

:::::: {#cc3 .section}
::: header-wrapper
#### 5.2.3 Complete processes {#x5-2-3-complete-processes}

[](#cc3){.self-link aria-label="Permalink for Section 5.2.3"}
:::

When a [web
page](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-14
.internalDFN link-type="dfn"} is one of a series of web pages presenting
a
[process](#dfn-processes "series of user actions where each action is required in order to complete an activity"){#ref-for-dfn-processes-5
.internalDFN link-type="dfn"} (i.e., a sequence of steps that need to be
completed in order to accomplish an activity), all web pages in the
process conform at the specified level or better. (Conformance is not
possible at a particular level if any page in the process does not
conform at that level or better.)

:::: {#example-1 .aside .example}
::: marker
Example
:::

An online store has a series of pages that are used to select and
purchase products. All pages in the series from start to finish
(checkout) conform in order for any page that is part of the process to
conform.
::::
::::::

:::: {#cc4 .section}
::: header-wrapper
#### 5.2.4 Only Accessibility-Supported Ways of Using Technologies {#x5-2-4-only-accessibility-supported-ways-of-using-technologies}

[](#cc4){.self-link aria-label="Permalink for Section 5.2.4"}
:::

Only
[accessibility-supported](#dfn-accessibility-supported "supported by users' assistive technologies as well as the accessibility features in browsers and other user agents"){#ref-for-dfn-accessibility-supported-3
.internalDFN link-type="dfn"} ways of using
[technologies](#dfn-technologies "mechanism for encoding instructions to be rendered, played or executed by user agents"){#ref-for-dfn-technologies-2
.internalDFN link-type="dfn"} are [relied
upon](#dfn-relied-upon "the content would not conform if that technology is turned off or is not supported"){#ref-for-dfn-relied-upon-2
.internalDFN link-type="dfn"} to satisfy the success criteria. Any
information or functionality that is provided in a way that is not
accessibility supported is also available in a way that is accessibility
supported. (See [Understanding accessibility
support](https://www.w3.org/WAI/WCAG22/Understanding/conformance#accessibility-support).)
::::

:::::: {#cc5 .section}
::: header-wrapper
#### 5.2.5 Non-Interference {#x5-2-5-non-interference}

[](#cc5){.self-link aria-label="Permalink for Section 5.2.5"}
:::

If
[technologies](#dfn-technologies "mechanism for encoding instructions to be rendered, played or executed by user agents"){#ref-for-dfn-technologies-3
.internalDFN link-type="dfn"} are used in a way that is not
[accessibility
supported](#dfn-accessibility-supported "supported by users' assistive technologies as well as the accessibility features in browsers and other user agents"){#ref-for-dfn-accessibility-supported-4
.internalDFN link-type="dfn"}, or if they are used in a non-conforming
way, then they do not block the ability of users to access the rest of
the page. In addition, the [web
page](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-15
.internalDFN link-type="dfn"} as a whole continues to meet the
conformance requirements under each of the following conditions:

1.  when any technology that is not [relied
    upon](#dfn-relied-upon "the content would not conform if that technology is turned off or is not supported"){#ref-for-dfn-relied-upon-3
    .internalDFN link-type="dfn"} is turned on in a user agent,
2.  when any technology that is not relied upon is turned off in a user
    agent, and
3.  when any technology that is not relied upon is not supported by a
    user agent

In addition, the following success criteria apply to all content on the
page, including content that is not otherwise relied upon to meet
conformance, because failure to meet them could interfere with any use
of the page:

- **1.4.2 - Audio Control**,
- **2.1.2 - No Keyboard Trap**,
- **2.3.1 - Three Flashes or Below Threshold**, and
- **2.2.2 - Pause, Stop, Hide**.

:::: {#issue-container-generatedID-50 .note role="note"}
::: {#h-note-50 .note-title .marker role="heading" aria-level="5"}
Note
:::

If a page cannot conform (for example, a conformance test page or an
example page), it cannot be included in the scope of conformance or in a
conformance claim.
::::

For more information, including examples, see [Understanding Conformance
Requirements](https://www.w3.org/WAI/WCAG22/Understanding/conformance#conformance-requirements).
::::::
::::::::::::::::::::::::::::

:::::::::::::: {#conformance-claims .section}
::: header-wrapper
### 5.3 Conformance Claims (Optional) {#x5-3-conformance-claims-optional}

[](#conformance-claims){.self-link
aria-label="Permalink for Section 5.3"}
:::

Conformance is defined only for [web
pages](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-16
.internalDFN link-type="dfn"}. However, a conformance claim may be made
to cover one page, a series of pages, or multiple related web pages.

:::::: {#conformance-required .section}
::: header-wrapper
#### 5.3.1 Required Components of a Conformance Claim {#x5-3-1-required-components-of-a-conformance-claim}

[](#conformance-required){.self-link
aria-label="Permalink for Section 5.3.1"}
:::

Conformance claims are **not required**. Authors can conform to WCAG 2.2
without making a claim. However, if a conformance claim is made, then
the conformance claim **must** include the following information:

1.  **Date** of the claim

2.  **Guidelines title, version and URI** \"Web Content Accessibility
    Guidelines 2.2 at <https://www.w3.org/TR/WCAG22/>\"

3.  **Conformance level** satisfied: (Level A, AA or AAA)

4.  **A concise description of the web pages**, such as a list of URIs
    for which the claim is made, including whether subdomains are
    included in the claim.

    :::: {#issue-container-generatedID-51 .note role="note"}
    ::: {#h-note-51 .note-title .marker role="heading" aria-level="5"}
    Note 1
    :::

    The web pages may be described by list or by an expression that
    describes all of the URIs included in the claim.
    ::::

    :::: {#issue-container-generatedID-52 .note role="note"}
    ::: {#h-note-52 .note-title .marker role="heading" aria-level="5"}
    Note 2
    :::

    Web-based products that do not have a URI prior to installation on
    the customer\'s website may have a statement that the product would
    conform when installed.
    ::::

5.  A list of the **[web content
    technologies](#dfn-technologies "mechanism for encoding instructions to be rendered, played or executed by user agents"){#ref-for-dfn-technologies-4
    .internalDFN link-type="dfn"} [relied
    upon](#dfn-relied-upon "the content would not conform if that technology is turned off or is not supported"){#ref-for-dfn-relied-upon-4
    .internalDFN link-type="dfn"}**.

:::: {#issue-container-generatedID-53 .note role="note"}
::: {#h-note-53 .note-title .marker role="heading" aria-level="5"}
Note 3
:::

If a conformance logo is used, it would constitute a claim and must be
accompanied by the required components of a conformance claim listed
above.
::::
::::::

:::::::: {#conformance-optional .section}
::: header-wrapper
#### 5.3.2 Optional Components of a Conformance Claim {#x5-3-2-optional-components-of-a-conformance-claim}

[](#conformance-optional){.self-link
aria-label="Permalink for Section 5.3.2"}
:::

In addition to the required components of a conformance claim above,
consider providing additional information to assist users. Recommended
additional information includes:

- A list of success criteria beyond the level of conformance claimed
  that have been met. This information should be provided in a form that
  users can use, preferably machine-readable metadata.
- A list of the specific technologies that are \" *used but not [relied
  upon](#dfn-relied-upon "the content would not conform if that technology is turned off or is not supported"){#ref-for-dfn-relied-upon-5
  .internalDFN link-type="dfn"}*.\"
- A list of user agents, including assistive technologies that were used
  to test the content.
- A list of specific accessibility characteristics of the content,
  provided in machine-readable metadata.
- Information about any additional steps taken that go beyond the
  success criteria to enhance accessibility.
- A machine-readable metadata version of the list of specific
  technologies that are [relied
  upon](#dfn-relied-upon "the content would not conform if that technology is turned off or is not supported"){#ref-for-dfn-relied-upon-6
  .internalDFN link-type="dfn"}.
- A machine-readable metadata version of the conformance claim.

:::: {#issue-container-generatedID-54 .note role="note"}
::: {#h-note-54 .note-title .marker role="heading" aria-level="5"}
Note 1
:::

Refer to [Understanding Conformance
Claims](https://www.w3.org/WAI/WCAG22/Understanding/conformance#conformance-claims)
for more information and example conformance claims.
::::

:::: {#issue-container-generatedID-55 .note role="note"}
::: {#h-note-55 .note-title .marker role="heading" aria-level="5"}
Note 2
:::

Refer to [Understanding
Metadata](https://www.w3.org/WAI/WCAG22/Understanding/understanding-metadata)
for more information about the use of metadata in conformance claims.
::::
::::::::
::::::::::::::

:::: {#conformance-partial .section}
::: header-wrapper
### 5.4 Statement of Partial Conformance - Third Party Content {#x5-4-statement-of-partial-conformance-third-party-content}

[](#conformance-partial){.self-link
aria-label="Permalink for Section 5.4"}
:::

Web pages that will later have additional content added can use a
\'statement of partial conformance\'. For example, an email program, a
blog, an article that allows users to add comments, or applications
supporting user-contributed content. Another example would be a page,
such as a portal or news site, composed of content aggregated from
multiple contributors, or sites that automatically insert content from
other sources over time, such as when advertisements are inserted
dynamically.

In these cases, it is not possible to know at the time of original
posting what the uncontrolled content of the pages will be. It is
important to note that the uncontrolled content can affect the
accessibility of the controlled content as well. Two options are
available:

1.  A determination of conformance can be made based on best knowledge.
    If a page of this type is monitored and repaired (non-conforming
    content is removed or brought into conformance) within two business
    days, then a determination or claim of conformance can be made
    since, except for errors in externally contributed content which are
    corrected or removed when encountered, the page conforms. No
    conformance claim can be made if it is not possible to monitor or
    correct non-conforming content;

    **OR**

2.  A \"statement of partial conformance\" may be made that the page
    does not conform, but could conform if certain parts were removed.
    The form of that statement would be, \"This page does not conform,
    but would conform to WCAG 2.2 at level X if the following parts from
    uncontrolled sources were removed.\" In addition, the following
    would also be true of uncontrolled content that is described in the
    statement of partial conformance:

    1.  It is not content that is under the author\'s control.
    2.  It is described in a way that users can identify (e.g., they
        cannot be described as \"all parts that we do not control\"
        unless they are clearly marked as such.)
::::

:::: {#conformance-partial-lang .section}
::: header-wrapper
### 5.5 Statement of Partial Conformance - Language {#x5-5-statement-of-partial-conformance-language}

[](#conformance-partial-lang){.self-link
aria-label="Permalink for Section 5.5"}
:::

A \"statement of partial conformance due to language\" may be made when
the page does not conform, but would conform if [accessibility
support](#dfn-accessibility-supported "supported by users' assistive technologies as well as the accessibility features in browsers and other user agents"){#ref-for-dfn-accessibility-supported-5
.internalDFN link-type="dfn"} existed for (all of) the language(s) used
on the page. The form of that statement would be, \"This page does not
conform, but would conform to WCAG 2.2 at level X if accessibility
support existed for the following language(s):\"
::::

:::: {#privacy-summary .section .informative}
::: header-wrapper
### 5.6 Privacy Considerations {#x5-6-privacy-considerations}

[](#privacy-summary){.self-link aria-label="Permalink for Section 5.6"}
:::

*This section is non-normative.*

Success criteria within this specification which the Working Group has
identified possible implications for privacy, either by providing
protections for end users or which are important for website providers
to take in to consideration when implementing features designed to
protect user privacy, are listed below. This list reflects the current
understanding of the Working Group but other Success criteria may have
privacy implications that the Working Group is not aware of at the time
of publishing.

Success criteria within this specification that may relate to privacy
are:

- [2.2.6 Timeouts (AAA)](#timeouts)
- [3.3.7 Redundant Entry (A)](#redundant-entry)
::::

:::: {#security-summary .section .informative}
::: header-wrapper
### 5.7 Security Considerations {#x5-7-security-considerations}

[](#security-summary){.self-link aria-label="Permalink for Section 5.7"}
:::

*This section is non-normative.*

Success criteria within this specification which the Working Group has
identified possible implications for security, either by providing
protections for end users or which are important for website providers
to take in to consideration when implementing features designed to
protect user security, are listed below. This list reflects the current
understanding of the Working Group but other Success criteria may have
security implications that the Working Group is not aware of at the time
of publishing.

Success criteria within this specification that may relate to security
are:

- [1.1.1 Non-text Content (A)](#non-text-content)
- [1.3.5 Identify Input Purpose (AA)](#identify-input-purpose)
- [1.4.7 Low or No Background Audio (AAA)](#low-or-no-background-audio)
- [2.2.1 Timing Adjustable (A)](#timing-adjustable)
- [2.2.5 Re-authenticating (AAA)](#re-authenticating)
- [2.2.6 Timeouts (AAA)](#timeouts)
- [2.5.6 Concurrent Input Mechanisms
  (AAA)](#concurrent-input-mechanisms)
- [3.3.3 Error Suggestion (AA)](#error-suggestion)
- [3.3.7 Redundant Entry (A)](#redundant-entry)
- [3.3.8 Accessible Authentication (Minimum)
  (AA)](#accessible-authentication-minimum)
- [3.3.9 Accessible Authentication (Enhanced)
  (AAA)](#accessible-authentication-enhanced)
::::
::::::::::::::::::::::::::::::::::::::::::::::::::::

:::: {#glossary .section}
::: header-wrapper
## 6. Glossary {#x6-glossary}

[](#glossary){.self-link aria-label="Permalink for Section 6."}
:::

[abbreviation]{#dfn-abbreviations .dfn lt="abbreviations|abbreviation" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: shortened form of a word, phrase, or name where the abbreviation has
  not become part of the language

  :::: {#issue-container-generatedID-56 .note role="note"}
  ::: {#h-note-56 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  This includes initialisms and acronyms where:
  ::::

  1.  **initialisms** are shortened forms of a name or phrase made from
      the initial letters of words or syllables contained in that name
      or phrase

      :::: {#issue-container-generatedID-57 .note role="note"}
      ::: {#h-note-57 .note-title .marker role="heading" aria-level="3"}
      Note 2
      :::

      Not defined in all languages.
      ::::

      :::: {#example-2 .aside .example}
      ::: marker
      Example 1
      :::

      SNCF is a French initialism that contains the initial letters of
      the [Société Nationale des Chemins de Fer]{lang="fr"}, the French
      national railroad.
      ::::

      :::: {#example-3 .aside .example}
      ::: marker
      Example 2
      :::

      ESP is an initialism for extrasensory perception.
      ::::

  2.  **acronyms** are abbreviated forms made from the initial letters
      or parts of other words (in a name or phrase) which may be
      pronounced as a word

      :::: {#example-4 .aside .example}
      ::: marker
      Example 3
      :::

      NOAA is an acronym made from the initial letters of the National
      Oceanic and Atmospheric Administration in the United States.
      ::::

  :::: {#issue-container-generatedID-58 .note role="note"}
  ::: {#h-note-58 .note-title .marker role="heading" aria-level="3"}
  Note 3
  :::

  Some companies have adopted what used to be an initialism as their
  company name. In these cases, the new name of the company is the
  letters (for example, Ecma) and the word is no longer considered an
  abbreviation.
  ::::

[accessibility supported]{#dfn-accessibility-supported .dfn lt="accessibility-supported|accessibility support|accessibility supported" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: supported by users\' [assistive
  technologies](#dfn-assistive-technologies "hardware and/or software that acts as a user agent, or along with a mainstream user agent, to provide functionality to meet the requirements of users with disabilities that go beyond those offered by mainstream user agents"){#ref-for-dfn-assistive-technologies-6
  .internalDFN link-type="dfn"} as well as the accessibility features in
  browsers and other [user
  agents](#dfn-user-agents "any software that retrieves and presents web content for users"){#ref-for-dfn-user-agents-8
  .internalDFN link-type="dfn"}

  To qualify as an accessibility-supported use of a web content
  technology (or feature of a technology), both 1 and 2 must be
  satisfied for a web content technology (or feature):

  1.  **The way that the [web content
      technology](#dfn-technologies "mechanism for encoding instructions to be rendered, played or executed by user agents"){#ref-for-dfn-technologies-5
      .internalDFN link-type="dfn"} is used must be supported by users\'
      assistive technology (AT).** This means that the way that the
      technology is used has been tested for interoperability with
      users\' assistive technology in the [human
      language(s)](#dfn-human-language-s "language that is spoken, written or signed (through visual or tactile means) to communicate with humans"){#ref-for-dfn-human-language-s-4
      .internalDFN link-type="dfn"} of the content,

      **AND**

  2.  **The web content technology must have accessibility-supported
      user agents that are available to users.** This means that at
      least one of the following four statements is true:

      1.  The technology is supported natively in widely-distributed
          user agents that are also accessibility supported (such as
          [HTML]{.abbr title="HyperText Markup Language"} and CSS);

          **OR**

      2.  The technology is supported in a widely-distributed plug-in
          that is also accessibility supported;

          **OR**

      3.  The content is available in a closed environment, such as a
          university or corporate network, where the user agent required
          by the technology and used by the organization is also
          accessibility supported;

          **OR**

      4.  The user agent(s) that support the technology are
          accessibility supported and are available for download or
          purchase in a way that:

          - does not cost a person with a disability any more than a
            person without a disability **and**
          - is as easy to find and obtain for a person with a disability
            as it is for a person without disabilities.

  :::: {#issue-container-generatedID-59 .note role="note"}
  ::: {#h-note-59 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  The Accessibility Guidelines Working Group and the [W3C]{.abbr
  title="World Wide Web Consortium"} do not specify which or how much
  support by assistive technologies there must be for a particular use
  of a web technology in order for it to be classified as accessibility
  supported. (See [Level of Assistive Technology Support Needed for
  \"Accessibility
  Support\"](https://www.w3.org/WAI/WCAG21/Understanding/conformance#support-level).)
  ::::

  :::: {#issue-container-generatedID-60 .note role="note"}
  ::: {#h-note-60 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  Web technologies can be used in ways that are not accessibility
  supported as long as they are not [relied
  upon](#dfn-relied-upon "the content would not conform if that technology is turned off or is not supported"){#ref-for-dfn-relied-upon-7
  .internalDFN link-type="dfn"} and the page as a whole meets the
  conformance requirements, including [Conformance Requirement 4](#cc4)
  and [Conformance Requirement 5](#cc5).
  ::::

  :::: {#issue-container-generatedID-61 .note role="note"}
  ::: {#h-note-61 .note-title .marker role="heading" aria-level="3"}
  Note 3
  :::

  When a [web
  technology](#dfn-technologies "mechanism for encoding instructions to be rendered, played or executed by user agents"){#ref-for-dfn-technologies-6
  .internalDFN link-type="dfn"} is used in a way that is \"accessibility
  supported,\" it does not imply that the entire technology or all uses
  of the technology are supported. Most technologies, including
  [HTML]{.abbr title="HyperText Markup Language"}, lack support for at
  least one feature or use. Pages conform to WCAG only if the uses of
  the technology that are accessibility supported can be relied upon to
  meet WCAG requirements.
  ::::

  :::: {#issue-container-generatedID-62 .note role="note"}
  ::: {#h-note-62 .note-title .marker role="heading" aria-level="3"}
  Note 4
  :::

  When citing web content technologies that have multiple versions, the
  version(s) supported should be specified.
  ::::

  :::: {#issue-container-generatedID-63 .note role="note"}
  ::: {#h-note-63 .note-title .marker role="heading" aria-level="3"}
  Note 5
  :::

  One way for authors to locate uses of a technology that are
  accessibility supported would be to consult compilations of uses that
  are documented to be accessibility supported. (See [Understanding
  Accessibility-Supported Web Technology
  Uses](https://www.w3.org/WAI/WCAG21/Understanding/conformance#documented-lists).)
  Authors, companies, technology vendors, or others may document
  accessibility-supported ways of using web content technologies.
  However, all ways of using technologies in the documentation would
  need to meet the definition of accessibility-supported Web content
  technologies above.
  ::::

[alternative for time-based media]{#dfn-alternative-for-time-based-media .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: document including correctly sequenced text descriptions of time-based
  visual and auditory information and providing a means for achieving
  the outcomes of any time-based interaction

  :::: {#issue-container-generatedID-64 .note role="note"}
  ::: {#h-note-64 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  A screenplay used to create the synchronized media content would meet
  this definition only if it was corrected to accurately represent the
  final synchronized media after editing.
  ::::

[ambiguous to users in general]{#dfn-ambiguous-to-users-in-general .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: the purpose cannot be determined from the link and all information of
  the web page presented to the user simultaneously with the link (i.e.,
  readers without disabilities would not know what a link would do until
  they activated it)

  :::: {#example-5 .aside .example}
  ::: marker
  Example
  :::

  The word guava in the following sentence \"One of the notable exports
  is guava\" is a link. The link could lead to a definition of guava, a
  chart listing the quantity of guava exported or a photograph of people
  harvesting guava. Until the link is activated, all readers are unsure
  and the person with a disability is not at any disadvantage.
  ::::

[ASCII art]{#dfn-ascii-art .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: picture created by a spatial arrangement of characters or glyphs
  (typically from the 95 printable characters defined by ASCII)

[assistive technology]{#dfn-assistive-technologies .dfn lt="assistive technologies|assistive technology" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"} (as used in this document)

: hardware and/or software that acts as a [user
  agent](#dfn-user-agents "any software that retrieves and presents web content for users"){#ref-for-dfn-user-agents-9
  .internalDFN link-type="dfn"}, or along with a mainstream user agent,
  to provide functionality to meet the requirements of users with
  disabilities that go beyond those offered by mainstream user agents

  :::: {#issue-container-generatedID-65 .note role="note"}
  ::: {#h-note-65 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  Functionality provided by assistive technology includes alternative
  presentations (e.g., as synthesized speech or magnified content),
  alternative input methods (e.g., voice), additional navigation or
  orientation mechanisms, and content transformations (e.g., to make
  tables more accessible).
  ::::

  :::: {#issue-container-generatedID-66 .note role="note"}
  ::: {#h-note-66 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  Assistive technologies often communicate data and messages with
  mainstream user agents by using and monitoring APIs.
  ::::

  :::: {#issue-container-generatedID-67 .note role="note"}
  ::: {#h-note-67 .note-title .marker role="heading" aria-level="3"}
  Note 3
  :::

  The distinction between mainstream user agents and assistive
  technologies is not absolute. Many mainstream user agents provide some
  features to assist individuals with disabilities. The basic difference
  is that mainstream user agents target broad and diverse audiences that
  usually include people with and without disabilities. Assistive
  technologies target narrowly defined populations of users with
  specific disabilities. The assistance provided by an assistive
  technology is more specific and appropriate to the needs of its target
  users. The mainstream user agent may provide important functionality
  to assistive technologies like retrieving web content from program
  objects or parsing markup into identifiable bundles.
  ::::

  :::: {#example-6 .aside .example}
  ::: marker
  Example
  :::

  Assistive technologies that are important in the context of this
  document include the following:

  - screen magnifiers, and other visual reading assistants, which are
    used by people with visual, perceptual and physical print
    disabilities to change text font, size, spacing, color,
    synchronization with speech, etc. in order to improve the visual
    readability of rendered text and images;
  - screen readers, which are used by people who are blind to read
    textual information through synthesized speech or braille;
  - text-to-speech software, which is used by some people with
    cognitive, language, and learning disabilities to convert text into
    synthetic speech;
  - speech recognition software, which may be used by people who have
    some physical disabilities;
  - alternative keyboards, which are used by people with certain
    physical disabilities to simulate the keyboard (including alternate
    keyboards that use head pointers, single switches, sip/puff and
    other special input devices.);
  - alternative pointing devices, which are used by people with certain
    physical disabilities to simulate mouse pointing and button
    activations.
  ::::

[audio]{#dfn-audio .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: the technology of sound reproduction

  :::: {#issue-container-generatedID-68 .note role="note"}
  ::: {#h-note-68 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  Audio can be created synthetically (including speech synthesis),
  recorded from real world sounds, or both.
  ::::

[audio description]{#dfn-audio-descriptions .dfn lt="audio descriptions|audio description" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: narration added to the soundtrack to describe important visual details
  that cannot be understood from the main soundtrack alone

  :::: {#issue-container-generatedID-69 .note role="note"}
  ::: {#h-note-69 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  Audio description of
  [video](#dfn-video "the technology of moving or sequenced pictures or images"){#ref-for-dfn-video-4
  .internalDFN link-type="dfn"} provides information about actions,
  characters, scene changes, on-screen text, and other visual content.
  ::::

  :::: {#issue-container-generatedID-70 .note role="note"}
  ::: {#h-note-70 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  In standard audio description, narration is added during existing
  pauses in dialogue. (See also [extended audio
  description](#dfn-extended-audio-description "audio description that is added to an audiovisual presentation by pausing the video so that there is time to add additional description"){#ref-for-dfn-extended-audio-description-2
  .internalDFN link-type="dfn"}.)
  ::::

  :::: {#issue-container-generatedID-71 .note role="note"}
  ::: {#h-note-71 .note-title .marker role="heading" aria-level="3"}
  Note 3
  :::

  Where all of the
  [video](#dfn-video "the technology of moving or sequenced pictures or images"){#ref-for-dfn-video-5
  .internalDFN link-type="dfn"} information is already provided in
  existing
  [audio](#dfn-audio "the technology of sound reproduction"){#ref-for-dfn-audio-4
  .internalDFN link-type="dfn"}, no additional audio description is
  necessary.
  ::::

  :::: {#issue-container-generatedID-72 .note role="note"}
  ::: {#h-note-72 .note-title .marker role="heading" aria-level="3"}
  Note 4
  :::

  Also called \"video description\" and \"descriptive narration.\"
  ::::

[audio-only]{#dfn-audio-only .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: a time-based presentation that contains only
  [audio](#dfn-audio "the technology of sound reproduction"){#ref-for-dfn-audio-5
  .internalDFN link-type="dfn"} (no
  [video](#dfn-video "the technology of moving or sequenced pictures or images"){#ref-for-dfn-video-6
  .internalDFN link-type="dfn"} and no interaction)

[blinking]{#dfn-blinking .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: switch back and forth between two visual states in a way that is meant
  to draw attention

  :::: {#issue-container-generatedID-73 .note role="note"}
  ::: {#h-note-73 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  See also
  [flash](#dfn-flashes "a pair of opposing changes in relative luminance that can cause seizures in some people if it is large enough and in the right frequency range"){#ref-for-dfn-flashes-3
  .internalDFN link-type="dfn"}. It is possible for something to be
  large enough and blink brightly enough at the right frequency to be
  also classified as a flash.
  ::::

[blocks of text]{#dfn-blocks-of-text .dfn lt="block of text|blocks of text" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: more than one sentence of text

[CAPTCHA]{#dfn-captcha .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: initialism for \"Completely Automated Public Turing test to tell
  Computers and Humans Apart\"

  :::: {#issue-container-generatedID-74 .note role="note"}
  ::: {#h-note-74 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  CAPTCHA tests often involve asking the user to type in text that is
  displayed in an obscured image or audio file.
  ::::

  :::: {#issue-container-generatedID-75 .note role="note"}
  ::: {#h-note-75 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  A Turing test is any system of tests designed to differentiate a human
  from a computer. It is named after famed computer scientist Alan
  Turing. The term was coined by researchers at Carnegie Mellon
  University.
  ::::

[captions]{#dfn-captions .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: synchronized visual and/or [text
  alternative](#dfn-text-alternative "Text that is programmatically associated with non-text content or referred to from text that is programmatically associated with non-text content. Programmatically associated text is text whose location can be programmatically determined from the non-text content."){#ref-for-dfn-text-alternative-2
  .internalDFN link-type="dfn"} for both speech and non-speech audio
  information needed to understand the media content

  :::: {#issue-container-generatedID-76 .note role="note"}
  ::: {#h-note-76 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  Captions are similar to dialogue-only subtitles except captions convey
  not only the content of spoken dialogue, but also equivalents for
  non-dialogue audio information needed to understand the program
  content, including sound effects, music, laughter, speaker
  identification and location.
  ::::

  :::: {#issue-container-generatedID-77 .note role="note"}
  ::: {#h-note-77 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  Closed Captions are equivalents that can be turned on and off with
  some players.
  ::::

  :::: {#issue-container-generatedID-78 .note role="note"}
  ::: {#h-note-78 .note-title .marker role="heading" aria-level="3"}
  Note 3
  :::

  Open Captions are any captions that cannot be turned off. For example,
  if the captions are visual equivalent [images of
  text](#dfn-images-of-text "text that has been rendered in a non-text form (e.g., an image) in order to achieve a particular visual effect"){#ref-for-dfn-images-of-text-7
  .internalDFN link-type="dfn"} embedded in
  [video](#dfn-video "the technology of moving or sequenced pictures or images"){#ref-for-dfn-video-7
  .internalDFN link-type="dfn"}.
  ::::

  :::: {#issue-container-generatedID-79 .note role="note"}
  ::: {#h-note-79 .note-title .marker role="heading" aria-level="3"}
  Note 4
  :::

  Captions should not obscure or obstruct relevant information in the
  video.
  ::::

  :::: {#issue-container-generatedID-80 .note role="note"}
  ::: {#h-note-80 .note-title .marker role="heading" aria-level="3"}
  Note 5
  :::

  In some countries, captions are called subtitles.
  ::::

  :::: {#issue-container-generatedID-81 .note role="note"}
  ::: {#h-note-81 .note-title .marker role="heading" aria-level="3"}
  Note 6
  :::

  [Audio
  descriptions](#dfn-audio-descriptions "narration added to the soundtrack to describe important visual details that cannot be understood from the main soundtrack alone"){#ref-for-dfn-audio-descriptions-4
  .internalDFN link-type="dfn"} can be, but do not need to be, captioned
  since they are descriptions of information that is already presented
  visually.
  ::::

[changes of context]{#dfn-change-of-context .dfn lt="change of context|changes of context" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: major changes that, if made without user awareness, can disorient
  users who are not able to view the entire page simultaneously

  Changes in context include changes of:

  - [user
    agent](#dfn-user-agents "any software that retrieves and presents web content for users"){#ref-for-dfn-user-agents-10
    .internalDFN link-type="dfn"};
  - [viewport](#dfn-viewport "object in which the user agent presents content"){#ref-for-dfn-viewport-2
    .internalDFN link-type="dfn"};
  - focus;
  - [content](#dfn-content "information and sensory experience to be communicated to the user by means of a user agent, including code or markup that defines the content's structure, presentation, and interactions"){#ref-for-dfn-content-2
    .internalDFN link-type="dfn"} that changes the meaning of the [web
    page](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-17
    .internalDFN link-type="dfn"}

  :::: {#issue-container-generatedID-82 .note role="note"}
  ::: {#h-note-82 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  A change of content is not always a change of context. Changes in
  content, such as an expanding outline, dynamic menu, or a tab control
  do not necessarily change the context, unless they also change one of
  the above (e.g., focus).
  ::::

  :::: {#example-7 .aside .example}
  ::: marker
  Example
  :::

  Opening a new window, moving focus to a different component, going to
  a new page (including anything that would look to a user as if they
  had moved to a new page) or significantly re-arranging the content of
  a page are examples of changes of context.
  ::::

[cognitive function test]{#dfn-cognitive-function-test .dfn lt="Cognitive function test|cognitive function test" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: New

  A task that requires the user to remember, manipulate, or transcribe
  information. Examples include, but are not limited to:

  - memorization, such as remembering a username, password, set of
    characters, images, or patterns. The common identifiers name,
    e-mail, and phone number are not considered cognitive function tests
    as they are personal to the user and consistent across websites;
  - transcription, such as typing in characters;
  - use of correct spelling;
  - performance of calculations;
  - solving of puzzles.

[conformance]{#dfn-conform .dfn lt="conform|conformance" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: satisfying all the requirements of a given standard, guideline or
  specification

[conforming alternate version]{#dfn-conforming-alternate-versions .dfn lt="conforming alternate versions|conforming alternate version" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: version that

  1.  conforms at the designated level, and

  2.  provides all of the same information and
      [functionality](#dfn-functionality "processes and outcomes achievable through user action"){#ref-for-dfn-functionality-7
      .internalDFN link-type="dfn"} in the same [human
      language](#dfn-human-language-s "language that is spoken, written or signed (through visual or tactile means) to communicate with humans"){#ref-for-dfn-human-language-s-5
      .internalDFN link-type="dfn"}, and

  3.  is as up to date as the non-conforming content, and

  4.  for which at least one of the following is true:

      1.  the conforming version can be reached from the non-conforming
          page via an
          [accessibility-supported](#dfn-accessibility-supported "supported by users' assistive technologies as well as the accessibility features in browsers and other user agents"){#ref-for-dfn-accessibility-supported-6
          .internalDFN link-type="dfn"}
          [mechanism](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-18
          .internalDFN link-type="dfn"}, or
      2.  the non-conforming version can only be reached from the
          conforming version, or
      3.  the non-conforming version can only be reached from a
          conforming page that also provides a mechanism to reach the
          conforming version

  :::: {#issue-container-generatedID-83 .note role="note"}
  ::: {#h-note-83 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  In this definition, \"can only be reached\" means that there is some
  mechanism, such as a conditional redirect, that prevents a user from
  \"reaching\" (loading) the non-conforming page unless the user had
  just come from the conforming version.
  ::::

  :::: {#issue-container-generatedID-84 .note role="note"}
  ::: {#h-note-84 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  The alternate version does not need to be matched page for page with
  the original (e.g., the conforming alternate version may consist of
  multiple pages).
  ::::

  :::: {#issue-container-generatedID-85 .note role="note"}
  ::: {#h-note-85 .note-title .marker role="heading" aria-level="3"}
  Note 3
  :::

  If multiple language versions are available, then conforming alternate
  versions are required for each language offered.
  ::::

  :::: {#issue-container-generatedID-86 .note role="note"}
  ::: {#h-note-86 .note-title .marker role="heading" aria-level="3"}
  Note 4
  :::

  Alternate versions may be provided to accommodate different technology
  environments or user groups. Each version should be as conformant as
  possible. One version would need to be fully conformant in order to
  meet [conformance requirement 1](#cc1).
  ::::

  :::: {#issue-container-generatedID-87 .note role="note"}
  ::: {#h-note-87 .note-title .marker role="heading" aria-level="3"}
  Note 5
  :::

  The conforming alternative version does not need to reside within the
  scope of conformance, or even on the same website, as long as it is as
  freely available as the non-conforming version.
  ::::

  :::: {#issue-container-generatedID-88 .note role="note"}
  ::: {#h-note-88 .note-title .marker role="heading" aria-level="3"}
  Note 6
  :::

  Alternate versions should not be confused with [supplementary
  content](#dfn-supplementary-content "additional content that illustrates or clarifies the primary content"){#ref-for-dfn-supplementary-content-2
  .internalDFN link-type="dfn"}, which support the original page and
  enhance comprehension.
  ::::

  :::: {#issue-container-generatedID-89 .note role="note"}
  ::: {#h-note-89 .note-title .marker role="heading" aria-level="3"}
  Note 7
  :::

  Setting user preferences within the content to produce a conforming
  version is an acceptable mechanism for reaching another version as
  long as the method used to set the preferences is accessibility
  supported.
  ::::

  See [Understanding Conforming Alternate
  Versions](https://www.w3.org/WAI/WCAG21/Understanding/conformance#conforming-alt-versions)

[content]{#dfn-content .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"} (web content)

: information and sensory experience to be communicated to the user by
  means of a [user
  agent](#dfn-user-agents "any software that retrieves and presents web content for users"){#ref-for-dfn-user-agents-11
  .internalDFN link-type="dfn"}, including code or markup that defines
  the content\'s
  [structure](#dfn-structure "The way the parts of a web page are organized in relation to each other; and The way a collection of web pages is organized"){#ref-for-dfn-structure-2
  .internalDFN link-type="dfn"},
  [presentation](#dfn-presentation "rendering of the content in a form to be perceived by users"){#ref-for-dfn-presentation-6
  .internalDFN link-type="dfn"}, and interactions

[context-sensitive help]{#dfn-context-sensitive-help .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: help text that provides information related to the function currently
  being performed

  :::: {#issue-container-generatedID-90 .note role="note"}
  ::: {#h-note-90 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  Clear labels can act as context-sensitive help.
  ::::

[contrast ratio]{#dfn-contrast-ratio .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: (L1 + 0.05) / (L2 + 0.05), where

  - L1 is the [relative
    luminance](#dfn-relative-luminance "the relative brightness of any point in a colorspace, normalized to 0 for darkest black and 1 for lightest white"){#ref-for-dfn-relative-luminance-1
    .internalDFN link-type="dfn"} of the lighter of the colors, and
  - L2 is the [relative
    luminance](#dfn-relative-luminance "the relative brightness of any point in a colorspace, normalized to 0 for darkest black and 1 for lightest white"){#ref-for-dfn-relative-luminance-2
    .internalDFN link-type="dfn"} of the darker of the colors.

  :::: {#issue-container-generatedID-91 .note role="note"}
  ::: {#h-note-91 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  Contrast ratios can range from 1 to 21 (commonly written 1:1 to 21:1).
  ::::

  :::: {#issue-container-generatedID-92 .note role="note"}
  ::: {#h-note-92 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  Because authors do not have control over user settings as to how text
  is rendered (for example font smoothing or anti-aliasing), the
  contrast ratio for text can be evaluated with anti-aliasing turned
  off.
  ::::

  :::: {#issue-container-generatedID-93 .note role="note"}
  ::: {#h-note-93 .note-title .marker role="heading" aria-level="3"}
  Note 3
  :::

  For the purpose of Success Criteria 1.4.3 and 1.4.6, contrast is
  measured with respect to the specified background over which the text
  is rendered in normal usage. If no background color is specified, then
  white is assumed.
  ::::

  :::: {#issue-container-generatedID-94 .note role="note"}
  ::: {#h-note-94 .note-title .marker role="heading" aria-level="3"}
  Note 4
  :::

  Background color is the specified color of content over which the text
  is to be rendered in normal usage. It is a failure if no background
  color is specified when the text color is specified, because the
  user\'s default background color is unknown and cannot be evaluated
  for sufficient contrast. For the same reason, it is a failure if no
  text color is specified when a background color is specified.
  ::::

  :::: {#issue-container-generatedID-95 .note role="note"}
  ::: {#h-note-95 .note-title .marker role="heading" aria-level="3"}
  Note 5
  :::

  When there is a border around the letter, the border can add contrast
  and would be used in calculating the contrast between the letter and
  its background. A narrow border around the letter would be used as the
  letter. A wide border around the letter that fills in the inner
  details of the letters acts as a halo and would be considered
  background.
  ::::

  :::: {#issue-container-generatedID-96 .note role="note"}
  ::: {#h-note-96 .note-title .marker role="heading" aria-level="3"}
  Note 6
  :::

  WCAG conformance should be evaluated for color pairs specified in the
  content that an author would expect to appear adjacent in typical
  presentation. Authors need not consider unusual presentations, such as
  color changes made by the user agent, except where caused by authors\'
  code.
  ::::

[correct reading sequence]{#dfn-correct-reading-sequence .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: any sequence where words and paragraphs are presented in an order that
  does not change the meaning of the content

[CSS pixel]{#dfn-css-pixels .dfn lt="CSS pixels|CSS pixel" plurals="css pixels" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: visual angle of about 0.0213 degrees

  A CSS pixel is the canonical unit of measure for all lengths and
  measurements in CSS. This unit is density-independent, and distinct
  from actual hardware pixels present in a display. User agents and
  operating systems should ensure that a CSS pixel is set as closely as
  possible to the [CSS Values and Units Module Level 3 reference
  pixel](https://www.w3.org/TR/css3-values/#reference-pixel)
  \[[css3-values](#bib-css3-values "CSS Values and Units Module Level 3"){.bibref
  link-type="biblio"}\], which takes into account the physical
  dimensions of the display and the assumed viewing distance (factors
  that cannot be determined by content authors).

[down-event]{#dfn-down-event .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: platform event that occurs when the trigger stimulus of a pointer is
  depressed

  The down-event may have different names on different platforms, such
  as \"touchstart\" or \"mousedown\".

[dragging movement]{#dfn-dragging-movements .dfn lt="dragging movements|dragging movement" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: New

  an operation where the pointer engages with an element on the
  [down-event](#dfn-down-event "platform event that occurs when the trigger stimulus of a pointer is depressed"){#ref-for-dfn-down-event-2
  .internalDFN link-type="dfn"} and the element (or a representation of
  its position) follows the pointer until an
  [up-event](#dfn-up-event "platform event that occurs when the trigger stimulus of a pointer is released"){#ref-for-dfn-up-event-2
  .internalDFN link-type="dfn"}

  :::: {#issue-container-generatedID-97 .note role="note"}
  ::: {#h-note-97 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  Examples of draggable elements include list items, text elements, and
  images.
  ::::

[emergency]{#dfn-emergency .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: a sudden, unexpected situation or occurrence that requires immediate
  action to preserve health, safety, or property

[essential]{#dfn-essential .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: if removed, would fundamentally change the information or
  functionality of the content, **and** information and functionality
  cannot be achieved in another way that would conform

[extended audio description]{#dfn-extended-audio-description .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: audio description that is added to an audiovisual presentation by
  pausing the
  [video](#dfn-video "the technology of moving or sequenced pictures or images"){#ref-for-dfn-video-8
  .internalDFN link-type="dfn"} so that there is time to add additional
  description

  :::: {#issue-container-generatedID-98 .note role="note"}
  ::: {#h-note-98 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  This technique is only used when the sense of the
  [video](#dfn-video "the technology of moving or sequenced pictures or images"){#ref-for-dfn-video-9
  .internalDFN link-type="dfn"} would be lost without the additional
  [audio
  description](#dfn-audio-descriptions "narration added to the soundtrack to describe important visual details that cannot be understood from the main soundtrack alone"){#ref-for-dfn-audio-descriptions-5
  .internalDFN link-type="dfn"} and the pauses between
  dialogue/narration are too short.
  ::::

[flash]{#dfn-flashes .dfn lt="flashes|flash" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: a pair of opposing changes in [relative
  luminance](#dfn-relative-luminance "the relative brightness of any point in a colorspace, normalized to 0 for darkest black and 1 for lightest white"){#ref-for-dfn-relative-luminance-3
  .internalDFN link-type="dfn"} that can cause seizures in some people
  if it is large enough and in the right frequency range

  :::: {#issue-container-generatedID-99 .note role="note"}
  ::: {#h-note-99 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  See [general flash and red flash
  thresholds](#dfn-general-flash-and-red-flash-thresholds "a flash or rapidly changing image sequence is below the threshold (i.e., content passes) if any of the following are true:"){#ref-for-dfn-general-flash-and-red-flash-thresholds-2
  .internalDFN link-type="dfn"} for information about types of flash
  that are not allowed.
  ::::

  :::: {#issue-container-generatedID-100 .note role="note"}
  ::: {#h-note-100 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  See also
  [blinking](#dfn-blinking "switch back and forth between two visual states in a way that is meant to draw attention"){#ref-for-dfn-blinking-2
  .internalDFN link-type="dfn"}.
  ::::

[focus indicator]{#dfn-focus-indicator .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: New

  pixels that are changed to visually indicate when a [user interface
  component](#dfn-user-interface-components "a part of the content that is perceived by users as a single control for a distinct function"){#ref-for-dfn-user-interface-components-14
  .internalDFN link-type="dfn"} is in a focused
  [state](#dfn-states "dynamic property expressing characteristics of a user interface component that may change in response to user action or automated processes"){#ref-for-dfn-states-3
  .internalDFN link-type="dfn"}

[functionality]{#dfn-functionality .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: [processes](#dfn-processes "series of user actions where each action is required in order to complete an activity"){#ref-for-dfn-processes-6
  .internalDFN link-type="dfn"} and outcomes achievable through user
  action

[general flash and red flash thresholds]{#dfn-general-flash-and-red-flash-thresholds .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: a
  [flash](#dfn-flashes "a pair of opposing changes in relative luminance that can cause seizures in some people if it is large enough and in the right frequency range"){#ref-for-dfn-flashes-4
  .internalDFN link-type="dfn"} or rapidly changing image sequence is
  below the threshold (i.e., content **passes**) if any of the following
  are true:

  - there are no more than three **general flashes** and / or no more
    than three **red flashes** within any one-second period; or
  - the combined area of flashes occurring concurrently occupies no more
    than a total of .006 steradians within any 10 degree visual field on
    the screen (25% of any 10 degree visual field on the screen) at
    typical viewing distance

  where:

  - A **general flash** is defined as a pair of opposing changes in
    [relative
    luminance](#dfn-relative-luminance "the relative brightness of any point in a colorspace, normalized to 0 for darkest black and 1 for lightest white"){#ref-for-dfn-relative-luminance-4
    .internalDFN link-type="dfn"} of 10% or more of the maximum relative
    luminance (1.0) where the relative luminance of the darker image is
    below 0.80; and where \"a pair of opposing changes\" is an increase
    followed by a decrease, or a decrease followed by an increase, and
  - A **red flash** is defined as any pair of opposing transitions
    involving a saturated red

  *Exception:* Flashing that is a fine, balanced, pattern such as white
  noise or an alternating checkerboard pattern with \"squares\" smaller
  than 0.1 degree (of visual field at typical viewing distance) on a
  side does not violate the thresholds.

  :::: {#issue-container-generatedID-101 .note role="note"}
  ::: {#h-note-101 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  For general software or web content, using a 341 x 256 pixel rectangle
  anywhere on the displayed screen area when the content is viewed at
  1024 x 768 pixels will provide a good estimate of a 10 degree visual
  field for standard screen sizes and viewing distances (e.g., 15-17
  inch screen at 22-26 inches). This resolution of 75 - 85 ppi is known
  to be lower, and thus more conservative than the nominal CSS pixel
  resolution of 96 ppi in CSS specifications. Higher resolutions
  displays showing the same rendering of the content yield smaller and
  safer images so it is lower resolutions that are used to define the
  thresholds.
  ::::

  :::: {#issue-container-generatedID-102 .note role="note"}
  ::: {#h-note-102 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  A transition is the change in relative luminance (or relative
  luminance/color for red flashing) between adjacent peaks and valleys
  in a plot of relative luminance (or relative luminance/color for red
  flashing) measurement against time. A flash consists of two opposing
  transitions.
  ::::

  :::: {#issue-container-generatedID-103 .note role="note"}
  ::: {#h-note-103 .note-title .marker role="heading" aria-level="3"}
  Note 3
  :::

  The new working definition in the field for **\"pair of opposing
  transitions involving a saturated red\"** (from WCAG 2.2) is a pair of
  opposing transitions where, one transition is either to or from a
  state with a value R/(R + G + B) that is greater than or equal to 0.8,
  and the difference between states is more than 0.2 (unitless) in the
  CIE 1976 UCS chromaticity diagram.
  \[[ISO_9241-391](#bib-iso_9241-391 "Ergonomics of human-system interaction—Part 391: Requirements, analysis and compliance test methods for the reduction of photosensitive seizures"){.bibref
  link-type="biblio"}\]
  ::::

  :::: {#issue-container-generatedID-104 .note role="note"}
  ::: {#h-note-104 .note-title .marker role="heading" aria-level="3"}
  Note 4
  :::

  Tools are available that will carry out analysis from video screen
  capture. However, no tool is necessary to evaluate for this condition
  if flashing is less than or equal to 3 flashes in any one second.
  Content automatically passes (see #1 and #2 above).
  ::::

[human language]{#dfn-human-language-s .dfn lt="human languages|human language(s)|human language" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: language that is spoken, written or signed (through visual or tactile
  means) to communicate with humans

  :::: {#issue-container-generatedID-105 .note role="note"}
  ::: {#h-note-105 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  See also [sign
  language](#dfn-sign-language "a language using combinations of movements of the hands and arms, facial expressions, or body positions to convey meaning"){#ref-for-dfn-sign-language-1
  .internalDFN link-type="dfn"}.
  ::::

[idiom]{#dfn-idioms .dfn lt="idioms|idiom" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: phrase whose meaning cannot be deduced from the meaning of the
  individual words and the specific words cannot be changed without
  losing the meaning

  :::: {#issue-container-generatedID-106 .note role="note"}
  ::: {#h-note-106 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  Idioms cannot be translated directly, word for word, without losing
  their (cultural or language-dependent) meaning.
  ::::

  :::: {#example-8 .aside .example}
  ::: marker
  Example 1
  :::

  In English, \"spilling the beans\" means \"revealing a secret.\"
  However, \"knocking over the beans\" or \"spilling the vegetables\"
  does not mean the same thing.
  ::::

  :::: {#example-9 .aside .example}
  ::: marker
  Example 2
  :::

  In Japanese, the phrase \"[さじを投げる]{lang="ja"}\" literally
  translates into \"he throws a spoon,\" but it means that there is
  nothing he can do and finally he gives up.
  ::::

  :::: {#example-10 .aside .example}
  ::: marker
  Example 3
  :::

  In Dutch, \"[Hij ging met de kippen op stok]{lang="nl"}\" literally
  translates into \"He went to roost with the chickens,\" but it means
  that he went to bed early.
  ::::

[image of text]{#dfn-images-of-text .dfn lt="images of text|image of text" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: text that has been rendered in a non-text form (e.g., an image) in
  order to achieve a particular visual effect

  :::: {#issue-container-generatedID-107 .note role="note"}
  ::: {#h-note-107 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  This does not include text that is part of a picture that contains
  significant other visual content.
  ::::

  :::: {#example-11 .aside .example}
  ::: marker
  Example
  :::

  A person\'s name on a nametag in a photograph.
  ::::

[informative]{#dfn-informative .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: for information purposes and not required for conformance

  :::: {#issue-container-generatedID-108 .note role="note"}
  ::: {#h-note-108 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  Content required for
  [conformance](#dfn-conform "satisfying all the requirements of a given standard, guideline or specification"){#ref-for-dfn-conform-3
  .internalDFN link-type="dfn"} is referred to as
  \"[normative](#dfn-normative "required for conformance"){#ref-for-dfn-normative-2
  .internalDFN link-type="dfn"}.\"
  ::::

[input error]{#dfn-input-error .dfn lt="input errors|input error" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: information provided by the user that is not accepted

  ::::: {#issue-container-generatedID-109 .note role="note"}
  ::: {#h-note-109 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  ::: {}
  This includes:

  1.  Information that is required by the [web
      page](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-18
      .internalDFN link-type="dfn"} but omitted by the user
  2.  Information that is provided by the user but that falls outside
      the required data format or values
  :::
  :::::

[jargon]{#dfn-jargon .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: words used in a particular way by people in a particular field

  :::: {#example-12 .aside .example}
  ::: marker
  Example
  :::

  The word StickyKeys is jargon from the field of assistive
  technology/accessibility.
  ::::

[keyboard interface]{#dfn-keyboard-interface .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: interface used by software to obtain keystroke input

  ::::::: {#issue-container-generatedID-110 .note role="note"}
  ::: {#h-note-110 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  ::::: {}
  A keyboard interface allows users to provide keystroke input to
  programs even if the native technology does not contain a keyboard.

  :::: {#example-13 .aside .example}
  ::: marker
  Example
  :::

  A touchscreen PDA has a keyboard interface built into its operating
  system as well as a connector for external keyboards. Applications on
  the PDA can use the interface to obtain keyboard input either from an
  external keyboard or from other applications that provide simulated
  keyboard output, such as handwriting interpreters or speech-to-text
  applications with \"keyboard emulation\" functionality.
  ::::
  :::::
  :::::::

  :::: {#issue-container-generatedID-111 .note role="note"}
  ::: {#h-note-111 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  Operation of the application (or parts of the application) through a
  keyboard-operated mouse emulator, such as MouseKeys, does not qualify
  as operation through a keyboard interface because operation of the
  program is through its pointing device interface, not through its
  keyboard interface.
  ::::

[keyboard shortcut]{#dfn-keyboard-shortcuts .dfn lt="keyboard shortcuts|keyboard shortcut" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: alternative means of triggering an action by the pressing of one or
  more keys

[label]{#dfn-labels .dfn lt="labels|label" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: [text](#dfn-text "sequence of characters that can be programmatically determined, where the sequence is expressing something in human language"){#ref-for-dfn-text-10
  .internalDFN link-type="dfn"} or other component with a [text
  alternative](#dfn-text-alternative "Text that is programmatically associated with non-text content or referred to from text that is programmatically associated with non-text content. Programmatically associated text is text whose location can be programmatically determined from the non-text content."){#ref-for-dfn-text-alternative-3
  .internalDFN link-type="dfn"} that is presented to a user to identify
  a component within web
  [content](#dfn-content "information and sensory experience to be communicated to the user by means of a user agent, including code or markup that defines the content's structure, presentation, and interactions"){#ref-for-dfn-content-3
  .internalDFN link-type="dfn"}

  :::: {#issue-container-generatedID-112 .note role="note"}
  ::: {#h-note-112 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  A label is presented to all users whereas the
  [name](#dfn-name "text by which software can identify a component within web content to the user"){#ref-for-dfn-name-4
  .internalDFN link-type="dfn"} may be hidden and only exposed by
  assistive technology. In many (but not all) cases the name and the
  label are the same.
  ::::

  :::: {#issue-container-generatedID-113 .note role="note"}
  ::: {#h-note-113 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  The term label is not limited to the label element in [HTML]{.abbr
  title="HyperText Markup Language"}.
  ::::

[large scale]{#dfn-large-scale .dfn lt="large-scale|large scale" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"} (text)

: with at least 18 point or 14 point bold or font size that would yield
  equivalent size for Chinese, Japanese and Korean (CJK) fonts

  :::: {#issue-container-generatedID-114 .note role="note"}
  ::: {#h-note-114 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  Fonts with extraordinarily thin strokes or unusual features and
  characteristics that reduce the familiarity of their letter forms are
  harder to read, especially at lower contrast levels.
  ::::

  :::: {#issue-container-generatedID-115 .note role="note"}
  ::: {#h-note-115 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  Font size is the size when the content is delivered. It does not
  include resizing that may be done by a user.
  ::::

  :::: {#issue-container-generatedID-116 .note role="note"}
  ::: {#h-note-116 .note-title .marker role="heading" aria-level="3"}
  Note 3
  :::

  The actual size of the character that a user sees is dependent both on
  the author-defined size and the user\'s display or user agent
  settings. For many mainstream body text fonts, 14 and 18 point is
  roughly equivalent to 1.2 and 1.5 em or to 120% or 150% of the default
  size for body text (assuming that the body font is 100%), but authors
  would need to check this for the particular fonts in use. When fonts
  are defined in relative units, the actual point size is calculated by
  the user agent for display. The point size should be obtained from the
  user agent, or calculated based on font metrics as the user agent
  does, when evaluating this success criterion. Users who have low
  vision would be responsible for choosing appropriate settings.
  ::::

  :::: {#issue-container-generatedID-117 .note role="note"}
  ::: {#h-note-117 .note-title .marker role="heading" aria-level="3"}
  Note 4
  :::

  When using text without specifying the font size, the smallest font
  size used on major browsers for unspecified text would be a reasonable
  size to assume for the font. If a level 1 heading is rendered in 14pt
  bold or higher on major browsers, then it would be reasonable to
  assume it is large text. Relative scaling can be calculated from the
  default sizes in a similar fashion.
  ::::

  :::: {#issue-container-generatedID-118 .note role="note"}
  ::: {#h-note-118 .note-title .marker role="heading" aria-level="3"}
  Note 5
  :::

  The 18 and 14 point sizes for roman texts are taken from the minimum
  size for large print (14pt) and the larger standard font size (18pt).
  For other fonts such as CJK languages, the \"equivalent\" sizes would
  be the minimum large print size used for those languages and the next
  larger standard large print size.
  ::::

[legal commitments]{#dfn-legal-commitments .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: transactions where the person incurs a legally binding obligation or
  benefit

  :::: {#example-14 .aside .example}
  ::: marker
  Example
  :::

  A marriage license, a stock trade (financial and legal), a will, a
  loan, adoption, signing up for the army, a contract of any type, etc.
  ::::

[link purpose]{#dfn-purpose-of-each-link .dfn lt="purpose of each link|link purpose" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: nature of the result obtained by activating a hyperlink

[live]{#dfn-live .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: information captured from a real-world event and transmitted to the
  receiver with no more than a broadcast delay

  :::: {#issue-container-generatedID-119 .note role="note"}
  ::: {#h-note-119 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  A broadcast delay is a short (usually automated) delay, for example
  used in order to give the broadcaster time to cue or censor the audio
  (or video) feed, but not sufficient to allow significant editing.
  ::::

  :::: {#issue-container-generatedID-120 .note role="note"}
  ::: {#h-note-120 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  If information is completely computer generated, it is not live.
  ::::

[lower secondary education level]{#dfn-lower-secondary-education-level .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: the two or three year period of education that begins after completion
  of six years of school and ends nine years after the beginning of
  [primary
  education](#dfn-primary-education "six year time period that begins between the ages of five and seven, possibly without any previous education"){#ref-for-dfn-primary-education-1
  .internalDFN link-type="dfn"}

  :::: {#issue-container-generatedID-121 .note role="note"}
  ::: {#h-note-121 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  This definition is based on the International Standard Classification
  of Education
  \[[UNESCO](#bib-unesco "International Standard Classification of Education"){.bibref
  link-type="biblio"}\].
  ::::

[mechanism]{#dfn-mechanism .dfn lt="mechanisms|mechanism" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: [process](#dfn-processes "series of user actions where each action is required in order to complete an activity"){#ref-for-dfn-processes-7
  .internalDFN link-type="dfn"} or technique for achieving a result

  :::: {#issue-container-generatedID-122 .note role="note"}
  ::: {#h-note-122 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  The mechanism may be explicitly provided in the content, or may be
  [relied
  upon](#dfn-relied-upon "the content would not conform if that technology is turned off or is not supported"){#ref-for-dfn-relied-upon-8
  .internalDFN link-type="dfn"} to be provided by either the platform or
  by [user
  agents](#dfn-user-agents "any software that retrieves and presents web content for users"){#ref-for-dfn-user-agents-12
  .internalDFN link-type="dfn"}, including [assistive
  technologies](#dfn-assistive-technologies "hardware and/or software that acts as a user agent, or along with a mainstream user agent, to provide functionality to meet the requirements of users with disabilities that go beyond those offered by mainstream user agents"){#ref-for-dfn-assistive-technologies-7
  .internalDFN link-type="dfn"}.
  ::::

  :::: {#issue-container-generatedID-123 .note role="note"}
  ::: {#h-note-123 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  The mechanism needs to meet all success criteria for the conformance
  level claimed.
  ::::

[media alternative for text]{#dfn-media-alternative-for-text .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: media that presents no more information than is already presented in
  text (directly or via text alternatives)

  :::: {#issue-container-generatedID-124 .note role="note"}
  ::: {#h-note-124 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  A media alternative for text is provided for those who benefit from
  alternate representations of text. Media alternatives for text may be
  audio-only, video-only (including sign-language video), or
  audio-video.
  ::::

[motion animation]{#dfn-motion-animation .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: addition of steps between conditions to create the illusion of
  movement or to give a sense of a smooth transition

  :::: {#example-15 .aside .example}
  ::: marker
  Example
  :::

  For example, an element which moves into place or changes size while
  appearing is considered to be animated. An element which appears
  instantly without transitioning is not using animation. Motion
  animation does not include changes of color, blurring, or opacity
  which do not change the perceived size, shape, or position of the
  element.
  ::::

[minimum bounding box]{#dfn-bounding-boxes .dfn lt="bounding boxes|bounding box|minimum bounding box" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: New

  the smallest enclosing rectangle aligned to the horizontal axis within
  which all the points of a shape lie. For components which wrap onto
  multiple lines as part of a sentence or [block of
  text](#dfn-blocks-of-text "more than one sentence of text"){#ref-for-dfn-blocks-of-text-3
  .internalDFN link-type="dfn"} (such as hypertext links), the bounding
  box is based on how the component would appear on a single line.

[name]{#dfn-name .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: text by which software can identify a component within web content to
  the user

  :::: {#issue-container-generatedID-125 .note role="note"}
  ::: {#h-note-125 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  The name may be hidden and only exposed by assistive technology,
  whereas a
  [label](#dfn-labels "text or other component with a text alternative that is presented to a user to identify a component within web content"){#ref-for-dfn-labels-4
  .internalDFN link-type="dfn"} is presented to all users. In many (but
  not all) cases, the label and the name are the same.
  ::::

  :::: {#issue-container-generatedID-126 .note role="note"}
  ::: {#h-note-126 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  This is unrelated to the name attribute in [HTML]{.abbr
  title="HyperText Markup Language"}.
  ::::

[navigated sequentially]{#dfn-navigated-sequentially .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: navigated in the order defined for advancing focus (from one element
  to the next) using a [keyboard
  interface](#dfn-keyboard-interface "interface used by software to obtain keystroke input"){#ref-for-dfn-keyboard-interface-4
  .internalDFN link-type="dfn"}

[non-text content]{#dfn-non-text-content .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: any content that is not a sequence of characters that can be
  [programmatically
  determined](#dfn-programmatically-determinable "determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities"){#ref-for-dfn-programmatically-determinable-9
  .internalDFN link-type="dfn"} or where the sequence is not expressing
  something in [human
  language](#dfn-human-language-s "language that is spoken, written or signed (through visual or tactile means) to communicate with humans"){#ref-for-dfn-human-language-s-6
  .internalDFN link-type="dfn"}

  :::: {#issue-container-generatedID-127 .note role="note"}
  ::: {#h-note-127 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  This includes [ASCII
  art](#dfn-ascii-art "picture created by a spatial arrangement of characters or glyphs (typically from the 95 printable characters defined by ASCII)"){#ref-for-dfn-ascii-art-1
  .internalDFN link-type="dfn"} (which is a pattern of characters),
  emoticons, leetspeak (which uses character substitution), and images
  representing text
  ::::

[normative]{#dfn-normative .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: required for conformance

  :::: {#issue-container-generatedID-128 .note role="note"}
  ::: {#h-note-128 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  One may conform in a variety of well-defined ways to this document.
  ::::

  :::: {#issue-container-generatedID-129 .note role="note"}
  ::: {#h-note-129 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  Content identified as
  \"[informative](#dfn-informative "for information purposes and not required for conformance"){#ref-for-dfn-informative-2
  .internalDFN link-type="dfn"}\" or \"non-normative\" is never required
  for
  [conformance](#dfn-conform "satisfying all the requirements of a given standard, guideline or specification"){#ref-for-dfn-conform-4
  .internalDFN link-type="dfn"}.
  ::::

[on a full-screen window]{#dfn-on-a-full-screen-window .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: on the most common sized desktop/laptop display with the
  [viewport](#dfn-viewport "object in which the user agent presents content"){#ref-for-dfn-viewport-3
  .internalDFN link-type="dfn"} maximized

  :::: {#issue-container-generatedID-130 .note role="note"}
  ::: {#h-note-130 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  Since people generally keep their computers for several years, it is
  best not to rely on the latest desktop/laptop display resolutions but
  to consider the common desktop/laptop display resolutions over the
  course of several years when making this evaluation.
  ::::

[paused]{#dfn-pause .dfn lt="pause|paused" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: stopped by user request and not resumed until requested by user

[perimeter]{#dfn-perimeter .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: New

  continuous line forming the boundary of a shape not including shared
  pixels, or the [minimum bounding
  box](#dfn-bounding-boxes "New"){#ref-for-dfn-bounding-boxes-2
  .internalDFN link-type="dfn"}, whichever is shortest.

  :::: {#example-16 .aside .example}
  ::: marker
  Example
  :::

  The perimeter calculation for a 2 CSS pixel perimeter around a
  rectangle is 4*h*+4*w*, where *h* is the height and *w* is the width.
  For a 2 CSS pixel perimeter around a circle it is 4𝜋*r*.
  ::::

[pointer input]{#dfn-pointer-inputs .dfn lt="pointer inputs|pointer input" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: input from a device that can target a specific coordinate (or set of
  coordinates) on a screen, such as a mouse, pen, or touch contact

  :::: {#issue-container-generatedID-131 .note role="note"}
  ::: {#h-note-131 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  See the [Pointer Events definition for
  \"pointer\"](https://www.w3.org/TR/pointerevents/#dfn-pointer)
  \[[pointerevents](#bib-pointerevents "Pointer Events"){.bibref
  link-type="biblio"}\].
  ::::

[prerecorded]{#dfn-prerecorded .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: information that is not
  [live](#dfn-live "information captured from a real-world event and transmitted to the receiver with no more than a broadcast delay"){#ref-for-dfn-live-3
  .internalDFN link-type="dfn"}

[presentation]{#dfn-presentation .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: rendering of the
  [content](#dfn-content "information and sensory experience to be communicated to the user by means of a user agent, including code or markup that defines the content's structure, presentation, and interactions"){#ref-for-dfn-content-4
  .internalDFN link-type="dfn"} in a form to be perceived by users

[primary education level]{#dfn-primary-education .dfn lt="primary education|primary education level" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: six year time period that begins between the ages of five and seven,
  possibly without any previous education

  :::: {#issue-container-generatedID-132 .note role="note"}
  ::: {#h-note-132 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  This definition is based on the International Standard Classification
  of Education
  \[[UNESCO](#bib-unesco "International Standard Classification of Education"){.bibref
  link-type="biblio"}\].
  ::::

[process]{#dfn-processes .dfn lt="processes|process" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: series of user actions where each action is required in order to
  complete an activity

  :::: {#example-17 .aside .example}
  ::: marker
  Example 1
  :::

  Successful use of a series of web pages on a shopping site requires
  users to view alternative products, prices and offers, select
  products, submit an order, provide shipping information and provide
  payment information.
  ::::

  :::: {#example-18 .aside .example}
  ::: marker
  Example 2
  :::

  An account registration page requires successful completion of a
  [Turing test](https://www.w3.org/TR/turingtest/) before the
  registration form can be accessed.
  ::::

[programmatically determined]{#dfn-programmatically-determinable .dfn lt="programmatically determinable|programmatically determined" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"} (programmatically determinable)

: determined by software from author-supplied data provided in a way
  that different [user
  agents](#dfn-user-agents "any software that retrieves and presents web content for users"){#ref-for-dfn-user-agents-13
  .internalDFN link-type="dfn"}, including [assistive
  technologies](#dfn-assistive-technologies "hardware and/or software that acts as a user agent, or along with a mainstream user agent, to provide functionality to meet the requirements of users with disabilities that go beyond those offered by mainstream user agents"){#ref-for-dfn-assistive-technologies-8
  .internalDFN link-type="dfn"}, can extract and present this
  information to users in different modalities

  :::: {#example-19 .aside .example}
  ::: marker
  Example 1
  :::

  Determined in a markup language from elements and attributes that are
  accessed directly by commonly available assistive technology.
  ::::

  :::: {#example-20 .aside .example}
  ::: marker
  Example 2
  :::

  Determined from technology-specific data structures in a non-markup
  language and exposed to assistive technology via an accessibility API
  that is supported by commonly available assistive technology.
  ::::

[programmatically determined link context]{#dfn-programmatically-determined-link-context .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: additional information that can be [programmatically
  determined](#dfn-programmatically-determinable "determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities"){#ref-for-dfn-programmatically-determinable-10
  .internalDFN link-type="dfn"} from
  [relationships](#dfn-relationships "meaningful associations between distinct pieces of content"){#ref-for-dfn-relationships-2
  .internalDFN link-type="dfn"} with a link, combined with the link
  text, and presented to users in different modalities

  :::: {#example-21 .aside .example}
  ::: marker
  Example
  :::

  In [HTML]{.abbr title="HyperText Markup Language"}, information that
  is programmatically determinable from a link in English includes text
  that is in the same
  [paragraph](https://html.spec.whatwg.org/multipage/dom.html#paragraph),
  list item, or table cell as the link or in a table header cell that is
  associated with the table cell that contains the link.
  ::::

  :::: {#issue-container-generatedID-133 .note role="note"}
  ::: {#h-note-133 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  Since screen readers interpret punctuation, they can also provide the
  context from the current sentence, when the focus is on a link in that
  sentence.
  ::::

[programmatically set]{#dfn-programmatically-set .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: set by software using methods that are supported by [user
  agents](#dfn-user-agents "any software that retrieves and presents web content for users"){#ref-for-dfn-user-agents-14
  .internalDFN link-type="dfn"}, including [assistive
  technologies](#dfn-assistive-technologies "hardware and/or software that acts as a user agent, or along with a mainstream user agent, to provide functionality to meet the requirements of users with disabilities that go beyond those offered by mainstream user agents"){#ref-for-dfn-assistive-technologies-9
  .internalDFN link-type="dfn"}

[pure decoration]{#dfn-pure-decoration .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: serving only an aesthetic purpose, providing no information, and
  having no functionality

  :::: {#issue-container-generatedID-134 .note role="note"}
  ::: {#h-note-134 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  Text is only purely decorative if the words can be rearranged or
  substituted without changing their purpose.
  ::::

  :::: {#example-22 .aside .example}
  ::: marker
  Example
  :::

  The cover page of a dictionary has random words in very light text in
  the background.
  ::::

[real-time event]{#dfn-real-time-events .dfn lt="real-time events|real-time event" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: event that a) occurs at the same time as the viewing and b) is not
  completely generated by the content

  :::: {#example-23 .aside .example}
  ::: marker
  Example 1
  :::

  A Webcast of a live performance (occurs at the same time as the
  viewing and is not prerecorded).
  ::::

  :::: {#example-24 .aside .example}
  ::: marker
  Example 2
  :::

  An on-line auction with people bidding (occurs at the same time as the
  viewing).
  ::::

  :::: {#example-25 .aside .example}
  ::: marker
  Example 3
  :::

  Live humans interacting in a virtual world using avatars (is not
  completely generated by the content and occurs at the same time as the
  viewing).
  ::::

[region]{#dfn-regions .dfn lt="regions|region" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: perceivable, [programmatically
  determined](#dfn-programmatically-determinable "determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities"){#ref-for-dfn-programmatically-determinable-11
  .internalDFN link-type="dfn"}
  [section](#dfn-section "a self-contained portion of written content that deals with one or more related topics or thoughts"){#ref-for-dfn-section-2
  .internalDFN link-type="dfn"} of content

  :::: {#issue-container-generatedID-135 .note role="note"}
  ::: {#h-note-135 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  In [HTML]{.abbr title="HyperText Markup Language"}, any area
  designated with a landmark role would be a region.
  ::::

[relationships]{#dfn-relationships .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: meaningful associations between distinct pieces of content

[relative luminance]{#dfn-relative-luminance .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: the relative brightness of any point in a colorspace, normalized to 0
  for darkest black and 1 for lightest white

  ::::: {#issue-container-generatedID-136 .note role="note"}
  ::: {#h-note-136 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  ::: {}
  For the sRGB colorspace, the relative luminance of a color is defined
  as L = 0.2126 \* **R** + 0.7152 \* **G** + 0.0722 \* **B** where
  **R**, **G** and **B** are defined as:

  - if RsRGB \<= 0.04045 then **R** = RsRGB/12.92 else **R** =
    ((RsRGB+0.055)/1.055) \^ 2.4
  - if GsRGB \<= 0.04045 then **G** = GsRGB/12.92 else **G** =
    ((GsRGB+0.055)/1.055) \^ 2.4
  - if BsRGB \<= 0.04045 then **B** = BsRGB/12.92 else **B** =
    ((BsRGB+0.055)/1.055) \^ 2.4

  and RsRGB, GsRGB, and BsRGB are defined as:

  - RsRGB = R8bit/255
  - GsRGB = G8bit/255
  - BsRGB = B8bit/255

  The \"\^\" character is the exponentiation operator. (Formula taken
  from
  \[[SRGB](#bib-srgb "Multimedia systems and equipment - Colour measurement and management - Part 2-1: Colour management - Default RGB colour space - sRGB"){.bibref
  link-type="biblio"}\].)
  :::
  :::::

  :::: {#issue-container-generatedID-137 .note role="note"}
  ::: {#h-note-137 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  Before May 2021 the value of 0.04045 in the definition was different
  (0.03928). It was taken from an older version of the specification and
  has been updated. It has no practical effect on the calculations in
  the context of these guidelines.
  ::::

  :::: {#issue-container-generatedID-138 .note role="note"}
  ::: {#h-note-138 .note-title .marker role="heading" aria-level="3"}
  Note 3
  :::

  Almost all systems used today to view web content assume sRGB
  encoding. Unless it is known that another color space will be used to
  process and display the content, authors should evaluate using sRGB
  colorspace. If using other color spaces, see [Understanding Success
  Criterion
  1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum).
  ::::

  :::: {#issue-container-generatedID-139 .note role="note"}
  ::: {#h-note-139 .note-title .marker role="heading" aria-level="3"}
  Note 4
  :::

  If dithering occurs after delivery, then the source color value is
  used. For colors that are dithered at the source, the average values
  of the colors that are dithered should be used (average R, average G,
  and average B).
  ::::

  :::: {#issue-container-generatedID-140 .note role="note"}
  ::: {#h-note-140 .note-title .marker role="heading" aria-level="3"}
  Note 5
  :::

  Tools are available that automatically do the calculations when
  testing contrast and flash.
  ::::

  :::: {#issue-container-generatedID-141 .note role="note"}
  ::: {#h-note-141 .note-title .marker role="heading" aria-level="3"}
  Note 6
  :::

  A [separate page giving the relative luminance definition using
  MathML](relative-luminance.html) to display the formulas is available.
  ::::

[relied upon]{#dfn-relied-upon .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"} (technologies that are)

: the content would not
  [conform](#dfn-conform "satisfying all the requirements of a given standard, guideline or specification"){#ref-for-dfn-conform-5
  .internalDFN link-type="dfn"} if that
  [technology](#dfn-technologies "mechanism for encoding instructions to be rendered, played or executed by user agents"){#ref-for-dfn-technologies-7
  .internalDFN link-type="dfn"} is turned off or is not supported

[role]{#dfn-role .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: text or number by which software can identify the function of a
  component within Web content

  :::: {#example-26 .aside .example}
  ::: marker
  Example
  :::

  A number that indicates whether an image functions as a hyperlink,
  command button, or check box.
  ::::

[same functionality]{#dfn-same-functionality .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: same result when used

  :::: {#example-27 .aside .example}
  ::: marker
  Example
  :::

  A submit \"search\" button on one web page and a \"find\" button on
  another web page may both have a field to enter a term and list topics
  in the website related to the term submitted. In this case, they would
  have the same functionality but would not be labeled consistently.
  ::::

[same relative order]{#dfn-same-relative-order .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: same position relative to other items

  :::: {#issue-container-generatedID-142 .note role="note"}
  ::: {#h-note-142 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  Items are considered to be in the same relative order even if other
  items are inserted or removed from the original order. For example,
  expanding navigation menus may insert an additional level of detail or
  a secondary navigation section may be inserted into the reading order.
  ::::

[satisfies a success criterion]{#dfn-satisfies .dfn lt="satisfies|satisfies a success criterion" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: the success criterion does not evaluate to \'false\' when applied to
  the page

[section]{#dfn-section .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: a self-contained portion of written content that deals with one or
  more related topics or thoughts

  :::: {#issue-container-generatedID-143 .note role="note"}
  ::: {#h-note-143 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  A section may consist of one or more paragraphs and include graphics,
  tables, lists and sub-sections.
  ::::

[set of web pages]{#dfn-set-of-web-pages .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: collection of [web
  pages](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-19
  .internalDFN link-type="dfn"} that share a common purpose and that are
  created by the same author, group or organization

  :::: {#example-28 .aside .example}
  ::: marker
  Example
  :::

  Examples include:

  - a publication which is split across multiple web pages, where each
    page contains one chapter or other significant section of the work.
    The publication is logically a single contiguous unit, and contains
    navigation features that enable access to the full set of pages.
  - an e-commerce website shows products in a set of web pages that all
    share the same navigation and identification. However, when
    progressing to the checkout process, the template changes; the
    navigation and other elements are removed, so the pages in that
    process are functionally and visually different. The checkout pages
    are not part of the set of product pages.
  - a blog on a sub-domain (e.g. blog.example.com) which has a different
    navigation and is authored by a distinct set of people from the
    pages on the primary domain (example.com).
  ::::

  :::: {#issue-container-generatedID-144 .note role="note"}
  ::: {#h-note-144 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  Different language versions would be considered different sets of web
  pages.
  ::::

[sign language]{#dfn-sign-language .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: a language using combinations of movements of the hands and arms,
  facial expressions, or body positions to convey meaning

[sign language interpretation]{#dfn-sign-language-interpretation .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: translation of one language, generally a spoken language, into a [sign
  language](#dfn-sign-language "a language using combinations of movements of the hands and arms, facial expressions, or body positions to convey meaning"){#ref-for-dfn-sign-language-2
  .internalDFN link-type="dfn"}

  :::: {#issue-container-generatedID-145 .note role="note"}
  ::: {#h-note-145 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  True sign languages are independent languages that are unrelated to
  the spoken language(s) of the same country or region.
  ::::

[single pointer]{#dfn-single-pointer .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: an input modality that only targets a single point on the page/screen
  at a time -- such as a mouse, single finger on a touch screen, or
  stylus.

  :::: {#issue-container-generatedID-146 .note role="note"}
  ::: {#h-note-146 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  Single pointer interactions include clicks, double clicks, taps,
  dragging motions, and single-finger swipe gestures. In contrast,
  multipoint interactions involve the use of two or more pointers at the
  same time, such as two-finger interactions on a touchscreen, or the
  simultaneous use of a mouse and stylus.
  ::::

[specific sensory experience]{#dfn-specific-sensory-experience .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: a sensory experience that is not purely decorative and does not
  primarily convey important information or perform a function

  :::: {#example-29 .aside .example}
  ::: marker
  Example
  :::

  Examples include a performance of a flute solo, works of visual art
  etc.
  ::::

[state]{#dfn-states .dfn lt="states|state" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: dynamic property expressing characteristics of a [user interface
  component](#dfn-user-interface-components "a part of the content that is perceived by users as a single control for a distinct function"){#ref-for-dfn-user-interface-components-15
  .internalDFN link-type="dfn"} that may change in response to user
  action or automated processes

  States do not affect the nature of the component, but represent data
  associated with the component or user interaction possibilities.
  Examples include focus, hover, select, press, check,
  visited/unvisited, and expand/collapse.

[status message]{#dfn-status-messages .dfn lt="status messages|status message" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: change in content that is not a [change of
  context](#dfn-change-of-context "major changes that, if made without user awareness, can disorient users who are not able to view the entire page simultaneously"){#ref-for-dfn-change-of-context-4
  .internalDFN link-type="dfn"}, and that provides information to the
  user on the success or results of an action, on the waiting state of
  an application, on the progress of a
  [process](#dfn-processes "series of user actions where each action is required in order to complete an activity"){#ref-for-dfn-processes-8
  .internalDFN link-type="dfn"}, or on the existence of errors

[structure]{#dfn-structure .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: - The way the parts of a [web
    page](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-20
    .internalDFN link-type="dfn"} are organized in relation to each
    other; and
  - The way a collection of [web
    pages](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-21
    .internalDFN link-type="dfn"} is organized

[style property]{#dfn-style-properties .dfn lt="style properties|style property" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: property whose value determines the presentation (e.g. font, color,
  size, location, padding, volume, synthesized speech prosody) of
  content elements as they are rendered (e.g. onscreen, via loudspeaker,
  via braille display) by user agents

  Style properties can have several origins:

  - User agent default styles: The default style property values applied
    in the absence of any author or user styles. Some web content
    technologies specify a default rendering, others do not;
  - Author styles: Style property values that are set by the author as
    part of the content (e.g. in-line styles, author style sheets);
  - User styles: Style property values that are set by the user (e.g.
    via user agent interface settings, user style sheets)

[supplemental content]{#dfn-supplementary-content .dfn lt="supplementary content|supplemental content" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: additional
  [content](#dfn-content "information and sensory experience to be communicated to the user by means of a user agent, including code or markup that defines the content's structure, presentation, and interactions"){#ref-for-dfn-content-5
  .internalDFN link-type="dfn"} that illustrates or clarifies the
  primary content

  :::: {#example-30 .aside .example}
  ::: marker
  Example 1
  :::

  An audio version of a [web
  page](#dfn-web-page-s "a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent"){#ref-for-dfn-web-page-s-22
  .internalDFN link-type="dfn"}.
  ::::

  :::: {#example-31 .aside .example}
  ::: marker
  Example 2
  :::

  An illustration of a complex
  [process](#dfn-processes "series of user actions where each action is required in order to complete an activity"){#ref-for-dfn-processes-9
  .internalDFN link-type="dfn"}.
  ::::

  :::: {#example-32 .aside .example}
  ::: marker
  Example 3
  :::

  A paragraph summarizing the major outcomes and recommendations made in
  a research study.
  ::::

[synchronized media]{#dfn-synchronized-media .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: [audio](#dfn-audio "the technology of sound reproduction"){#ref-for-dfn-audio-6
  .internalDFN link-type="dfn"} or
  [video](#dfn-video "the technology of moving or sequenced pictures or images"){#ref-for-dfn-video-10
  .internalDFN link-type="dfn"} synchronized with another format for
  presenting information and/or with time-based interactive components,
  unless the media is a [media alternative for
  text](#dfn-media-alternative-for-text "media that presents no more information than is already presented in text (directly or via text alternatives)"){#ref-for-dfn-media-alternative-for-text-4
  .internalDFN link-type="dfn"} that is clearly labeled as such

[target]{#dfn-targets .dfn lt="targets|target" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: region of the display that will accept a pointer action, such as the
  interactive area of a [user interface
  component](#dfn-user-interface-components "a part of the content that is perceived by users as a single control for a distinct function"){#ref-for-dfn-user-interface-components-16
  .internalDFN link-type="dfn"}

  :::: {#issue-container-generatedID-147 .note role="note"}
  ::: {#h-note-147 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  If two or more targets are overlapping, the overlapping area should
  not be included in the measurement of the target size, except when the
  overlapping targets perform the same action or open the same page.
  ::::

[technology]{#dfn-technologies .dfn lt="technologies|web technology|web content technology|web content technologies|technology" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"} (web content)

: [mechanism](#dfn-mechanism "process or technique for achieving a result"){#ref-for-dfn-mechanism-19
  .internalDFN link-type="dfn"} for encoding instructions to be
  rendered, played or executed by [user
  agents](#dfn-user-agents "any software that retrieves and presents web content for users"){#ref-for-dfn-user-agents-15
  .internalDFN link-type="dfn"}

  :::: {#issue-container-generatedID-148 .note role="note"}
  ::: {#h-note-148 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  As used in these guidelines \"web technology\" and the word
  \"technology\" (when used alone) both refer to web content
  technologies.
  ::::

  :::: {#issue-container-generatedID-149 .note role="note"}
  ::: {#h-note-149 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  Web content technologies may include markup languages, data formats,
  or programming languages that authors may use alone or in combination
  to create end-user experiences that range from static web pages to
  synchronized media presentations to dynamic Web applications.
  ::::

  :::: {#example-33 .aside .example}
  ::: marker
  Example
  :::

  Some common examples of web content technologies include [HTML]{.abbr
  title="HyperText Markup Language"}, CSS, SVG, PNG, PDF, Flash, and
  JavaScript.
  ::::

[text]{#dfn-text .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: sequence of characters that can be [programmatically
  determined](#dfn-programmatically-determinable "determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities"){#ref-for-dfn-programmatically-determinable-12
  .internalDFN link-type="dfn"}, where the sequence is expressing
  something in [human
  language](#dfn-human-language-s "language that is spoken, written or signed (through visual or tactile means) to communicate with humans"){#ref-for-dfn-human-language-s-7
  .internalDFN link-type="dfn"}

[text alternative]{#dfn-text-alternative .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: [Text](#dfn-text "sequence of characters that can be programmatically determined, where the sequence is expressing something in human language"){#ref-for-dfn-text-11
  .internalDFN link-type="dfn"} that is programmatically associated with
  [non-text
  content](#dfn-non-text-content "any content that is not a sequence of characters that can be programmatically determined or where the sequence is not expressing something in human language"){#ref-for-dfn-non-text-content-3
  .internalDFN link-type="dfn"} or referred to from text that is
  programmatically associated with non-text content. Programmatically
  associated text is text whose location can be [programmatically
  determined](#dfn-programmatically-determinable "determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities"){#ref-for-dfn-programmatically-determinable-13
  .internalDFN link-type="dfn"} from the non-text content.

  :::: {#example-34 .aside .example}
  ::: marker
  Example
  :::

  An image of a chart is described in text in the paragraph after the
  chart. The short text alternative for the chart indicates that a
  description follows.
  ::::

  :::: {#issue-container-generatedID-150 .note role="note"}
  ::: {#h-note-150 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  Refer to [Understanding Text
  Alternatives](https://www.w3.org/WAI/WCAG21/Understanding/conformance#text-alternatives)
  for more information.
  ::::

[up-event]{#dfn-up-event .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: platform event that occurs when the trigger stimulus of a pointer is
  released

  The up-event may have different names on different platforms, such as
  \"touchend\" or \"mouseup\".

[used in an unusual or restricted way]{#dfn-used-in-an-unusual-or-restricted-way .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: words used in such a way that requires users to know exactly which
  definition to apply in order to understand the content correctly

  :::: {#example-35 .aside .example}
  ::: marker
  Example
  :::

  The term \"gig\" means something different if it occurs in a
  discussion of music concerts than it does in article about computer
  hard drive space, but the appropriate definition can be determined
  from context. By contrast, the word \"text\" is used in a very
  specific way in WCAG 2, so a definition is supplied in the glossary.
  ::::

[user agent]{#dfn-user-agents .dfn lt="user agents|user agent" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: any software that retrieves and presents web content for users

  :::: {#example-36 .aside .example}
  ::: marker
  Example
  :::

  Web browsers, media players, plug-ins, and other programs ---
  including [assistive
  technologies](#dfn-assistive-technologies "hardware and/or software that acts as a user agent, or along with a mainstream user agent, to provide functionality to meet the requirements of users with disabilities that go beyond those offered by mainstream user agents"){#ref-for-dfn-assistive-technologies-10
  .internalDFN link-type="dfn"} --- that help in retrieving, rendering,
  and interacting with web content.
  ::::

[user-controllable]{#dfn-user-controllable .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: data that is intended to be accessed by users

  :::: {#issue-container-generatedID-151 .note role="note"}
  ::: {#h-note-151 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  This does not refer to such things as Internet logs and search engine
  monitoring data.
  ::::

  :::: {#example-37 .aside .example}
  ::: marker
  Example
  :::

  Name and address fields for a user\'s account.
  ::::

[user interface component]{#dfn-user-interface-components .dfn lt="user interface components|user interface component" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: a part of the content that is perceived by users as a single control
  for a distinct function

  :::: {#issue-container-generatedID-152 .note role="note"}
  ::: {#h-note-152 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  Multiple user interface components may be implemented as a single
  programmatic element. \"Components\" here is not tied to programming
  techniques, but rather to what the user perceives as separate
  controls.
  ::::

  :::: {#issue-container-generatedID-153 .note role="note"}
  ::: {#h-note-153 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  User interface components include form elements and links as well as
  components generated by scripts.
  ::::

  :::: {#issue-container-generatedID-154 .note role="note"}
  ::: {#h-note-154 .note-title .marker role="heading" aria-level="3"}
  Note 3
  :::

  What is meant by \"component\" or \"user interface component\" here is
  also sometimes called \"user interface element\".
  ::::

  :::: {#example-38 .aside .example}
  ::: marker
  Example
  :::

  An applet has a \"control\" that can be used to move through content
  by line or page or random access. Since each of these would need to
  have a name and be settable independently, they would each be a \"user
  interface component.\"
  ::::

[user inactivity]{#dfn-user-inactivity .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: any continuous period of time where no user actions occur

  The method of tracking will be determined by the website or
  application.

[video]{#dfn-video .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: the technology of moving or sequenced pictures or images

  :::: {#issue-container-generatedID-155 .note role="note"}
  ::: {#h-note-155 .note-title .marker role="heading" aria-level="3"}
  Note
  :::

  Video can be made up of animated or photographic images, or both.
  ::::

[video-only]{#dfn-video-only .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: a time-based presentation that contains only
  [video](#dfn-video "the technology of moving or sequenced pictures or images"){#ref-for-dfn-video-11
  .internalDFN link-type="dfn"} (no
  [audio](#dfn-audio "the technology of sound reproduction"){#ref-for-dfn-audio-7
  .internalDFN link-type="dfn"} and no interaction)

[viewport]{#dfn-viewport .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: object in which the [user
  agent](#dfn-user-agents "any software that retrieves and presents web content for users"){#ref-for-dfn-user-agents-16
  .internalDFN link-type="dfn"} presents content

  :::: {#issue-container-generatedID-156 .note role="note"}
  ::: {#h-note-156 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  The user agent presents content through one or more viewports.
  Viewports include windows, frames, loudspeakers, and virtual
  magnifying glasses. A viewport may contain another viewport (e.g.,
  nested frames). Interface components created by the user agent such as
  prompts, menus, and alerts are not viewports.
  ::::

  :::: {#issue-container-generatedID-157 .note role="note"}
  ::: {#h-note-157 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  This definition is based on [User Agent Accessibility Guidelines 1.0
  Glossary](https://www.w3.org/TR/WAI-USERAGENT/glossary.html)
  \[[UAAG10](#bib-uaag10 "User Agent Accessibility Guidelines 1.0"){.bibref
  link-type="biblio"}\].
  ::::

[visually customized]{#dfn-visually-customized .dfn tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: the font, size, color, and background can be set

[web page]{#dfn-web-page-s .dfn lt="web page(s)|web pages|web page" tabindex="0" aria-haspopup="dialog" dfn-type="dfn"}

: a non-embedded resource obtained from a single URI using HTTP plus any
  other resources that are used in the rendering or intended to be
  rendered together with it by a [user
  agent](#dfn-user-agents "any software that retrieves and presents web content for users"){#ref-for-dfn-user-agents-17
  .internalDFN link-type="dfn"}

  :::: {#issue-container-generatedID-158 .note role="note"}
  ::: {#h-note-158 .note-title .marker role="heading" aria-level="3"}
  Note 1
  :::

  Although any \"other resources\" would be rendered together with the
  primary resource, they would not necessarily be rendered
  simultaneously with each other.
  ::::

  :::: {#issue-container-generatedID-159 .note role="note"}
  ::: {#h-note-159 .note-title .marker role="heading" aria-level="3"}
  Note 2
  :::

  For the purposes of conformance with these guidelines, a resource must
  be \"non-embedded\" within the scope of conformance to be considered a
  web page.
  ::::

  :::: {#example-39 .aside .example}
  ::: marker
  Example 1
  :::

  A web resource including all embedded images and media.
  ::::

  :::: {#example-40 .aside .example}
  ::: marker
  Example 2
  :::

  A web mail program built using Asynchronous JavaScript and XML (AJAX).
  The program lives entirely at http://example.com/mail, but includes an
  inbox, a contacts area and a calendar. Links or buttons are provided
  that cause the inbox, contacts, or calendar to display, but do not
  change the URI of the page as a whole.
  ::::

  :::: {#example-41 .aside .example}
  ::: marker
  Example 3
  :::

  A customizable portal site, where users can choose content to display
  from a set of different content modules.
  ::::

  :::: {#example-42 .aside .example}
  ::: marker
  Example 4
  :::

  When you enter \"http://shopping.example.com/\" in your browser, you
  enter a movie-like interactive shopping environment where you visually
  move around in a store dragging products off of the shelves around you
  and into a visual shopping cart in front of you. Clicking on a product
  causes it to be demonstrated with a specification sheet floating
  alongside. This might be a single-page website or just one page within
  a website.
  ::::
::::

:::::: {#input-purposes .section}
::: header-wrapper
## 7. Input Purposes for User Interface Components {#x7-input-purposes-for-user-interface-components}

[](#input-purposes){.self-link aria-label="Permalink for Section 7."}
:::

This section contains a listing of common [user interface
component](#dfn-user-interface-components "a part of the content that is perceived by users as a single control for a distinct function"){#ref-for-dfn-user-interface-components-17
.internalDFN link-type="dfn"} input purposes. The terms below are not
keywords that must be used, but instead represent purposes that must be
captured in the taxonomy adopted by a webpage. Where applicable, authors
mark up controls with the chosen taxonomy to indicate the semantic
purpose. This provides the potential for user agents and assistive
technologies to apply personalized presentations that can enable more
people to understand and use the content.

:::: {#issue-container-generatedID-160 .note role="note"}
::: {#h-note-160 .note-title .marker role="heading" aria-level="3"}
Note
:::

The list of input type purposes is based on the control purposes defined
in the [[HTML]{.abbr title="HyperText Markup Language"} specification\'s
Autofill
section](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#autofill),
but it is important to understand that a different technology may have
some or all of the same concepts defined in its specification and only
the concepts that are mapped to the meanings below are required.
::::

The following input control purposes are intended to relate to the user
of the content and pertain only to information related to that
individual.

- `name`{.language-html} - Full name
- `honorific-prefix`{.language-html} - Prefix or title (e.g., \"Mr.\",
  \"Ms.\", \"Dr.\", \"M^lle^\")
- `given-name`{.language-html} - Given name (in some Western cultures,
  also known as the *first name*)
- `additional-name`{.language-html} - Additional names (in some Western
  cultures, also known as *middle names*, forenames other than the first
  name)
- `family-name`{.language-html} - Family name (in some Western cultures,
  also known as the *last name* or *surname*)
- `honorific-suffix`{.language-html} - Suffix (e.g., \"Jr.\", \"B.Sc.\",
  \"MBASW\", \"II\")
- `nickname`{.language-html} - Nickname, screen name, handle: a
  typically short name used instead of the full name
- `organization-title`{.language-html} - Job title (e.g., \"Software
  Engineer\", \"Senior Vice President\", \"Deputy Managing Director\")
- `username`{.language-html} - A username
- `new-password`{.language-html} - A new password (e.g., when creating
  an account or changing a password)
- `current-password`{.language-html} - The current password for the
  account identified by the `username`{.language-html} field (e.g., when
  logging in)
- `organization`{.language-html} - Company name corresponding to the
  person, address, or contact information in the other fields associated
  with this field
- `street-address`{.language-html} - Street address (multiple lines,
  newlines preserved)
- `address-line1`{.language-html} - Street address (one line per field,
  line 1)
- `address-line2`{.language-html} - Street address (one line per field,
  line 2)
- `address-line3`{.language-html} - Street address (one line per field,
  line 3)
- `address-level4`{.language-html} - The most fine-grained
  administrative level, in addresses with four administrative levels
- `address-level3`{.language-html} - The third administrative level, in
  addresses with three or more administrative levels
- `address-level2`{.language-html} - The second administrative level, in
  addresses with two or more administrative levels; in the countries
  with two administrative levels, this would typically be the city,
  town, village, or other locality within which the relevant street
  address is found
- `address-level1`{.language-html} - The broadest administrative level
  in the address, i.e., the province within which the locality is found;
  for example, in the US, this would be the state; in Switzerland it
  would be the canton; in the UK, the post town
- `country`{.language-html} - Country code
- `country-name`{.language-html} - Country name
- `postal-code`{.language-html} - Postal code, post code, ZIP code,
  CEDEX code (if CEDEX, append \"CEDEX\", and the *arrondissement*, if
  relevant, to the `address-level2`{.language-html} field)
- `cc-name`{.language-html} - Full name as given on the payment
  instrument
- `cc-given-name`{.language-html} - Given name as given on the payment
  instrument (in some Western cultures, also known as the *first name*)
- `cc-additional-name`{.language-html} - Additional names given on the
  payment instrument (in some Western cultures, also known as *middle
  names*, forenames other than the first name)
- `cc-family-name`{.language-html} - Family name given on the payment
  instrument (in some Western cultures, also known as the *last name* or
  *surname*)
- `cc-number`{.language-html} - Code identifying the payment instrument
  (e.g., the credit card number)
- `cc-exp`{.language-html} - Expiration date of the payment instrument
- `cc-exp-month`{.language-html} - Month component of the expiration
  date of the payment instrument
- `cc-exp-year`{.language-html} - Year component of the expiration date
  of the payment instrument
- `cc-csc`{.language-html} - Security code for the payment instrument
  (also known as the card security code (CSC), card validation code
  (CVC), card verification value (CVV), signature panel code (SPC),
  credit card ID (CCID), etc)
- `cc-type`{.language-html} - Type of payment instrument
- `transaction-currency`{.language-html} - The currency that the user
  would prefer the transaction to use
- `transaction-amount`{.language-html} - The amount that the user would
  like for the transaction (e.g., when entering a bid or sale price)
- `language`{.language-html} - Preferred language
- `bday`{.language-html} - Birthday
- `bday-day`{.language-html} - Day component of birthday
- `bday-month`{.language-html} - Month component of birthday
- `bday-year`{.language-html} - Year component of birthday
- `sex`{.language-html} - Gender identity (e.g., Female,
  [Fa'afafine]{lang="sm"})
- `url`{.language-html} - Home page or other web page corresponding to
  the company, person, address, or contact information in the other
  fields associated with this field
- `photo`{.language-html} - Photograph, icon, or other image
  corresponding to the company, person, address, or contact information
  in the other fields associated with this field
- `tel`{.language-html} - Full telephone number, including country code
- `tel-country-code`{.language-html} - Country code component of the
  telephone number
- `tel-national`{.language-html} - Telephone number without the country
  code component, with a country-internal prefix applied if applicable
- `tel-area-code`{.language-html} - Area code component of the telephone
  number, with a country-internal prefix applied if applicable
- `tel-local`{.language-html} - Telephone number without the country
  code and area code components
- `tel-local-prefix`{.language-html} - First part of the component of
  the telephone number that follows the area code, when that component
  is split into two components
- `tel-local-suffix`{.language-html} - Second part of the component of
  the telephone number that follows the area code, when that component
  is split into two components
- `tel-extension`{.language-html} - Telephone number internal extension
  code
- `email`{.language-html} - E-mail address
- `impp`{.language-html} - [URL]{.abbr title="Uniform Resource Locator"}
  representing an instant messaging protocol endpoint (for example,
  \"`aim:goim?screenname=example`{.language-html}\" or
  \"`xmpp:fred@example.net`{.language-html}\")
::::::

:::: {#changelog .section .appendix}
::: header-wrapper
## A. Change Log {#a-change-log}

[](#changelog){.self-link aria-label="Permalink for Appendix A."}
:::

This section shows substantive changes incorporated into WCAG 2.2 since
WCAG 2.1, as well as changes made to 2.2 since its original publication
on 05 October 2023. [Errata fixes to WCAG
2.1](https://www.w3.org/WAI/WCAG21/errata/) have also been incorporated
into WCAG 2.2.

The full [commit history to WCAG
2.2](https://github.com/w3c/wcag/commits/main/guidelines) is available.

- 2020-03-30: Added [Accessible Authentication
  (Minimum)](#accessible-authentication-minimum).
- 2020-05-27: Added "Dragging" (later renamed [Dragging
  Movements](#dragging-movements)).
- 2020-07-19: Added "Findable Help" (later renamed to [Consistent
  Help](#consistent-help)), "Pointer Target Spacing" (later renamed
  [Target Size (Minimum)](#target-size-minimum)), and [Redundant
  Entry](#redundant-entry).
- 2020-08-04: Added "Focus Appearance (Minimum)" (later renamed to
  [Focus Appearance](#focus-appearance)).
- 2021-09-21: Added "Accessible Authentication (No Exception)" (later
  renamed [Accessible Authentication
  (Enhanced))](#accessible-authentication-enhanced).
- 2022-03-22: Added [Focus Not Obscured
  (Minimum)](#focus-not-obscured-minimum).
- 2022-05-30: Added [Focus Not Obscured
  (Enhanced)](#focus-not-obscured-enhanced).
- 2023-06-05: Added privacy and security sections within conformance.
- 2024-12-12: Republished WCAG 2.2, incorporating the following errata:
  - modified the definitions of [single
    pointer](#dfn-single-pointer "an input modality that only targets a single point on the page/screen at a time – such as a mouse, single finger on a touch screen, or stylus."){#ref-for-dfn-single-pointer-4
    .internalDFN link-type="dfn"}, [used in an unusual or restricted
    way](#dfn-used-in-an-unusual-or-restricted-way "words used in such a way that requires users to know exactly which definition to apply in order to understand the content correctly"){#ref-for-dfn-used-in-an-unusual-or-restricted-way-2
    .internalDFN link-type="dfn"}, [motion
    animation](#dfn-motion-animation "addition of steps between conditions to create the illusion of movement or to give a sense of a smooth transition"){#ref-for-dfn-motion-animation-2
    .internalDFN link-type="dfn"}, and [programmatically
    determined](#dfn-programmatically-determinable "determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities"){#ref-for-dfn-programmatically-determinable-14
    .internalDFN link-type="dfn"}
  - modified the formatting of definitions for [changes of
    context](#dfn-change-of-context "major changes that, if made without user awareness, can disorient users who are not able to view the entire page simultaneously"){#ref-for-dfn-change-of-context-5
    .internalDFN link-type="dfn"}, [general flash and red flash
    thresholds](#dfn-general-flash-and-red-flash-thresholds "a flash or rapidly changing image sequence is below the threshold (i.e., content passes) if any of the following are true:"){#ref-for-dfn-general-flash-and-red-flash-thresholds-3
    .internalDFN link-type="dfn"}, [cognitive function
    test](#dfn-cognitive-function-test "New"){#ref-for-dfn-cognitive-function-test-3
    .internalDFN link-type="dfn"}, and
    [structure](#dfn-structure "The way the parts of a web page are organized in relation to each other; and The way a collection of web pages is organized"){#ref-for-dfn-structure-3
    .internalDFN link-type="dfn"}
  - removed the defunct "encloses" definition
  - corrected typo in [input purposes](#input-purposes) list
  - modified the formatting of Target Size (Minimum) and Accessible
    Authentication (Minimum)
  - modified the visual presentation for content identified as New
  - modified the language covering devices in the [Abstract](#abstract)
  - made editorial changes to improve consistent use of definitions in
    the success criteria
  - made editorial changes to improve consistent use of the terms
    "success criteria/criterion", "web", "website", and "web page"
::::

:::::::::: {#acknowledgements .section .appendix .informative .section}
::: header-wrapper
## B. Acknowledgments {#b-acknowledgments}

[](#acknowledgements){.self-link aria-label="Permalink for Appendix B."}
:::

*This section is non-normative.*

Additional information about participation in the Accessibility
Guidelines Working Group (AG WG) can be found on the [Working Group home
page](https://www.w3.org/WAI/GL/).

:::: {#ack_participants-active .section}
::: header-wrapper
### B.1 Participants of the AG WG active in the development of this document: {#b-1-participants-of-the-ag-wg-active-in-the-development-of-this-document}

[](#ack_participants-active){.self-link
aria-label="Permalink for Appendix B.1"}
:::

- Jake Abma (Invited Expert)
- Shadi Abou-Zahra (Amazon)
- Chuck Adams (Oracle Corporation)
- Amani Ali (Nomensa)
- Jim Allan (Invited Expert)
- Jon Avila (Level Access)
- Bruce Bailey (U.S. Access Board)
- Renaldo Bernard (University of Southampton)
- Dan Bjorge (Deque Systems, Inc.)
- Peter Bossley (Thomson Reuters)
- Rachael Bradley Montgomery (Library of Congress)
- Judy Brewer ([W3C]{.abbr title="World Wide Web Consortium"})
- Shari Butler (Pearson plc)
- Thaddeus Cambron (Invited Expert)
- Alastair Campbell (Nomensa)
- Laura Carlson (Invited Expert)
- Sukriti Chadha (Invited Expert)
- Rafal Charlampowicz (AccessibilityOZ)
- Michael Cooper ([W3C]{.abbr title="World Wide Web Consortium"})
- Jennifer Delisi (Invited Expert)
- Wayne Dick (Knowbility, Inc)
- Kim Dirks (Thomson Reuters)
- E.A. Draffan (University of Southampton)
- Eric Eggert ([W3C]{.abbr title="World Wide Web Consortium"})
- Michael Elledge (Invited Expert)
- Steve Faulkner (TPGi)
- David Fazio (Invited Expert)
- Wilco Fiers (Deque Systems, Inc.)
- Detlev Fischer (Invited Expert)
- John Foliot (Invited Expert)
- Matt Garrish (DAISY Consortium)
- Alistair Garrison (Level Access)
- Jaunita George (Navy Federal Credit Union)
- Michael Gower (IBM Corporation)
- Markku Hakkinen (Educational Testing Service)
- Charles Hall (Invited Expert)
- Katie Haritos-Shea (Knowbility, Inc)
- Dan Harper-Wain (HM Government)
- Shawn Henry ([W3C]{.abbr title="World Wide Web Consortium"})
- Sarah Horton (Invited Expert)
- Abi James (University of Southampton)
- Marc Johlic (IBM Corporation)
- Oliver Keim (SAP SE)
- Andrew Kirkpatrick (Adobe)
- John Kirkwood (Invited Expert)
- JaEun Jemma Ku (University of Illinois Chicago)
- Patrick H. Lauke (TetraLogical)
- Shawn Lauriat (Google, Inc.)
- Steve Lee (Invited Expert)
- Chris Loiselle (Invited Expert)
- David MacDonald (Invited Expert)
- Jan McSorley (Pearson plc)
- Rain Breaw Michaels (Google LLC)
- Neil Milliken (Unify Software and Solutions)
- Mary Jo Mueller (IBM Corporation)
- Jay Mullen (College Board)
- Brooks Newton (Thomson Reuters)
- Gundula Niemann (SAP SE)
- James Nurthen (Oracle Corporation)
- Lori Oakley (Oracle Corporation)
- Joshue O Connor (Invited Expert)
- Scott O\'Hara (Microsoft)
- Sailesh Panchang (Deque Systems, Inc.)
- Kim Patch (Invited Expert)
- Melanie Philipp (Deque Systems, Inc.)
- Mike Pluke (Invited Expert)
- Ian Pouncey (TetraLogical)
- Ruoxi Ran ([W3C]{.abbr title="World Wide Web Consortium"})
- Stephen Repsher (Invited Expert)
- John Rochford (Invited Expert)
- Stefan Schnabel (SAP SE)
- Ayelet Seeman (Invited Expert)
- Lisa Seeman-Kestenbaum (Invited Expert)
- Glenda Sims (Deque Systems, Inc.)
- Avneesh Singh (DAISY Consortium)
- David Sloan (TPGi)
- Andrew Somers (Invited Expert)
- Jeanne Spellman (TetraLogical)
- Francis Storr (Intel)
- Poornima Badhan Subramanian (Invited Expert)
- Ben Tillyer (Invited Expert)
- Makoto Ueki (Invited Expert)
- Gregg Vanderheiden (Raising the Floor)
- Kathleen Wahlbin (Invited Expert)
- Léonie Watson (TetraLogical)
- Jason White (Educational Testing Service)
- White, Kevin ([W3C]{.abbr title="World Wide Web Consortium"} Staff)
- Mark Wilcock (Unify Software and Solutions)
::::

:::: {#ack_participants-previous .section}
::: header-wrapper
### B.2 Other previously active WCAG WG participants and other contributors to WCAG 2.0, WCAG 2.1, or supporting resources {#b-2-other-previously-active-wcag-wg-participants-and-other-contributors-to-wcag-2-0-wcag-2-1-or-supporting-resources}

[](#ack_participants-previous){.self-link
aria-label="Permalink for Appendix B.2"}
:::

Paul Adam, Jenae Andershonis, Wilhelm Joys Andersen, Andrew Arch, Avi
Arditti, Aries Arditi, Tom Babinszki, Mark Barratt, Mike Barta, Sandy
Bartell, Kynn Bartlett, Chris Beer, Charles Belov, Marco Bertoni, Harvey
Bingham, Chris Blouch, Paul Bohman, Frederick Boland, Denis Boudreau,
Patrice Bourlon, Andy Brown, Dick Brown, Doyle Burnett, Raven Calais,
Ben Caldwell, Tomas Caspers, Roberto Castaldo, Sofia Celic-Li, Sambhavi
Chandrashekar, Mike Cherim, Jonathan Chetwynd, Wendy Chisholm, Alan
Chuter, David M Clark, Joe Clark, Darcy Clarke, James Coltham, Earl
Cousins, James Craig, Tom Croucher, Pierce Crowell, Nir Dagan, Daniel
Dardailler, Geoff Deering, Sébastien Delorme, Pete DeVasto, Iyad Abu
Doush, Sylvie Duchateau, Cherie Eckholm, Roberto Ellero, Don Evans,
Gavin Evans, Neal Ewers, Steve Faulkner, Bengt Farre, Lainey Feingold,
Wilco Fiers, Michel Fitos, Alan J. Flavell, Nikolaos Floratos, Kentarou
Fukuda, Miguel Garcia, P.J. Gardner, Alistair Garrison, Greg Gay, Becky
Gibson, Al Gilman, Kerstin Goldsmith, Michael Grade, Karl Groves,
Loretta Guarino Reid, Jon Gunderson, Emmanuelle Gutiérrez y Restrepo,
Brian Hardy, Eric Hansen, Benjamin Hawkes-Lewis, Sean Hayes, Shawn
Henry, Hans Hillen, Donovan Hipke, Bjoern Hoehrmann, Allen Hoffman,
Chris Hofstader, Yvette Hoitink, Martijn Houtepen, Carlos Iglesias,
Richard Ishida, Jonas Jacek, Ian Jacobs, Phill Jenkins, Barry Johnson,
Duff Johnson, Jyotsna Kaki, Shilpi Kapoor, Leonard R. Kasday, Kazuhito
Kidachi, Ken Kipness, Johannes Koch, Marja-Riitta Koivunen, Maureen
Kraft, Preety Kumar, Kristjan Kure, Andrew LaHart, Gez Lemon, Chuck
Letourneau, Aurélien Levy, Harry Loots, Scott Luebking, Tim Lacy, Jim
Ley, Alex Li, William Loughborough, N Maffeo, Mark Magennis, Erich
Manser, Kapsi Maria, Luca Mascaro, Matt May, Sheena McCullagh, Liam
McGee, Jens Oliver Meiert, Niqui Merret, Jonathan Metz, Alessandro
Miele, Steven Miller, Mathew J Mirabella, Matt May, Marti McCuller,
Sorcha Moore, Charles F. Munat, Robert Neff, Charles Nevile, Liddy
Nevile, Dylan Nicholson, Bruno von Niman, Tim Noonan, Sebastiano
Nutarelli, Graham Oliver, Sean B. Palmer, Charu Pandhi, evarshi Pant,
Nigel Peck, Anne Pemberton, David Poehlman, Ian Pouncey, Charles
Pritchard, Kerstin Probiesch, W Reagan, Adam Victor Reed, Chris Reeve,
Chris Ridpath, Lee Roberts, Mark Rogers, Raph de Rooij, Gregory J.
Rosmaita, Matthew Ross, Sharron Rush, Joel Sanda, Janina Sajka, Roberto
Scano, Gordon Schantz, Tim van Schie, Wolf Schmidt, Stefan Schnabel,
Cynthia Shelly, Glenda Sims, John Slatin, Becky Smith, Jared Smith, Andi
Snow-Weaver, Neil Soiffer, Mike Squillace, Michael Stenitzer, Diane
Stottlemyer, Christophe Strobbe, Sarah J Swierenga, Jim Thatcher, Terry
Thompson, Justin Thorp, David Todd, Mary Utt, Jean Vanderdonckt, Carlos
A Velasco, Eric Velleman, Gijs Veyfeyken, Dena Wainwright, Paul Walsch,
Daman Wandke, Richard Warren, Elle Waters, Takayuki Watanabe, Gian Wild,
David Wooley, Wu Wei, Kenny Zhang, Leona Zumbo.
::::

:::: {#enabling-funders .section}
::: header-wrapper
### B.3 Enabling funders {#b-3-enabling-funders}

[](#enabling-funders){.self-link
aria-label="Permalink for Appendix B.3"}
:::

This publication has been funded in part with U.S. Federal funds from
the Health and Human Services, National Institute on Disability,
Independent Living, and Rehabilitation Research (NIDILRR), initially
under contract number ED-OSE-10-C-0067, then under contract number
HHSP23301500054C, and now under HHS75P00120P00168. The content of this
publication does not necessarily reflect the views or policies of the
U.S. Department of Health and Human Services or the U.S. Department of
Education, nor does mention of trade names, commercial products, or
organizations imply endorsement by the U.S. Government.
::::
::::::::::

:::::: {#references .section .appendix}
::: header-wrapper
## C. References {#c-references}

[](#references){.self-link aria-label="Permalink for Appendix C."}
:::

:::: {#informative-references .section}
::: header-wrapper
### C.1 Informative references {#c-1-informative-references}

[](#informative-references){.self-link
aria-label="Permalink for Appendix C.1"}
:::

\[css3-values\]
: [CSS Values and Units Module Level
  3](https://www.w3.org/TR/css-values-3/). Tab Atkins Jr.; Elika Etemad.
  W3C. 22 March 2024. W3C Candidate Recommendation. URL:
  <https://www.w3.org/TR/css-values-3/>

\[HTML\]
: [HTML Standard](https://html.spec.whatwg.org/multipage/). Anne van
  Kesteren; Domenic Denicola; Dominic Farolino; Ian Hickson; Philip
  Jägenstedt; Simon Pieters. WHATWG. Living Standard. URL:
  <https://html.spec.whatwg.org/multipage/>

\[ISO_9241-391\]
: [Ergonomics of human-system interaction---Part 391: Requirements,
  analysis and compliance test methods for the reduction of
  photosensitive seizures](https://www.iso.org/standard/56350.html).
  International Standards Organization. URL:
  <https://www.iso.org/standard/56350.html>

\[pointerevents\]
: [Pointer Events](https://www.w3.org/TR/pointerevents/). Jacob Rossi;
  Matt Brubeck. W3C. 4 April 2019. W3C Recommendation. URL:
  <https://www.w3.org/TR/pointerevents/>

\[RFC2119\]
: [Key words for use in RFCs to Indicate Requirement
  Levels](https://www.rfc-editor.org/rfc/rfc2119). S. Bradner. IETF.
  March 1997. Best Current Practice. URL:
  <https://www.rfc-editor.org/rfc/rfc2119>

\[SRGB\]
: [Multimedia systems and equipment - Colour measurement and
  management - Part 2-1: Colour management - Default RGB colour space -
  sRGB](https://webstore.iec.ch/publication/6169). IEC. URL:
  <https://webstore.iec.ch/publication/6169>

\[UAAG10\]
: [User Agent Accessibility Guidelines
  1.0](https://www.w3.org/TR/UAAG10/). Ian Jacobs; Jon Gunderson; Eric
  Hansen. W3C. 17 December 2002. W3C Recommendation. URL:
  <https://www.w3.org/TR/UAAG10/>

\[UNESCO\]
: [International Standard Classification of
  Education](https://unesdoc.unesco.org/ark:/48223/pf0000219109). 2011.
  URL: <https://unesdoc.unesco.org/ark:/48223/pf0000219109>

\[WAI-WEBCONTENT\]
: [Web Content Accessibility Guidelines
  1.0](https://www.w3.org/TR/WAI-WEBCONTENT/). Wendy Chisholm; Gregg
  Vanderheiden; Ian Jacobs. W3C. 5 May 1999. W3C Recommendation. URL:
  <https://www.w3.org/TR/WAI-WEBCONTENT/>

\[WCAG20\]
: [Web Content Accessibility Guidelines (WCAG)
  2.0](https://www.w3.org/TR/WCAG20/). Ben Caldwell; Michael Cooper;
  Loretta Guarino Reid; Gregg Vanderheiden et al. W3C. 11 December 2008.
  W3C Recommendation. URL: <https://www.w3.org/TR/WCAG20/>

\[WCAG21\]
: [Web Content Accessibility Guidelines (WCAG)
  2.1](https://www.w3.org/TR/WCAG21/). Michael Cooper; Andrew
  Kirkpatrick; Joshue O\'Connor; Alastair Campbell. W3C. 21
  September 2023. W3C Recommendation. URL:
  <https://www.w3.org/TR/WCAG21/>
::::
::::::

[[↑]{.abbr title="Back to Top"}](#title)

:::: {#dfn-panel-for-dfn-abbreviations .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: abbreviation"}
[]{.caret}

::: {}
[Permalink](#dfn-abbreviations){.self-link
aria-label="Permalink for definition: abbreviation. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 3.1.4
  Abbreviations](#ref-for-dfn-abbreviations-1 "§ 3.1.4 Abbreviations")
::::

:::: {#dfn-panel-for-dfn-accessibility-supported .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: accessibility supported"}
[]{.caret}

::: {}
[Permalink](#dfn-accessibility-supported){.self-link
aria-label="Permalink for definition: accessibility supported. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.5.4 Motion
  Actuation](#ref-for-dfn-accessibility-supported-1 "§ 2.5.4 Motion Actuation")
- [§ 5.
  Conformance](#ref-for-dfn-accessibility-supported-2 "§ 5. Conformance")
- [§ 5.2.4 Only Accessibility-Supported Ways of Using
  Technologies](#ref-for-dfn-accessibility-supported-3 "§ 5.2.4 Only Accessibility-Supported Ways of Using Technologies")
- [§ 5.2.5
  Non-Interference](#ref-for-dfn-accessibility-supported-4 "§ 5.2.5 Non-Interference")
- [§ 5.5 Statement of Partial Conformance -
  Language](#ref-for-dfn-accessibility-supported-5 "§ 5.5 Statement of Partial Conformance - Language")
- [§ 6.
  Glossary](#ref-for-dfn-accessibility-supported-6 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-alternative-for-time-based-media .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: alternative for time-based media"}
[]{.caret}

::: {}
[Permalink](#dfn-alternative-for-time-based-media){.self-link
aria-label="Permalink for definition: alternative for time-based media. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.2.1 Audio-only and Video-only
  (Prerecorded)](#ref-for-dfn-alternative-for-time-based-media-1 "§ 1.2.1 Audio-only and Video-only (Prerecorded)")
- [§ 1.2.3 Audio Description or Media Alternative
  (Prerecorded)](#ref-for-dfn-alternative-for-time-based-media-2 "§ 1.2.3 Audio Description or Media Alternative (Prerecorded)")
- [§ 1.2.8 Media Alternative
  (Prerecorded)](#ref-for-dfn-alternative-for-time-based-media-3 "§ 1.2.8 Media Alternative (Prerecorded)")
- [§ 1.2.9 Audio-only
  (Live)](#ref-for-dfn-alternative-for-time-based-media-4 "§ 1.2.9 Audio-only (Live)")
::::

:::: {#dfn-panel-for-dfn-ambiguous-to-users-in-general .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: ambiguous to users in general"}
[]{.caret}

::: {}
[Permalink](#dfn-ambiguous-to-users-in-general){.self-link
aria-label="Permalink for definition: ambiguous to users in general. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.4.4 Link Purpose (In
  Context)](#ref-for-dfn-ambiguous-to-users-in-general-1 "§ 2.4.4 Link Purpose (In Context)")
- [§ 2.4.9 Link Purpose (Link
  Only)](#ref-for-dfn-ambiguous-to-users-in-general-2 "§ 2.4.9 Link Purpose (Link Only)")
::::

:::: {#dfn-panel-for-dfn-ascii-art .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: ASCII art"}
[]{.caret}

::: {}
[Permalink](#dfn-ascii-art){.self-link
aria-label="Permalink for definition: ASCII art. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 6. Glossary](#ref-for-dfn-ascii-art-1 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-assistive-technologies .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: assistive technology"}
[]{.caret}

::: {}
[Permalink](#dfn-assistive-technologies){.self-link
aria-label="Permalink for definition: assistive technology. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.1.1 Non-text
  Content](#ref-for-dfn-assistive-technologies-1 "§ 1.1.1 Non-text Content")
- [§ 1.4.4 Resize
  Text](#ref-for-dfn-assistive-technologies-2 "§ 1.4.4 Resize Text")
- [§ 1.4.8 Visual
  Presentation](#ref-for-dfn-assistive-technologies-3 "§ 1.4.8 Visual Presentation")
- [§ 4.1.2 Name, Role,
  Value](#ref-for-dfn-assistive-technologies-4 "§ 4.1.2 Name, Role, Value")
- [§ 4.1.3 Status
  Messages](#ref-for-dfn-assistive-technologies-5 "§ 4.1.3 Status Messages")
- [§ 6. Glossary](#ref-for-dfn-assistive-technologies-6 "§ 6. Glossary")
  [(2)](#ref-for-dfn-assistive-technologies-7 "Reference 2")
  [(3)](#ref-for-dfn-assistive-technologies-8 "Reference 3")
  [(4)](#ref-for-dfn-assistive-technologies-9 "Reference 4")
  [(5)](#ref-for-dfn-assistive-technologies-10 "Reference 5")
::::

:::: {#dfn-panel-for-dfn-audio .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: audio"}
[]{.caret}

::: {}
[Permalink](#dfn-audio){.self-link
aria-label="Permalink for definition: audio. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.2.2 Captions
  (Prerecorded)](#ref-for-dfn-audio-1 "§ 1.2.2 Captions (Prerecorded)")
- [§ 1.2.4 Captions
  (Live)](#ref-for-dfn-audio-2 "§ 1.2.4 Captions (Live)")
- [§ 1.2.6 Sign Language
  (Prerecorded)](#ref-for-dfn-audio-3 "§ 1.2.6 Sign Language (Prerecorded)")
- [§ 6. Glossary](#ref-for-dfn-audio-4 "§ 6. Glossary")
  [(2)](#ref-for-dfn-audio-5 "Reference 2")
  [(3)](#ref-for-dfn-audio-6 "Reference 3")
  [(4)](#ref-for-dfn-audio-7 "Reference 4")
::::

:::: {#dfn-panel-for-dfn-audio-descriptions .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: audio description"}
[]{.caret}

::: {}
[Permalink](#dfn-audio-descriptions){.self-link
aria-label="Permalink for definition: audio description. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.2.3 Audio Description or Media Alternative
  (Prerecorded)](#ref-for-dfn-audio-descriptions-1 "§ 1.2.3 Audio Description or Media Alternative (Prerecorded)")
- [§ 1.2.5 Audio Description
  (Prerecorded)](#ref-for-dfn-audio-descriptions-2 "§ 1.2.5 Audio Description (Prerecorded)")
- [§ 1.2.7 Extended Audio Description
  (Prerecorded)](#ref-for-dfn-audio-descriptions-3 "§ 1.2.7 Extended Audio Description (Prerecorded)")
- [§ 6. Glossary](#ref-for-dfn-audio-descriptions-4 "§ 6. Glossary")
  [(2)](#ref-for-dfn-audio-descriptions-5 "Reference 2")
::::

:::: {#dfn-panel-for-dfn-audio-only .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: audio-only"}
[]{.caret}

::: {}
[Permalink](#dfn-audio-only){.self-link
aria-label="Permalink for definition: audio-only. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.2.1 Audio-only and Video-only
  (Prerecorded)](#ref-for-dfn-audio-only-1 "§ 1.2.1 Audio-only and Video-only (Prerecorded)")
- [§ 1.2.9 Audio-only
  (Live)](#ref-for-dfn-audio-only-2 "§ 1.2.9 Audio-only (Live)")
- [§ 1.4.7 Low or No Background
  Audio](#ref-for-dfn-audio-only-3 "§ 1.4.7 Low or No Background Audio")
::::

:::: {#dfn-panel-for-dfn-blinking .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: blinking"}
[]{.caret}

::: {}
[Permalink](#dfn-blinking){.self-link
aria-label="Permalink for definition: blinking. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.2.2 Pause, Stop,
  Hide](#ref-for-dfn-blinking-1 "§ 2.2.2 Pause, Stop, Hide")
- [§ 6. Glossary](#ref-for-dfn-blinking-2 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-blocks-of-text .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: blocks of text"}
[]{.caret}

::: {}
[Permalink](#dfn-blocks-of-text){.self-link
aria-label="Permalink for definition: blocks of text. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.4.8 Visual
  Presentation](#ref-for-dfn-blocks-of-text-1 "§ 1.4.8 Visual Presentation")
- [§ 2.5.5 Target Size
  (Enhanced)](#ref-for-dfn-blocks-of-text-2 "§ 2.5.5 Target Size (Enhanced)")
- [§ 6. Glossary](#ref-for-dfn-blocks-of-text-3 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-captcha .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: CAPTCHA"}
[]{.caret}

::: {}
[Permalink](#dfn-captcha){.self-link
aria-label="Permalink for definition: CAPTCHA. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.1.1 Non-text
  Content](#ref-for-dfn-captcha-1 "§ 1.1.1 Non-text Content")
- [§ 1.4.7 Low or No Background
  Audio](#ref-for-dfn-captcha-2 "§ 1.4.7 Low or No Background Audio")
::::

:::: {#dfn-panel-for-dfn-captions .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: captions"}
[]{.caret}

::: {}
[Permalink](#dfn-captions){.self-link
aria-label="Permalink for definition: captions. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.2.2 Captions
  (Prerecorded)](#ref-for-dfn-captions-1 "§ 1.2.2 Captions (Prerecorded)")
- [§ 1.2.4 Captions
  (Live)](#ref-for-dfn-captions-2 "§ 1.2.4 Captions (Live)")
- [§ 1.4.4 Resize Text](#ref-for-dfn-captions-3 "§ 1.4.4 Resize Text")
::::

:::: {#dfn-panel-for-dfn-change-of-context .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: changes of context"}
[]{.caret}

::: {}
[Permalink](#dfn-change-of-context){.self-link
aria-label="Permalink for definition: changes of context. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 3.2.1 On
  Focus](#ref-for-dfn-change-of-context-1 "§ 3.2.1 On Focus")
- [§ 3.2.2 On
  Input](#ref-for-dfn-change-of-context-2 "§ 3.2.2 On Input")
- [§ 3.2.5 Change on
  Request](#ref-for-dfn-change-of-context-3 "§ 3.2.5 Change on Request")
- [§ 6. Glossary](#ref-for-dfn-change-of-context-4 "§ 6. Glossary")
- [§ A. Change Log](#ref-for-dfn-change-of-context-5 "§ A. Change Log")
::::

:::: {#dfn-panel-for-dfn-cognitive-function-test .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: cognitive function test"}
[]{.caret}

::: {}
[Permalink](#dfn-cognitive-function-test){.self-link
aria-label="Permalink for definition: cognitive function test. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 3.3.8 Accessible Authentication
  (Minimum)](#ref-for-dfn-cognitive-function-test-1 "§ 3.3.8 Accessible Authentication (Minimum)")
- [§ 3.3.9 Accessible Authentication
  (Enhanced)](#ref-for-dfn-cognitive-function-test-2 "§ 3.3.9 Accessible Authentication (Enhanced)")
- [§ A. Change
  Log](#ref-for-dfn-cognitive-function-test-3 "§ A. Change Log")
::::

:::: {#dfn-panel-for-dfn-conform .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: conformance"}
[]{.caret}

::: {}
[Permalink](#dfn-conform){.self-link
aria-label="Permalink for definition: conformance. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 5. Conformance](#ref-for-dfn-conform-1 "§ 5. Conformance")
- [§ 5.2.2 Full pages](#ref-for-dfn-conform-2 "§ 5.2.2 Full pages")
- [§ 6. Glossary](#ref-for-dfn-conform-3 "§ 6. Glossary")
  [(2)](#ref-for-dfn-conform-4 "Reference 2")
  [(3)](#ref-for-dfn-conform-5 "Reference 3")
::::

:::: {#dfn-panel-for-dfn-conforming-alternate-versions .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: conforming alternate version"}
[]{.caret}

::: {}
[Permalink](#dfn-conforming-alternate-versions){.self-link
aria-label="Permalink for definition: conforming alternate version. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 5.2.1 Conformance
  Level](#ref-for-dfn-conforming-alternate-versions-1 "§ 5.2.1 Conformance Level")
::::

:::: {#dfn-panel-for-dfn-content .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: content"}
[]{.caret}

::: {}
[Permalink](#dfn-content){.self-link
aria-label="Permalink for definition: content. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.4.13 Focus
  Appearance](#ref-for-dfn-content-1 "§ 2.4.13 Focus Appearance")
- [§ 6. Glossary](#ref-for-dfn-content-2 "§ 6. Glossary")
  [(2)](#ref-for-dfn-content-3 "Reference 2")
  [(3)](#ref-for-dfn-content-4 "Reference 3")
  [(4)](#ref-for-dfn-content-5 "Reference 4")
::::

:::: {#dfn-panel-for-dfn-context-sensitive-help .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: context-sensitive help"}
[]{.caret}

::: {}
[Permalink](#dfn-context-sensitive-help){.self-link
aria-label="Permalink for definition: context-sensitive help. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 3.3.5 Help](#ref-for-dfn-context-sensitive-help-1 "§ 3.3.5 Help")
::::

:::: {#dfn-panel-for-dfn-contrast-ratio .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: contrast ratio"}
[]{.caret}

::: {}
[Permalink](#dfn-contrast-ratio){.self-link
aria-label="Permalink for definition: contrast ratio. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.4.3 Contrast
  (Minimum)](#ref-for-dfn-contrast-ratio-1 "§ 1.4.3 Contrast (Minimum)")
- [§ 1.4.6 Contrast
  (Enhanced)](#ref-for-dfn-contrast-ratio-2 "§ 1.4.6 Contrast (Enhanced)")
- [§ 1.4.11 Non-text
  Contrast](#ref-for-dfn-contrast-ratio-3 "§ 1.4.11 Non-text Contrast")
::::

:::: {#dfn-panel-for-dfn-correct-reading-sequence .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: correct reading sequence"}
[]{.caret}

::: {}
[Permalink](#dfn-correct-reading-sequence){.self-link
aria-label="Permalink for definition: correct reading sequence. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.3.2 Meaningful
  Sequence](#ref-for-dfn-correct-reading-sequence-1 "§ 1.3.2 Meaningful Sequence")
::::

:::: {#dfn-panel-for-dfn-css-pixels .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: CSS pixel"}
[]{.caret}

::: {}
[Permalink](#dfn-css-pixels){.self-link
aria-label="Permalink for definition: CSS pixel. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.4.10 Reflow](#ref-for-dfn-css-pixels-1 "§ 1.4.10 Reflow")
  [(2)](#ref-for-dfn-css-pixels-2 "Reference 2")
- [§ 2.4.13 Focus
  Appearance](#ref-for-dfn-css-pixels-3 "§ 2.4.13 Focus Appearance")
- [§ 2.5.5 Target Size
  (Enhanced)](#ref-for-dfn-css-pixels-4 "§ 2.5.5 Target Size (Enhanced)")
- [§ 2.5.8 Target Size
  (Minimum)](#ref-for-dfn-css-pixels-5 "§ 2.5.8 Target Size (Minimum)")
::::

:::: {#dfn-panel-for-dfn-down-event .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: down-event"}
[]{.caret}

::: {}
[Permalink](#dfn-down-event){.self-link
aria-label="Permalink for definition: down-event. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.5.2 Pointer
  Cancellation](#ref-for-dfn-down-event-1 "§ 2.5.2 Pointer Cancellation")
- [§ 6. Glossary](#ref-for-dfn-down-event-2 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-dragging-movements .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: dragging movement"}
[]{.caret}

::: {}
[Permalink](#dfn-dragging-movements){.self-link
aria-label="Permalink for definition: dragging movement. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.5.7 Dragging
  Movements](#ref-for-dfn-dragging-movements-1 "§ 2.5.7 Dragging Movements")
::::

:::: {#dfn-panel-for-dfn-emergency .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: emergency"}
[]{.caret}

::: {}
[Permalink](#dfn-emergency){.self-link
aria-label="Permalink for definition: emergency. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.2.4
  Interruptions](#ref-for-dfn-emergency-1 "§ 2.2.4 Interruptions")
::::

:::: {#dfn-panel-for-dfn-essential .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: essential"}
[]{.caret}

::: {}
[Permalink](#dfn-essential){.self-link
aria-label="Permalink for definition: essential. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.3.4 Orientation](#ref-for-dfn-essential-1 "§ 1.3.4 Orientation")
- [§ 1.4.5 Images of
  Text](#ref-for-dfn-essential-2 "§ 1.4.5 Images of Text")
- [§ 1.4.9 Images of Text (No
  Exception)](#ref-for-dfn-essential-3 "§ 1.4.9 Images of Text (No Exception)")
- [§ 1.4.11 Non-text
  Contrast](#ref-for-dfn-essential-4 "§ 1.4.11 Non-text Contrast")
- [§ 2.2.1 Timing
  Adjustable](#ref-for-dfn-essential-5 "§ 2.2.1 Timing Adjustable")
- [§ 2.2.2 Pause, Stop,
  Hide](#ref-for-dfn-essential-6 "§ 2.2.2 Pause, Stop, Hide")
- [§ 2.2.3 No Timing](#ref-for-dfn-essential-7 "§ 2.2.3 No Timing")
- [§ 2.3.3 Animation from
  Interactions](#ref-for-dfn-essential-8 "§ 2.3.3 Animation from Interactions")
- [§ 2.5.1 Pointer
  Gestures](#ref-for-dfn-essential-9 "§ 2.5.1 Pointer Gestures")
- [§ 2.5.2 Pointer
  Cancellation](#ref-for-dfn-essential-10 "§ 2.5.2 Pointer Cancellation")
- [§ 2.5.4 Motion
  Actuation](#ref-for-dfn-essential-11 "§ 2.5.4 Motion Actuation")
- [§ 2.5.5 Target Size
  (Enhanced)](#ref-for-dfn-essential-12 "§ 2.5.5 Target Size (Enhanced)")
- [§ 2.5.6 Concurrent Input
  Mechanisms](#ref-for-dfn-essential-13 "§ 2.5.6 Concurrent Input Mechanisms")
- [§ 2.5.7 Dragging
  Movements](#ref-for-dfn-essential-14 "§ 2.5.7 Dragging Movements")
- [§ 2.5.8 Target Size
  (Minimum)](#ref-for-dfn-essential-15 "§ 2.5.8 Target Size (Minimum)")
- [§ 3.3.7 Redundant
  Entry](#ref-for-dfn-essential-16 "§ 3.3.7 Redundant Entry")
::::

:::: {#dfn-panel-for-dfn-extended-audio-description .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: extended audio description"}
[]{.caret}

::: {}
[Permalink](#dfn-extended-audio-description){.self-link
aria-label="Permalink for definition: extended audio description. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.2.7 Extended Audio Description
  (Prerecorded)](#ref-for-dfn-extended-audio-description-1 "§ 1.2.7 Extended Audio Description (Prerecorded)")
- [§ 6.
  Glossary](#ref-for-dfn-extended-audio-description-2 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-flashes .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: flash"}
[]{.caret}

::: {}
[Permalink](#dfn-flashes){.self-link
aria-label="Permalink for definition: flash. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.3.1 Three Flashes or Below
  Threshold](#ref-for-dfn-flashes-1 "§ 2.3.1 Three Flashes or Below Threshold")
- [§ 2.3.2 Three
  Flashes](#ref-for-dfn-flashes-2 "§ 2.3.2 Three Flashes")
- [§ 6. Glossary](#ref-for-dfn-flashes-3 "§ 6. Glossary")
  [(2)](#ref-for-dfn-flashes-4 "Reference 2")
::::

:::: {#dfn-panel-for-dfn-focus-indicator .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: focus indicator"}
[]{.caret}

::: {}
[Permalink](#dfn-focus-indicator){.self-link
aria-label="Permalink for definition: focus indicator. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.4.7 Focus
  Visible](#ref-for-dfn-focus-indicator-1 "§ 2.4.7 Focus Visible")
- [§ 2.4.13 Focus
  Appearance](#ref-for-dfn-focus-indicator-2 "§ 2.4.13 Focus Appearance")
::::

:::: {#dfn-panel-for-dfn-functionality .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: functionality"}
[]{.caret}

::: {}
[Permalink](#dfn-functionality){.self-link
aria-label="Permalink for definition: functionality. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.1.1 Keyboard](#ref-for-dfn-functionality-1 "§ 2.1.1 Keyboard")
- [§ 2.1.3 Keyboard (No
  Exception)](#ref-for-dfn-functionality-2 "§ 2.1.3 Keyboard (No Exception)")
- [§ 2.5.1 Pointer
  Gestures](#ref-for-dfn-functionality-3 "§ 2.5.1 Pointer Gestures")
- [§ 2.5.2 Pointer
  Cancellation](#ref-for-dfn-functionality-4 "§ 2.5.2 Pointer Cancellation")
- [§ 2.5.4 Motion
  Actuation](#ref-for-dfn-functionality-5 "§ 2.5.4 Motion Actuation")
- [§ 2.5.7 Dragging
  Movements](#ref-for-dfn-functionality-6 "§ 2.5.7 Dragging Movements")
- [§ 6. Glossary](#ref-for-dfn-functionality-7 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-general-flash-and-red-flash-thresholds .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: general flash and red flash thresholds"}
[]{.caret}

::: {}
[Permalink](#dfn-general-flash-and-red-flash-thresholds){.self-link
aria-label="Permalink for definition: general flash and red flash thresholds. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.3.1 Three Flashes or Below
  Threshold](#ref-for-dfn-general-flash-and-red-flash-thresholds-1 "§ 2.3.1 Three Flashes or Below Threshold")
- [§ 6.
  Glossary](#ref-for-dfn-general-flash-and-red-flash-thresholds-2 "§ 6. Glossary")
- [§ A. Change
  Log](#ref-for-dfn-general-flash-and-red-flash-thresholds-3 "§ A. Change Log")
::::

:::: {#dfn-panel-for-dfn-human-language-s .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: human language"}
[]{.caret}

::: {}
[Permalink](#dfn-human-language-s){.self-link
aria-label="Permalink for definition: human language. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.4.12 Text
  Spacing](#ref-for-dfn-human-language-s-1 "§ 1.4.12 Text Spacing")
- [§ 3.1.1 Language of
  Page](#ref-for-dfn-human-language-s-2 "§ 3.1.1 Language of Page")
- [§ 3.1.2 Language of
  Parts](#ref-for-dfn-human-language-s-3 "§ 3.1.2 Language of Parts")
- [§ 6. Glossary](#ref-for-dfn-human-language-s-4 "§ 6. Glossary")
  [(2)](#ref-for-dfn-human-language-s-5 "Reference 2")
  [(3)](#ref-for-dfn-human-language-s-6 "Reference 3")
  [(4)](#ref-for-dfn-human-language-s-7 "Reference 4")
::::

:::: {#dfn-panel-for-dfn-idioms .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: idiom"}
[]{.caret}

::: {}
[Permalink](#dfn-idioms){.self-link
aria-label="Permalink for definition: idiom. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 3.1.3 Unusual Words](#ref-for-dfn-idioms-1 "§ 3.1.3 Unusual Words")
::::

:::: {#dfn-panel-for-dfn-images-of-text .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: image of text"}
[]{.caret}

::: {}
[Permalink](#dfn-images-of-text){.self-link
aria-label="Permalink for definition: image of text. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.4.3 Contrast
  (Minimum)](#ref-for-dfn-images-of-text-1 "§ 1.4.3 Contrast (Minimum)")
- [§ 1.4.4 Resize
  Text](#ref-for-dfn-images-of-text-2 "§ 1.4.4 Resize Text")
- [§ 1.4.5 Images of
  Text](#ref-for-dfn-images-of-text-3 "§ 1.4.5 Images of Text")
- [§ 1.4.6 Contrast
  (Enhanced)](#ref-for-dfn-images-of-text-4 "§ 1.4.6 Contrast (Enhanced)")
- [§ 1.4.9 Images of Text (No
  Exception)](#ref-for-dfn-images-of-text-5 "§ 1.4.9 Images of Text (No Exception)")
- [§ 2.5.3 Label in
  Name](#ref-for-dfn-images-of-text-6 "§ 2.5.3 Label in Name")
- [§ 6. Glossary](#ref-for-dfn-images-of-text-7 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-informative .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: informative"}
[]{.caret}

::: {}
[Permalink](#dfn-informative){.self-link
aria-label="Permalink for definition: informative. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 5.1 Interpreting Normative
  Requirements](#ref-for-dfn-informative-1 "§ 5.1 Interpreting Normative Requirements")
- [§ 6. Glossary](#ref-for-dfn-informative-2 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-input-error .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: input error"}
[]{.caret}

::: {}
[Permalink](#dfn-input-error){.self-link
aria-label="Permalink for definition: input error. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.4.13 Content on Hover or
  Focus](#ref-for-dfn-input-error-1 "§ 1.4.13 Content on Hover or Focus")
- [§ 3.3.1 Error
  Identification](#ref-for-dfn-input-error-2 "§ 3.3.1 Error Identification")
- [§ 3.3.3 Error
  Suggestion](#ref-for-dfn-input-error-3 "§ 3.3.3 Error Suggestion")
- [§ 3.3.4 Error Prevention (Legal, Financial,
  Data)](#ref-for-dfn-input-error-4 "§ 3.3.4 Error Prevention (Legal, Financial, Data)")
- [§ 3.3.6 Error Prevention
  (All)](#ref-for-dfn-input-error-5 "§ 3.3.6 Error Prevention (All)")
::::

:::: {#dfn-panel-for-dfn-jargon .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: jargon"}
[]{.caret}

::: {}
[Permalink](#dfn-jargon){.self-link
aria-label="Permalink for definition: jargon. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 3.1.3 Unusual Words](#ref-for-dfn-jargon-1 "§ 3.1.3 Unusual Words")
::::

:::: {#dfn-panel-for-dfn-keyboard-interface .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: keyboard interface"}
[]{.caret}

::: {}
[Permalink](#dfn-keyboard-interface){.self-link
aria-label="Permalink for definition: keyboard interface. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.1.1
  Keyboard](#ref-for-dfn-keyboard-interface-1 "§ 2.1.1 Keyboard")
- [§ 2.1.2 No Keyboard
  Trap](#ref-for-dfn-keyboard-interface-2 "§ 2.1.2 No Keyboard Trap")
- [§ 2.1.3 Keyboard (No
  Exception)](#ref-for-dfn-keyboard-interface-3 "§ 2.1.3 Keyboard (No Exception)")
- [§ 6. Glossary](#ref-for-dfn-keyboard-interface-4 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-keyboard-shortcuts .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: keyboard shortcut"}
[]{.caret}

::: {}
[Permalink](#dfn-keyboard-shortcuts){.self-link
aria-label="Permalink for definition: keyboard shortcut. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.1.4 Character Key
  Shortcuts](#ref-for-dfn-keyboard-shortcuts-1 "§ 2.1.4 Character Key Shortcuts")
::::

:::: {#dfn-panel-for-dfn-labels .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: label"}
[]{.caret}

::: {}
[Permalink](#dfn-labels){.self-link
aria-label="Permalink for definition: label. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.4.6 Headings and
  Labels](#ref-for-dfn-labels-1 "§ 2.4.6 Headings and Labels")
- [§ 2.5.3 Label in Name](#ref-for-dfn-labels-2 "§ 2.5.3 Label in Name")
- [§ 3.3.2 Labels or
  Instructions](#ref-for-dfn-labels-3 "§ 3.3.2 Labels or Instructions")
- [§ 6. Glossary](#ref-for-dfn-labels-4 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-large-scale .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: large scale"}
[]{.caret}

::: {}
[Permalink](#dfn-large-scale){.self-link
aria-label="Permalink for definition: large scale. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.4.3 Contrast
  (Minimum)](#ref-for-dfn-large-scale-1 "§ 1.4.3 Contrast (Minimum)")
- [§ 1.4.6 Contrast
  (Enhanced)](#ref-for-dfn-large-scale-2 "§ 1.4.6 Contrast (Enhanced)")
::::

:::: {#dfn-panel-for-dfn-legal-commitments .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: legal commitments"}
[]{.caret}

::: {}
[Permalink](#dfn-legal-commitments){.self-link
aria-label="Permalink for definition: legal commitments. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 3.3.4 Error Prevention (Legal, Financial,
  Data)](#ref-for-dfn-legal-commitments-1 "§ 3.3.4 Error Prevention (Legal, Financial, Data)")
::::

:::: {#dfn-panel-for-dfn-purpose-of-each-link .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: link purpose"}
[]{.caret}

::: {}
[Permalink](#dfn-purpose-of-each-link){.self-link
aria-label="Permalink for definition: link purpose. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.4.4 Link Purpose (In
  Context)](#ref-for-dfn-purpose-of-each-link-1 "§ 2.4.4 Link Purpose (In Context)")
- [§ 2.4.9 Link Purpose (Link
  Only)](#ref-for-dfn-purpose-of-each-link-2 "§ 2.4.9 Link Purpose (Link Only)")
::::

:::: {#dfn-panel-for-dfn-live .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: live"}
[]{.caret}

::: {}
[Permalink](#dfn-live){.self-link
aria-label="Permalink for definition: live. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.2.4 Captions
  (Live)](#ref-for-dfn-live-1 "§ 1.2.4 Captions (Live)")
- [§ 1.2.9 Audio-only
  (Live)](#ref-for-dfn-live-2 "§ 1.2.9 Audio-only (Live)")
- [§ 6. Glossary](#ref-for-dfn-live-3 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-lower-secondary-education-level .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: lower secondary education level"}
[]{.caret}

::: {}
[Permalink](#dfn-lower-secondary-education-level){.self-link
aria-label="Permalink for definition: lower secondary education level. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 3.1.5 Reading
  Level](#ref-for-dfn-lower-secondary-education-level-1 "§ 3.1.5 Reading Level")
::::

:::: {#dfn-panel-for-dfn-mechanism .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: mechanism"}
[]{.caret}

::: {}
[Permalink](#dfn-mechanism){.self-link
aria-label="Permalink for definition: mechanism. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.4.2 Audio
  Control](#ref-for-dfn-mechanism-1 "§ 1.4.2 Audio Control")
- [§ 1.4.8 Visual
  Presentation](#ref-for-dfn-mechanism-2 "§ 1.4.8 Visual Presentation")
- [§ 1.4.13 Content on Hover or
  Focus](#ref-for-dfn-mechanism-3 "§ 1.4.13 Content on Hover or Focus")
- [§ 2.1.4 Character Key
  Shortcuts](#ref-for-dfn-mechanism-4 "§ 2.1.4 Character Key Shortcuts")
- [§ 2.2.2 Pause, Stop,
  Hide](#ref-for-dfn-mechanism-5 "§ 2.2.2 Pause, Stop, Hide")
- [§ 2.4.1 Bypass
  Blocks](#ref-for-dfn-mechanism-6 "§ 2.4.1 Bypass Blocks")
- [§ 2.4.9 Link Purpose (Link
  Only)](#ref-for-dfn-mechanism-7 "§ 2.4.9 Link Purpose (Link Only)")
- [§ 2.5.2 Pointer
  Cancellation](#ref-for-dfn-mechanism-8 "§ 2.5.2 Pointer Cancellation")
- [§ 3.1.3 Unusual
  Words](#ref-for-dfn-mechanism-9 "§ 3.1.3 Unusual Words")
- [§ 3.1.4
  Abbreviations](#ref-for-dfn-mechanism-10 "§ 3.1.4 Abbreviations")
- [§ 3.1.6
  Pronunciation](#ref-for-dfn-mechanism-11 "§ 3.1.6 Pronunciation")
- [§ 3.2.5 Change on
  Request](#ref-for-dfn-mechanism-12 "§ 3.2.5 Change on Request")
- [§ 3.2.6 Consistent
  Help](#ref-for-dfn-mechanism-13 "§ 3.2.6 Consistent Help")
- [§ 3.3.4 Error Prevention (Legal, Financial,
  Data)](#ref-for-dfn-mechanism-14 "§ 3.3.4 Error Prevention (Legal, Financial, Data)")
- [§ 3.3.6 Error Prevention
  (All)](#ref-for-dfn-mechanism-15 "§ 3.3.6 Error Prevention (All)")
- [§ 3.3.8 Accessible Authentication
  (Minimum)](#ref-for-dfn-mechanism-16 "§ 3.3.8 Accessible Authentication (Minimum)")
- [§ 3.3.9 Accessible Authentication
  (Enhanced)](#ref-for-dfn-mechanism-17 "§ 3.3.9 Accessible Authentication (Enhanced)")
- [§ 6. Glossary](#ref-for-dfn-mechanism-18 "§ 6. Glossary")
  [(2)](#ref-for-dfn-mechanism-19 "Reference 2")
::::

:::: {#dfn-panel-for-dfn-media-alternative-for-text .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: media alternative for text"}
[]{.caret}

::: {}
[Permalink](#dfn-media-alternative-for-text){.self-link
aria-label="Permalink for definition: media alternative for text. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.2.1 Audio-only and Video-only
  (Prerecorded)](#ref-for-dfn-media-alternative-for-text-1 "§ 1.2.1 Audio-only and Video-only (Prerecorded)")
- [§ 1.2.2 Captions
  (Prerecorded)](#ref-for-dfn-media-alternative-for-text-2 "§ 1.2.2 Captions (Prerecorded)")
- [§ 1.2.3 Audio Description or Media Alternative
  (Prerecorded)](#ref-for-dfn-media-alternative-for-text-3 "§ 1.2.3 Audio Description or Media Alternative (Prerecorded)")
- [§ 6.
  Glossary](#ref-for-dfn-media-alternative-for-text-4 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-motion-animation .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: motion animation"}
[]{.caret}

::: {}
[Permalink](#dfn-motion-animation){.self-link
aria-label="Permalink for definition: motion animation. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.3.3 Animation from
  Interactions](#ref-for-dfn-motion-animation-1 "§ 2.3.3 Animation from Interactions")
- [§ A. Change Log](#ref-for-dfn-motion-animation-2 "§ A. Change Log")
::::

:::: {#dfn-panel-for-dfn-bounding-boxes .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: minimum bounding box"}
[]{.caret}

::: {}
[Permalink](#dfn-bounding-boxes){.self-link
aria-label="Permalink for definition: minimum bounding box. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.5.8 Target Size
  (Minimum)](#ref-for-dfn-bounding-boxes-1 "§ 2.5.8 Target Size (Minimum)")
- [§ 6. Glossary](#ref-for-dfn-bounding-boxes-2 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-name .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: name"}
[]{.caret}

::: {}
[Permalink](#dfn-name){.self-link
aria-label="Permalink for definition: name. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.1.1 Non-text
  Content](#ref-for-dfn-name-1 "§ 1.1.1 Non-text Content")
- [§ 2.5.3 Label in Name](#ref-for-dfn-name-2 "§ 2.5.3 Label in Name")
- [§ 4.1.2 Name, Role,
  Value](#ref-for-dfn-name-3 "§ 4.1.2 Name, Role, Value")
- [§ 6. Glossary](#ref-for-dfn-name-4 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-navigated-sequentially .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: navigated sequentially"}
[]{.caret}

::: {}
[Permalink](#dfn-navigated-sequentially){.self-link
aria-label="Permalink for definition: navigated sequentially. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.4.3 Focus
  Order](#ref-for-dfn-navigated-sequentially-1 "§ 2.4.3 Focus Order")
::::

:::: {#dfn-panel-for-dfn-non-text-content .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: non-text content"}
[]{.caret}

::: {}
[Permalink](#dfn-non-text-content){.self-link
aria-label="Permalink for definition: non-text content. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.1.1 Non-text
  Content](#ref-for-dfn-non-text-content-1 "§ 1.1.1 Non-text Content")
- [§ 3.3.8 Accessible Authentication
  (Minimum)](#ref-for-dfn-non-text-content-2 "§ 3.3.8 Accessible Authentication (Minimum)")
- [§ 6. Glossary](#ref-for-dfn-non-text-content-3 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-normative .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: normative"}
[]{.caret}

::: {}
[Permalink](#dfn-normative){.self-link
aria-label="Permalink for definition: normative. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 5.1 Interpreting Normative
  Requirements](#ref-for-dfn-normative-1 "§ 5.1 Interpreting Normative Requirements")
- [§ 6. Glossary](#ref-for-dfn-normative-2 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-on-a-full-screen-window .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: on a full-screen window"}
[]{.caret}

::: {}
[Permalink](#dfn-on-a-full-screen-window){.self-link
aria-label="Permalink for definition: on a full-screen window. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.4.8 Visual
  Presentation](#ref-for-dfn-on-a-full-screen-window-1 "§ 1.4.8 Visual Presentation")
::::

:::: {#dfn-panel-for-dfn-pause .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: paused"}
[]{.caret}

::: {}
[Permalink](#dfn-pause){.self-link
aria-label="Permalink for definition: paused. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.4.2 Audio Control](#ref-for-dfn-pause-1 "§ 1.4.2 Audio Control")
- [§ 2.2.2 Pause, Stop,
  Hide](#ref-for-dfn-pause-2 "§ 2.2.2 Pause, Stop, Hide")
::::

:::: {#dfn-panel-for-dfn-perimeter .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: perimeter"}
[]{.caret}

::: {}
[Permalink](#dfn-perimeter){.self-link
aria-label="Permalink for definition: perimeter. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.4.13 Focus
  Appearance](#ref-for-dfn-perimeter-1 "§ 2.4.13 Focus Appearance")
::::

:::: {#dfn-panel-for-dfn-pointer-inputs .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: pointer input"}
[]{.caret}

::: {}
[Permalink](#dfn-pointer-inputs){.self-link
aria-label="Permalink for definition: pointer input. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.5.5 Target Size
  (Enhanced)](#ref-for-dfn-pointer-inputs-1 "§ 2.5.5 Target Size (Enhanced)")
- [§ 2.5.8 Target Size
  (Minimum)](#ref-for-dfn-pointer-inputs-2 "§ 2.5.8 Target Size (Minimum)")
::::

:::: {#dfn-panel-for-dfn-prerecorded .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: prerecorded"}
[]{.caret}

::: {}
[Permalink](#dfn-prerecorded){.self-link
aria-label="Permalink for definition: prerecorded. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.2.1 Audio-only and Video-only
  (Prerecorded)](#ref-for-dfn-prerecorded-1 "§ 1.2.1 Audio-only and Video-only (Prerecorded)")
- [§ 1.2.2 Captions
  (Prerecorded)](#ref-for-dfn-prerecorded-2 "§ 1.2.2 Captions (Prerecorded)")
- [§ 1.2.3 Audio Description or Media Alternative
  (Prerecorded)](#ref-for-dfn-prerecorded-3 "§ 1.2.3 Audio Description or Media Alternative (Prerecorded)")
- [§ 1.2.5 Audio Description
  (Prerecorded)](#ref-for-dfn-prerecorded-4 "§ 1.2.5 Audio Description (Prerecorded)")
- [§ 1.2.6 Sign Language
  (Prerecorded)](#ref-for-dfn-prerecorded-5 "§ 1.2.6 Sign Language (Prerecorded)")
- [§ 1.2.7 Extended Audio Description
  (Prerecorded)](#ref-for-dfn-prerecorded-6 "§ 1.2.7 Extended Audio Description (Prerecorded)")
- [§ 1.2.8 Media Alternative
  (Prerecorded)](#ref-for-dfn-prerecorded-7 "§ 1.2.8 Media Alternative (Prerecorded)")
- [§ 1.4.7 Low or No Background
  Audio](#ref-for-dfn-prerecorded-8 "§ 1.4.7 Low or No Background Audio")
::::

:::: {#dfn-panel-for-dfn-presentation .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: presentation"}
[]{.caret}

::: {}
[Permalink](#dfn-presentation){.self-link
aria-label="Permalink for definition: presentation. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.3.1 Info and
  Relationships](#ref-for-dfn-presentation-1 "§ 1.3.1 Info and Relationships")
- [§ 1.4.11 Non-text
  Contrast](#ref-for-dfn-presentation-2 "§ 1.4.11 Non-text Contrast")
- [§ 2.4.13 Focus
  Appearance](#ref-for-dfn-presentation-3 "§ 2.4.13 Focus Appearance")
- [§ 2.5.5 Target Size
  (Enhanced)](#ref-for-dfn-presentation-4 "§ 2.5.5 Target Size (Enhanced)")
- [§ 2.5.8 Target Size
  (Minimum)](#ref-for-dfn-presentation-5 "§ 2.5.8 Target Size (Minimum)")
- [§ 6. Glossary](#ref-for-dfn-presentation-6 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-primary-education .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: primary education level"}
[]{.caret}

::: {}
[Permalink](#dfn-primary-education){.self-link
aria-label="Permalink for definition: primary education level. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 6. Glossary](#ref-for-dfn-primary-education-1 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-processes .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: process"}
[]{.caret}

::: {}
[Permalink](#dfn-processes){.self-link
aria-label="Permalink for definition: process. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.4.5 Multiple
  Ways](#ref-for-dfn-processes-1 "§ 2.4.5 Multiple Ways")
- [§ 3.3.7 Redundant
  Entry](#ref-for-dfn-processes-2 "§ 3.3.7 Redundant Entry")
- [§ 3.3.8 Accessible Authentication
  (Minimum)](#ref-for-dfn-processes-3 "§ 3.3.8 Accessible Authentication (Minimum)")
- [§ 3.3.9 Accessible Authentication
  (Enhanced)](#ref-for-dfn-processes-4 "§ 3.3.9 Accessible Authentication (Enhanced)")
- [§ 5.2.3 Complete
  processes](#ref-for-dfn-processes-5 "§ 5.2.3 Complete processes")
- [§ 6. Glossary](#ref-for-dfn-processes-6 "§ 6. Glossary")
  [(2)](#ref-for-dfn-processes-7 "Reference 2")
  [(3)](#ref-for-dfn-processes-8 "Reference 3")
  [(4)](#ref-for-dfn-processes-9 "Reference 4")
::::

:::: {#dfn-panel-for-dfn-programmatically-determinable .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: programmatically determined"}
[]{.caret}

::: {}
[Permalink](#dfn-programmatically-determinable){.self-link
aria-label="Permalink for definition: programmatically determined. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.3.1 Info and
  Relationships](#ref-for-dfn-programmatically-determinable-1 "§ 1.3.1 Info and Relationships")
- [§ 1.3.2 Meaningful
  Sequence](#ref-for-dfn-programmatically-determinable-2 "§ 1.3.2 Meaningful Sequence")
- [§ 1.3.5 Identify Input
  Purpose](#ref-for-dfn-programmatically-determinable-3 "§ 1.3.5 Identify Input Purpose")
- [§ 1.3.6 Identify
  Purpose](#ref-for-dfn-programmatically-determinable-4 "§ 1.3.6 Identify Purpose")
- [§ 3.1.1 Language of
  Page](#ref-for-dfn-programmatically-determinable-5 "§ 3.1.1 Language of Page")
- [§ 3.1.2 Language of
  Parts](#ref-for-dfn-programmatically-determinable-6 "§ 3.1.2 Language of Parts")
- [§ 4.1.2 Name, Role,
  Value](#ref-for-dfn-programmatically-determinable-7 "§ 4.1.2 Name, Role, Value")
- [§ 4.1.3 Status
  Messages](#ref-for-dfn-programmatically-determinable-8 "§ 4.1.3 Status Messages")
- [§ 6.
  Glossary](#ref-for-dfn-programmatically-determinable-9 "§ 6. Glossary")
  [(2)](#ref-for-dfn-programmatically-determinable-10 "Reference 2")
  [(3)](#ref-for-dfn-programmatically-determinable-11 "Reference 3")
  [(4)](#ref-for-dfn-programmatically-determinable-12 "Reference 4")
  [(5)](#ref-for-dfn-programmatically-determinable-13 "Reference 5")
- [§ A. Change
  Log](#ref-for-dfn-programmatically-determinable-14 "§ A. Change Log")
::::

:::: {#dfn-panel-for-dfn-programmatically-determined-link-context .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: programmatically determined link context"}
[]{.caret}

::: {}
[Permalink](#dfn-programmatically-determined-link-context){.self-link
aria-label="Permalink for definition: programmatically determined link context. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.4.4 Link Purpose (In
  Context)](#ref-for-dfn-programmatically-determined-link-context-1 "§ 2.4.4 Link Purpose (In Context)")
::::

:::: {#dfn-panel-for-dfn-programmatically-set .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: programmatically set"}
[]{.caret}

::: {}
[Permalink](#dfn-programmatically-set){.self-link
aria-label="Permalink for definition: programmatically set. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 4.1.2 Name, Role,
  Value](#ref-for-dfn-programmatically-set-1 "§ 4.1.2 Name, Role, Value")
::::

:::: {#dfn-panel-for-dfn-pure-decoration .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: pure decoration"}
[]{.caret}

::: {}
[Permalink](#dfn-pure-decoration){.self-link
aria-label="Permalink for definition: pure decoration. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.1.1 Non-text
  Content](#ref-for-dfn-pure-decoration-1 "§ 1.1.1 Non-text Content")
- [§ 1.4.3 Contrast
  (Minimum)](#ref-for-dfn-pure-decoration-2 "§ 1.4.3 Contrast (Minimum)")
- [§ 1.4.6 Contrast
  (Enhanced)](#ref-for-dfn-pure-decoration-3 "§ 1.4.6 Contrast (Enhanced)")
- [§ 1.4.9 Images of Text (No
  Exception)](#ref-for-dfn-pure-decoration-4 "§ 1.4.9 Images of Text (No Exception)")
::::

:::: {#dfn-panel-for-dfn-real-time-events .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: real-time event"}
[]{.caret}

::: {}
[Permalink](#dfn-real-time-events){.self-link
aria-label="Permalink for definition: real-time event. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.2.1 Timing
  Adjustable](#ref-for-dfn-real-time-events-1 "§ 2.2.1 Timing Adjustable")
- [§ 2.2.3 No
  Timing](#ref-for-dfn-real-time-events-2 "§ 2.2.3 No Timing")
::::

:::: {#dfn-panel-for-dfn-regions .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: region"}
[]{.caret}

::: {}
[Permalink](#dfn-regions){.self-link
aria-label="Permalink for definition: region. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.3.6 Identify
  Purpose](#ref-for-dfn-regions-1 "§ 1.3.6 Identify Purpose")
::::

:::: {#dfn-panel-for-dfn-relationships .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: relationships"}
[]{.caret}

::: {}
[Permalink](#dfn-relationships){.self-link
aria-label="Permalink for definition: relationships. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.3.1 Info and
  Relationships](#ref-for-dfn-relationships-1 "§ 1.3.1 Info and Relationships")
- [§ 6. Glossary](#ref-for-dfn-relationships-2 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-relative-luminance .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: relative luminance"}
[]{.caret}

::: {}
[Permalink](#dfn-relative-luminance){.self-link
aria-label="Permalink for definition: relative luminance. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 6. Glossary](#ref-for-dfn-relative-luminance-1 "§ 6. Glossary")
  [(2)](#ref-for-dfn-relative-luminance-2 "Reference 2")
  [(3)](#ref-for-dfn-relative-luminance-3 "Reference 3")
  [(4)](#ref-for-dfn-relative-luminance-4 "Reference 4")
::::

:::: {#dfn-panel-for-dfn-relied-upon .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: relied upon"}
[]{.caret}

::: {}
[Permalink](#dfn-relied-upon){.self-link
aria-label="Permalink for definition: relied upon. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 5. Conformance](#ref-for-dfn-relied-upon-1 "§ 5. Conformance")
- [§ 5.2.4 Only Accessibility-Supported Ways of Using
  Technologies](#ref-for-dfn-relied-upon-2 "§ 5.2.4 Only Accessibility-Supported Ways of Using Technologies")
- [§ 5.2.5
  Non-Interference](#ref-for-dfn-relied-upon-3 "§ 5.2.5 Non-Interference")
- [§ 5.3.1 Required Components of a Conformance
  Claim](#ref-for-dfn-relied-upon-4 "§ 5.3.1 Required Components of a Conformance Claim")
- [§ 5.3.2 Optional Components of a Conformance
  Claim](#ref-for-dfn-relied-upon-5 "§ 5.3.2 Optional Components of a Conformance Claim")
  [(2)](#ref-for-dfn-relied-upon-6 "Reference 2")
- [§ 6. Glossary](#ref-for-dfn-relied-upon-7 "§ 6. Glossary")
  [(2)](#ref-for-dfn-relied-upon-8 "Reference 2")
::::

:::: {#dfn-panel-for-dfn-role .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: role"}
[]{.caret}

::: {}
[Permalink](#dfn-role){.self-link
aria-label="Permalink for definition: role. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 4.1.2 Name, Role,
  Value](#ref-for-dfn-role-1 "§ 4.1.2 Name, Role, Value")
- [§ 4.1.3 Status
  Messages](#ref-for-dfn-role-2 "§ 4.1.3 Status Messages")
::::

:::: {#dfn-panel-for-dfn-same-functionality .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: same functionality"}
[]{.caret}

::: {}
[Permalink](#dfn-same-functionality){.self-link
aria-label="Permalink for definition: same functionality. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 3.2.4 Consistent
  Identification](#ref-for-dfn-same-functionality-1 "§ 3.2.4 Consistent Identification")
::::

:::: {#dfn-panel-for-dfn-same-relative-order .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: same relative order"}
[]{.caret}

::: {}
[Permalink](#dfn-same-relative-order){.self-link
aria-label="Permalink for definition: same relative order. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 3.2.3 Consistent
  Navigation](#ref-for-dfn-same-relative-order-1 "§ 3.2.3 Consistent Navigation")
::::

:::: {#dfn-panel-for-dfn-satisfies .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: satisfies a success criterion"}
[]{.caret}

::: {}
[Permalink](#dfn-satisfies){.self-link
aria-label="Permalink for definition: satisfies a success criterion. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 5.2.1 Conformance
  Level](#ref-for-dfn-satisfies-1 "§ 5.2.1 Conformance Level")
::::

:::: {#dfn-panel-for-dfn-section .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: section"}
[]{.caret}

::: {}
[Permalink](#dfn-section){.self-link
aria-label="Permalink for definition: section. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.4.10 Section
  Headings](#ref-for-dfn-section-1 "§ 2.4.10 Section Headings")
- [§ 6. Glossary](#ref-for-dfn-section-2 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-set-of-web-pages .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: set of web pages"}
[]{.caret}

::: {}
[Permalink](#dfn-set-of-web-pages){.self-link
aria-label="Permalink for definition: set of web pages. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.4.5 Multiple
  Ways](#ref-for-dfn-set-of-web-pages-1 "§ 2.4.5 Multiple Ways")
- [§ 2.4.8 Location](#ref-for-dfn-set-of-web-pages-2 "§ 2.4.8 Location")
- [§ 3.2.3 Consistent
  Navigation](#ref-for-dfn-set-of-web-pages-3 "§ 3.2.3 Consistent Navigation")
- [§ 3.2.4 Consistent
  Identification](#ref-for-dfn-set-of-web-pages-4 "§ 3.2.4 Consistent Identification")
- [§ 3.2.6 Consistent
  Help](#ref-for-dfn-set-of-web-pages-5 "§ 3.2.6 Consistent Help")
::::

:::: {#dfn-panel-for-dfn-sign-language .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: sign language"}
[]{.caret}

::: {}
[Permalink](#dfn-sign-language){.self-link
aria-label="Permalink for definition: sign language. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 6. Glossary](#ref-for-dfn-sign-language-1 "§ 6. Glossary")
  [(2)](#ref-for-dfn-sign-language-2 "Reference 2")
::::

:::: {#dfn-panel-for-dfn-sign-language-interpretation .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: sign language interpretation"}
[]{.caret}

::: {}
[Permalink](#dfn-sign-language-interpretation){.self-link
aria-label="Permalink for definition: sign language interpretation. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.2.6 Sign Language
  (Prerecorded)](#ref-for-dfn-sign-language-interpretation-1 "§ 1.2.6 Sign Language (Prerecorded)")
::::

:::: {#dfn-panel-for-dfn-single-pointer .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: single pointer"}
[]{.caret}

::: {}
[Permalink](#dfn-single-pointer){.self-link
aria-label="Permalink for definition: single pointer. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.5.1 Pointer
  Gestures](#ref-for-dfn-single-pointer-1 "§ 2.5.1 Pointer Gestures")
- [§ 2.5.2 Pointer
  Cancellation](#ref-for-dfn-single-pointer-2 "§ 2.5.2 Pointer Cancellation")
- [§ 2.5.7 Dragging
  Movements](#ref-for-dfn-single-pointer-3 "§ 2.5.7 Dragging Movements")
- [§ A. Change Log](#ref-for-dfn-single-pointer-4 "§ A. Change Log")
::::

:::: {#dfn-panel-for-dfn-specific-sensory-experience .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: specific sensory experience"}
[]{.caret}

::: {}
[Permalink](#dfn-specific-sensory-experience){.self-link
aria-label="Permalink for definition: specific sensory experience. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.1.1 Non-text
  Content](#ref-for-dfn-specific-sensory-experience-1 "§ 1.1.1 Non-text Content")
::::

:::: {#dfn-panel-for-dfn-states .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: state"}
[]{.caret}

::: {}
[Permalink](#dfn-states){.self-link
aria-label="Permalink for definition: state. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.4.11 Non-text
  Contrast](#ref-for-dfn-states-1 "§ 1.4.11 Non-text Contrast")
- [§ 4.1.2 Name, Role,
  Value](#ref-for-dfn-states-2 "§ 4.1.2 Name, Role, Value")
- [§ 6. Glossary](#ref-for-dfn-states-3 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-status-messages .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: status message"}
[]{.caret}

::: {}
[Permalink](#dfn-status-messages){.self-link
aria-label="Permalink for definition: status message. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 4.1.3 Status
  Messages](#ref-for-dfn-status-messages-1 "§ 4.1.3 Status Messages")
::::

:::: {#dfn-panel-for-dfn-structure .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: structure"}
[]{.caret}

::: {}
[Permalink](#dfn-structure){.self-link
aria-label="Permalink for definition: structure. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.3.1 Info and
  Relationships](#ref-for-dfn-structure-1 "§ 1.3.1 Info and Relationships")
- [§ 6. Glossary](#ref-for-dfn-structure-2 "§ 6. Glossary")
- [§ A. Change Log](#ref-for-dfn-structure-3 "§ A. Change Log")
::::

:::: {#dfn-panel-for-dfn-style-properties .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: style property"}
[]{.caret}

::: {}
[Permalink](#dfn-style-properties){.self-link
aria-label="Permalink for definition: style property. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.4.12 Text
  Spacing](#ref-for-dfn-style-properties-1 "§ 1.4.12 Text Spacing")
::::

:::: {#dfn-panel-for-dfn-supplementary-content .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: supplemental content"}
[]{.caret}

::: {}
[Permalink](#dfn-supplementary-content){.self-link
aria-label="Permalink for definition: supplemental content. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 3.1.5 Reading
  Level](#ref-for-dfn-supplementary-content-1 "§ 3.1.5 Reading Level")
- [§ 6. Glossary](#ref-for-dfn-supplementary-content-2 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-synchronized-media .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: synchronized media"}
[]{.caret}

::: {}
[Permalink](#dfn-synchronized-media){.self-link
aria-label="Permalink for definition: synchronized media. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.2.2 Captions
  (Prerecorded)](#ref-for-dfn-synchronized-media-1 "§ 1.2.2 Captions (Prerecorded)")
- [§ 1.2.3 Audio Description or Media Alternative
  (Prerecorded)](#ref-for-dfn-synchronized-media-2 "§ 1.2.3 Audio Description or Media Alternative (Prerecorded)")
- [§ 1.2.4 Captions
  (Live)](#ref-for-dfn-synchronized-media-3 "§ 1.2.4 Captions (Live)")
- [§ 1.2.5 Audio Description
  (Prerecorded)](#ref-for-dfn-synchronized-media-4 "§ 1.2.5 Audio Description (Prerecorded)")
- [§ 1.2.6 Sign Language
  (Prerecorded)](#ref-for-dfn-synchronized-media-5 "§ 1.2.6 Sign Language (Prerecorded)")
- [§ 1.2.7 Extended Audio Description
  (Prerecorded)](#ref-for-dfn-synchronized-media-6 "§ 1.2.7 Extended Audio Description (Prerecorded)")
- [§ 1.2.8 Media Alternative
  (Prerecorded)](#ref-for-dfn-synchronized-media-7 "§ 1.2.8 Media Alternative (Prerecorded)")
- [§ 2.2.3 No
  Timing](#ref-for-dfn-synchronized-media-8 "§ 2.2.3 No Timing")
::::

:::: {#dfn-panel-for-dfn-targets .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: target"}
[]{.caret}

::: {}
[Permalink](#dfn-targets){.self-link
aria-label="Permalink for definition: target. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.5.5 Target Size
  (Enhanced)](#ref-for-dfn-targets-1 "§ 2.5.5 Target Size (Enhanced)")
- [§ 2.5.8 Target Size
  (Minimum)](#ref-for-dfn-targets-2 "§ 2.5.8 Target Size (Minimum)")
::::

:::: {#dfn-panel-for-dfn-technologies .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: technology"}
[]{.caret}

::: {}
[Permalink](#dfn-technologies){.self-link
aria-label="Permalink for definition: technology. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.4.13 Focus
  Appearance](#ref-for-dfn-technologies-1 "§ 2.4.13 Focus Appearance")
- [§ 5.2.4 Only Accessibility-Supported Ways of Using
  Technologies](#ref-for-dfn-technologies-2 "§ 5.2.4 Only Accessibility-Supported Ways of Using Technologies")
- [§ 5.2.5
  Non-Interference](#ref-for-dfn-technologies-3 "§ 5.2.5 Non-Interference")
- [§ 5.3.1 Required Components of a Conformance
  Claim](#ref-for-dfn-technologies-4 "§ 5.3.1 Required Components of a Conformance Claim")
- [§ 6. Glossary](#ref-for-dfn-technologies-5 "§ 6. Glossary")
  [(2)](#ref-for-dfn-technologies-6 "Reference 2")
  [(3)](#ref-for-dfn-technologies-7 "Reference 3")
::::

:::: {#dfn-panel-for-dfn-text .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: text"}
[]{.caret}

::: {}
[Permalink](#dfn-text){.self-link
aria-label="Permalink for definition: text. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.1.1 Non-text
  Content](#ref-for-dfn-text-1 "§ 1.1.1 Non-text Content")
- [§ 1.4.3 Contrast
  (Minimum)](#ref-for-dfn-text-2 "§ 1.4.3 Contrast (Minimum)")
- [§ 1.4.4 Resize Text](#ref-for-dfn-text-3 "§ 1.4.4 Resize Text")
- [§ 1.4.5 Images of Text](#ref-for-dfn-text-4 "§ 1.4.5 Images of Text")
- [§ 1.4.6 Contrast
  (Enhanced)](#ref-for-dfn-text-5 "§ 1.4.6 Contrast (Enhanced)")
- [§ 1.4.9 Images of Text (No
  Exception)](#ref-for-dfn-text-6 "§ 1.4.9 Images of Text (No Exception)")
- [§ 1.4.12 Text Spacing](#ref-for-dfn-text-7 "§ 1.4.12 Text Spacing")
- [§ 2.5.3 Label in Name](#ref-for-dfn-text-8 "§ 2.5.3 Label in Name")
- [§ 3.1.2 Language of
  Parts](#ref-for-dfn-text-9 "§ 3.1.2 Language of Parts")
- [§ 6. Glossary](#ref-for-dfn-text-10 "§ 6. Glossary")
  [(2)](#ref-for-dfn-text-11 "Reference 2")
::::

:::: {#dfn-panel-for-dfn-text-alternative .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: text alternative"}
[]{.caret}

::: {}
[Permalink](#dfn-text-alternative){.self-link
aria-label="Permalink for definition: text alternative. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.1.1 Non-text
  Content](#ref-for-dfn-text-alternative-1 "§ 1.1.1 Non-text Content")
- [§ 6. Glossary](#ref-for-dfn-text-alternative-2 "§ 6. Glossary")
  [(2)](#ref-for-dfn-text-alternative-3 "Reference 2")
::::

:::: {#dfn-panel-for-dfn-up-event .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: up-event"}
[]{.caret}

::: {}
[Permalink](#dfn-up-event){.self-link
aria-label="Permalink for definition: up-event. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.5.2 Pointer
  Cancellation](#ref-for-dfn-up-event-1 "§ 2.5.2 Pointer Cancellation")
- [§ 6. Glossary](#ref-for-dfn-up-event-2 "§ 6. Glossary")
::::

:::: {#dfn-panel-for-dfn-used-in-an-unusual-or-restricted-way .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: used in an unusual or restricted way"}
[]{.caret}

::: {}
[Permalink](#dfn-used-in-an-unusual-or-restricted-way){.self-link
aria-label="Permalink for definition: used in an unusual or restricted way. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 3.1.3 Unusual
  Words](#ref-for-dfn-used-in-an-unusual-or-restricted-way-1 "§ 3.1.3 Unusual Words")
- [§ A. Change
  Log](#ref-for-dfn-used-in-an-unusual-or-restricted-way-2 "§ A. Change Log")
::::

:::: {#dfn-panel-for-dfn-user-agents .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: user agent"}
[]{.caret}

::: {}
[Permalink](#dfn-user-agents){.self-link
aria-label="Permalink for definition: user agent. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.4.11 Non-text
  Contrast](#ref-for-dfn-user-agents-1 "§ 1.4.11 Non-text Contrast")
- [§ 1.4.13 Content on Hover or
  Focus](#ref-for-dfn-user-agents-2 "§ 1.4.13 Content on Hover or Focus")
- [§ 2.4.13 Focus
  Appearance](#ref-for-dfn-user-agents-3 "§ 2.4.13 Focus Appearance")
- [§ 2.5.5 Target Size
  (Enhanced)](#ref-for-dfn-user-agents-4 "§ 2.5.5 Target Size (Enhanced)")
- [§ 2.5.7 Dragging
  Movements](#ref-for-dfn-user-agents-5 "§ 2.5.7 Dragging Movements")
- [§ 2.5.8 Target Size
  (Minimum)](#ref-for-dfn-user-agents-6 "§ 2.5.8 Target Size (Minimum)")
- [§ 4.1.2 Name, Role,
  Value](#ref-for-dfn-user-agents-7 "§ 4.1.2 Name, Role, Value")
- [§ 6. Glossary](#ref-for-dfn-user-agents-8 "§ 6. Glossary")
  [(2)](#ref-for-dfn-user-agents-9 "Reference 2")
  [(3)](#ref-for-dfn-user-agents-10 "Reference 3")
  [(4)](#ref-for-dfn-user-agents-11 "Reference 4")
  [(5)](#ref-for-dfn-user-agents-12 "Reference 5")
  [(6)](#ref-for-dfn-user-agents-13 "Reference 6")
  [(7)](#ref-for-dfn-user-agents-14 "Reference 7")
  [(8)](#ref-for-dfn-user-agents-15 "Reference 8")
  [(9)](#ref-for-dfn-user-agents-16 "Reference 9")
  [(10)](#ref-for-dfn-user-agents-17 "Reference 10")
::::

:::: {#dfn-panel-for-dfn-user-controllable .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: user-controllable"}
[]{.caret}

::: {}
[Permalink](#dfn-user-controllable){.self-link
aria-label="Permalink for definition: user-controllable. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 3.3.4 Error Prevention (Legal, Financial,
  Data)](#ref-for-dfn-user-controllable-1 "§ 3.3.4 Error Prevention (Legal, Financial, Data)")
::::

:::: {#dfn-panel-for-dfn-user-interface-components .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: user interface component"}
[]{.caret}

::: {}
[Permalink](#dfn-user-interface-components){.self-link
aria-label="Permalink for definition: user interface component. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.3.6 Identify
  Purpose](#ref-for-dfn-user-interface-components-1 "§ 1.3.6 Identify Purpose")
- [§ 1.4.3 Contrast
  (Minimum)](#ref-for-dfn-user-interface-components-2 "§ 1.4.3 Contrast (Minimum)")
- [§ 1.4.6 Contrast
  (Enhanced)](#ref-for-dfn-user-interface-components-3 "§ 1.4.6 Contrast (Enhanced)")
- [§ 1.4.11 Non-text
  Contrast](#ref-for-dfn-user-interface-components-4 "§ 1.4.11 Non-text Contrast")
- [§ 2.1.4 Character Key
  Shortcuts](#ref-for-dfn-user-interface-components-5 "§ 2.1.4 Character Key Shortcuts")
- [§ 2.4.10 Section
  Headings](#ref-for-dfn-user-interface-components-6 "§ 2.4.10 Section Headings")
- [§ 2.4.11 Focus Not Obscured
  (Minimum)](#ref-for-dfn-user-interface-components-7 "§ 2.4.11 Focus Not Obscured (Minimum)")
- [§ 2.4.12 Focus Not Obscured
  (Enhanced)](#ref-for-dfn-user-interface-components-8 "§ 2.4.12 Focus Not Obscured (Enhanced)")
- [§ 2.5.3 Label in
  Name](#ref-for-dfn-user-interface-components-9 "§ 2.5.3 Label in Name")
- [§ 2.5.4 Motion
  Actuation](#ref-for-dfn-user-interface-components-10 "§ 2.5.4 Motion Actuation")
- [§ 3.2.1 On
  Focus](#ref-for-dfn-user-interface-components-11 "§ 3.2.1 On Focus")
- [§ 3.2.2 On
  Input](#ref-for-dfn-user-interface-components-12 "§ 3.2.2 On Input")
- [§ 4.1.2 Name, Role,
  Value](#ref-for-dfn-user-interface-components-13 "§ 4.1.2 Name, Role, Value")
- [§ 6.
  Glossary](#ref-for-dfn-user-interface-components-14 "§ 6. Glossary")
  [(2)](#ref-for-dfn-user-interface-components-15 "Reference 2")
  [(3)](#ref-for-dfn-user-interface-components-16 "Reference 3")
- [§ 7. Input Purposes for User Interface
  Components](#ref-for-dfn-user-interface-components-17 "§ 7. Input Purposes for User Interface Components")
::::

:::: {#dfn-panel-for-dfn-user-inactivity .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: user inactivity"}
[]{.caret}

::: {}
[Permalink](#dfn-user-inactivity){.self-link
aria-label="Permalink for definition: user inactivity. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.2.6 Timeouts](#ref-for-dfn-user-inactivity-1 "§ 2.2.6 Timeouts")
::::

:::: {#dfn-panel-for-dfn-video .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: video"}
[]{.caret}

::: {}
[Permalink](#dfn-video){.self-link
aria-label="Permalink for definition: video. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.2.3 Audio Description or Media Alternative
  (Prerecorded)](#ref-for-dfn-video-1 "§ 1.2.3 Audio Description or Media Alternative (Prerecorded)")
- [§ 1.2.5 Audio Description
  (Prerecorded)](#ref-for-dfn-video-2 "§ 1.2.5 Audio Description (Prerecorded)")
- [§ 1.2.7 Extended Audio Description
  (Prerecorded)](#ref-for-dfn-video-3 "§ 1.2.7 Extended Audio Description (Prerecorded)")
- [§ 6. Glossary](#ref-for-dfn-video-4 "§ 6. Glossary")
  [(2)](#ref-for-dfn-video-5 "Reference 2")
  [(3)](#ref-for-dfn-video-6 "Reference 3")
  [(4)](#ref-for-dfn-video-7 "Reference 4")
  [(5)](#ref-for-dfn-video-8 "Reference 5")
  [(6)](#ref-for-dfn-video-9 "Reference 6")
  [(7)](#ref-for-dfn-video-10 "Reference 7")
  [(8)](#ref-for-dfn-video-11 "Reference 8")
::::

:::: {#dfn-panel-for-dfn-video-only .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: video-only"}
[]{.caret}

::: {}
[Permalink](#dfn-video-only){.self-link
aria-label="Permalink for definition: video-only. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.2.1 Audio-only and Video-only
  (Prerecorded)](#ref-for-dfn-video-only-1 "§ 1.2.1 Audio-only and Video-only (Prerecorded)")
- [§ 1.2.8 Media Alternative
  (Prerecorded)](#ref-for-dfn-video-only-2 "§ 1.2.8 Media Alternative (Prerecorded)")
::::

:::: {#dfn-panel-for-dfn-viewport .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: viewport"}
[]{.caret}

::: {}
[Permalink](#dfn-viewport){.self-link
aria-label="Permalink for definition: viewport. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.4.10 Reflow](#ref-for-dfn-viewport-1 "§ 1.4.10 Reflow")
- [§ 6. Glossary](#ref-for-dfn-viewport-2 "§ 6. Glossary")
  [(2)](#ref-for-dfn-viewport-3 "Reference 2")
::::

:::: {#dfn-panel-for-dfn-visually-customized .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: visually customized"}
[]{.caret}

::: {}
[Permalink](#dfn-visually-customized){.self-link
aria-label="Permalink for definition: visually customized. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 1.4.5 Images of
  Text](#ref-for-dfn-visually-customized-1 "§ 1.4.5 Images of Text")
::::

:::: {#dfn-panel-for-dfn-web-page-s .dfn-panel hidden="" role="dialog" aria-modal="true" aria-label="Links in this document to definition: web page"}
[]{.caret}

::: {}
[Permalink](#dfn-web-page-s){.self-link
aria-label="Permalink for definition: web page. Activate to close this dialog."}
:::

**Referenced in:**

- [§ 2.3.1 Three Flashes or Below
  Threshold](#ref-for-dfn-web-page-s-1 "§ 2.3.1 Three Flashes or Below Threshold")
- [§ 2.3.2 Three
  Flashes](#ref-for-dfn-web-page-s-2 "§ 2.3.2 Three Flashes")
- [§ 2.4.1 Bypass
  Blocks](#ref-for-dfn-web-page-s-3 "§ 2.4.1 Bypass Blocks")
- [§ 2.4.2 Page Titled](#ref-for-dfn-web-page-s-4 "§ 2.4.2 Page Titled")
- [§ 2.4.3 Focus Order](#ref-for-dfn-web-page-s-5 "§ 2.4.3 Focus Order")
- [§ 2.4.5 Multiple
  Ways](#ref-for-dfn-web-page-s-6 "§ 2.4.5 Multiple Ways")
- [§ 3.1.1 Language of
  Page](#ref-for-dfn-web-page-s-7 "§ 3.1.1 Language of Page")
- [§ 3.2.3 Consistent
  Navigation](#ref-for-dfn-web-page-s-8 "§ 3.2.3 Consistent Navigation")
- [§ 3.2.6 Consistent
  Help](#ref-for-dfn-web-page-s-9 "§ 3.2.6 Consistent Help")
- [§ 3.3.4 Error Prevention (Legal, Financial,
  Data)](#ref-for-dfn-web-page-s-10 "§ 3.3.4 Error Prevention (Legal, Financial, Data)")
- [§ 3.3.6 Error Prevention
  (All)](#ref-for-dfn-web-page-s-11 "§ 3.3.6 Error Prevention (All)")
- [§ 5.2.1 Conformance
  Level](#ref-for-dfn-web-page-s-12 "§ 5.2.1 Conformance Level")
- [§ 5.2.2 Full pages](#ref-for-dfn-web-page-s-13 "§ 5.2.2 Full pages")
- [§ 5.2.3 Complete
  processes](#ref-for-dfn-web-page-s-14 "§ 5.2.3 Complete processes")
- [§ 5.2.5
  Non-Interference](#ref-for-dfn-web-page-s-15 "§ 5.2.5 Non-Interference")
- [§ 5.3 Conformance Claims
  (Optional)](#ref-for-dfn-web-page-s-16 "§ 5.3 Conformance Claims (Optional)")
- [§ 6. Glossary](#ref-for-dfn-web-page-s-17 "§ 6. Glossary")
  [(2)](#ref-for-dfn-web-page-s-18 "Reference 2")
  [(3)](#ref-for-dfn-web-page-s-19 "Reference 3")
  [(4)](#ref-for-dfn-web-page-s-20 "Reference 4")
  [(5)](#ref-for-dfn-web-page-s-21 "Reference 5")
  [(6)](#ref-for-dfn-web-page-s-22 "Reference 6")
::::
