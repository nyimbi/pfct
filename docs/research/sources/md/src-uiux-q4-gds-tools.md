We recently conducted an audit of automated accessibility testing tools. We built a website full of accessibility failures to test them on. We've published our findings here.

In this blog post we talk about what we did and what we discovered.

## The pros and cons of automated tools

Automated accessibility testing tools can be used to identify accessibility issues on websites. As the name suggests, they are automated tools that can be run on websites and can identify a number of issues.

There are several available, such as Wave and Tenon. Many of them are free and can be accessed online.

Automated tools can be a useful and cheap way of helping you make a service more accessible. They are quick to run and provide immediate feedback. They can be run across lots of pages. Some can be integrated into the build process, so they can identify issues almost as soon as they are created.

But while it can certainly be helpful to run an automated testing tool on a service, it’s important that teams don’t rely on them too heavily. No tool will be able to pick up every accessibility barrier on a website. So just because a tool hasn’t picked up any accessibility issues on a website, doesn’t mean those issues don’t exist.

And even if they do detect a barrier, sometimes the results they give will be inconclusive or require further investigation. Or even just wrong.

A good analogy is to think of a testing tool as like using a spellchecker. It can certainly help you pick up issues, but it should never be used in isolation. To be most useful, automated tools should be combined with manual inspection and user research.

To help people understand the usefulness – and the limitations – of automated tools, and to help people pick a suitable tool, we carried out an audit of some of the most common tools available.

## Choosing the tools to test with

We chose 10 automated testing tools for our audit. We wanted to test the tools that are most commonly used by developers and quality assurance testers. And we wanted to test a large enough number of tools that we would get a variety of results.

We picked all the free tools we were aware of. We also sought suggestions through the cross-government Accessibility Google Group. Here are the tools we tested:

- Tenon
- Wave
- HTML Codesniffer
- aXe
- AChecker
- Sort Site
- Google Accessibility Developer Tools
- The European Internet Inclusion Initiative’s page checker
- Asqatasun
- Nu HTML Checker (this is an HTML validator – we were interested in seeing what accessibility issues it might pick up)

All of these tools are free to use, apart from Sort Site, which has a free trial. Tenon and Wave also have paid versions if you don’t want to run them in your browser.

## Testing on the world’s least accessible web page

Once we had decided which tools to work with, we needed a web page to test them on.

We needed a page that was riddled with accessibility problems. One that broke all the accessibility rules. One that featured all kinds of accessibility barriers.

So we built one.

I worked with Alistair and Richard, my colleagues on the GDS Accessibility team, to create a web-page full of accessibility failures. We refer to it as the world’s least accessible web page.

We filled it with accessibility barriers. At the moment it contains a total of 143 failures grouped into 19 categories.

The failures include things like images without alt attributes, or with the wrong alt attributes, and blank link text. We also put in a number of things that we thought testing tools probably wouldn’t be able to detect, but are also accessibility issues. Things like flashing content that didn’t carry a warning, or plain language not being used in content.

We knew there was no way we could put in every potential accessibility barrier, but we wanted to have enough on the page so that we could adequately test how useful the tools were.

We then ran the tools against the page, to find out how many of the failures they would pick up and how many they would miss.

You can see our findings in detail here. Here are the main things we discovered:

## Lots of the barriers weren’t found by any of the tools

We found that a large proportion of the barriers we created weren’t picked up by any of the 10 tools we tested – 29% in fact.

Of the 143 barriers we created, a total of 42 were missed by all of the tools we tested. The ones that were missed included barriers such as italics used on long sections of text, tables with empty cells and links identified by colour alone.

Even when barriers were found, the error reporting process wasn’t always clear-cut. Sometimes the tools would show a warning or call for manual inspection, without explicitly saying there was an error.

## There is a huge range in the effectiveness of the tools

We also found that some of the tools picked up more errors than others.

If we only count error messages and warnings, then Tenon picked up the most barriers – it found 37% of them. If we also count manual inspection prompts, then Asqatasun was the most effective – it found 41% of the barriers.

At the other end of the range, Google Developer Tools, which is quite a popular tool, only picked up 17% of the barriers.

We found that using tools in combination could help you pick up more barriers, but doing this can be harder and less cost-effective for teams.

## The effectiveness of the tools is just one of the things teams need to consider

We found a big range in terms of the effectiveness of the tools. But, as well as effectiveness, we also know that there are other considerations teams will take into account when deciding whether or not to use a tool, and which tool to use.

We know that the tools have to be easy to set up and run. And the results they give have to be clear and easy to act on. As well as being used by developers they may be used by non-technical people in teams.

There are other technical considerations to take into account too. For example, some tools might not work on password-protected pages. And some might not test on mobile pages.

As part of our work, we gathered contextual information about the tools to help teams make a decision on which ones suited them best.

## How best to use automated tools

Our opinion of automated testing tools is the same after the audit as it was before. We think they are very useful and should definitely be used by teams to pick up issues. But also that they cannot be relied on, by themselves, to check the accessibility of a website. They are most effective when combined with manual testing.

Our research backs this up. While the tools picked up the majority of the accessibility barriers we created – 71% – there was a large minority that would only have been picked up by manual checking.

For the most effective accessibility testing, we advise teams to combine automated tool testing with manual checking, an accessibility audit and user testing.

We hope that our result pages will help teams pick a tool that best meets their needs. And will also encourage tool creators to better document what the tools can and can't do.

*Follow Mehmet on Twitter and don't forget to sign up for email alerts.*

## 17 comments

Comment by lucy greco posted on

is your test page one we can use to help in picking a tool or tools can you share the link

Comment by Caesar Wong posted on

The 71% figure is surprisingly large, given conventional thinking that the majority of WCAG 2.0 success critieria can't be tested automatically because it requires human evaluation and judgement.

I too, would be curious to see the "world's least-accessible webpage" and see what it includes - maybe if it could be open-sourced so that it can be improved upon, to make a benchmark test of sorts by which we can compare all automated accessibility tools? That would be ace.

Comment by Caesar Wong posted on

Ah my bad. It already is open sourced here:

https://alphagov.github.io/accessibility-tool-audit/test-cases.html

Comment by Jules posted on

Could you also add a column with false negatives? Some tools also show errors where they shouldn't.

Comment by Sambhavi and Pina D'intino posted on

Great work! Your examples are a useful resource for learning accessible coding. Are you planning on doing a similar study with paid automatic

test tools such as Deque's, SSB Bart, Paciello, MS Inspector, etc.?

Comment by Anika Henke posted on

We've been asked this a few times. That's why we've updated our repository to specify:

"We currently only accept tools which are either free or free to try and which are not based on any tool we have already covered. When it's a paid for tool, it should have a pricing option which is affordable by a small team. It must have a web presence with all important information."

Comment by Jon Gunderson posted on

Other open source (free) web accessibility evaluation tools are:

AInspector Sidebar 1.0

https://addons.mozilla.org/en-US/firefox/addon/ainspector-sidebar/

Functional Accessibility Evaluator 2.0

http://fae.disability.illinois.edu

I would be interested in how they compare to the other tools on your test pages.

Comment by Anika Henke posted on

We've tested everything in FAE/AInspector and updated the results on 19 December last year. It finds 28% of all barriers, which means it is in an okay medium position.

Comment by Wilco Fiers posted on

I love how this article has brought attention to the strength of accessibility test tools (ATTs). There are however a few points that I think are worth adding to this discussion.

- There are some major limitations to an approach like this, where a completely unrealistic page is taken and tested for accessibility violations. This isn't the sort of page ATTs are designed to test, so results will skewed because of it. The only real test that I know of for ATTs is to test it on with the technologies you wish to validate. There is a big difference when you are testing a PHP templated HTML 4 site, as compared to an Angular 2 with HTML 5 site. These are the sorts of differences that can significantly change how well an ATT works in any particular situation.

- This article briefly touches on the idea of false positives, where tools indicate violations that end up not being true violations. Some tools do this a lot more then others. This depends greatly on who is using them. Tools build for automated testing should steer far away from false positives, which will naturally reduce their overall failure count. But tools developed for accessibility experts who can easily spot false positives and reject them, can allow for more false positives. There is a trade off to be made here. The fewer false positives a tool allows, the more false negatives it will get (i.e. violations it will overlook).

- For any user interested in this sort of thing. The W3C currently has a taskforce dedicated to harmonising and building standards around how accessibility testing is to be done. The Accessibility Conformance Testing Taskforce (which I am co-facilitator of), is looking to make accessibility testing more transparent and develop a common set of rules that can be implemented by any ATT or QA team. You can learn more about this work here: https://www.w3.org/WAI/GL/task-forces/conformance-testing/

Comment by Anika Henke posted on

When you say "There are some major limitations to an approach like this, where a completely unrealistic page is taken and tested for accessibility violations", on the one hand you are right. Whole complex pages make more realistic test cases.

But on the other hand having a page with one specific issue is easier and more reliable to test for. When examples are as isolated as possible, you can get more granular results which you can then compare against each other. That is not easily possible with more complex pages.

The main issue I see with our current approach is that most pages are lacking context. That can lead to some tools behaving differently to what you would expect.

I wonder if the ideal example page to be tested should be a page with proper content and structure that is 100% accessible apart from the specific snippet we want to test for.

Comment by Bryn Anderson posted on

At Siteimprove we have developed a free Chrome Extension that we would love to get your feedback on https://chrome.google.com/webstore/detail/siteimprove-accessibility/efcfolpjihicnikpmhnmphjhhpiclljc

False positives are a massive challenge for ATTs and companies like Siteimprove that provide them. In this regard until full automation can be achieved technically, a key responsibility for vendors is to provide a level of understanding and the resources in order to spot and bridge the gap between automated and manual testing.

Some things are clear cut and can be automated - so why not automate them.

For the rest, their are tips, tricks and elbow grease 🙂

Comment by Anika Henke posted on

We've tested everything in the Siteimprove Chrome extension and updated the results on 13 December last year. It finds 29% of all barriers, which means it is currently sharing the same 5th spot as aXe (which was tested before aXe 3.0 came out).

Comment by Cezary Tomczyk posted on

I have been working on https://www.aslint.org/ and based on that I can only write that writing automated tests is difficult and sometimes even not possible. The world seen from the code perspective is not the same as from our eyes.

Also, as I can see the same rule is tested in a very different ways by every tool. Sometimes the test is very general, sometimes the test is digging a bit more into details. That's why the results are a bit different from every tool.

There is an interesting group https://auto-wcag.github.io/auto-wcag/pages/rules.html that collects WCAG points and trying to describe tests step by step from the code testing perspective. I think this is something that it's worth to work on to find the most optimised way to test a particular scenario.

Comment by Anika Henke posted on

Because the tools are so very different, it can sometimes be really difficult to interpret the results in a comparable way. Having some kind of framework around WCAG fails (that tools then adhere to) would help a lot with that. The one you and Wilco linked to looks promising.

By the way, ASLint was the 13th and last tool we've added so far. The results were added on 13 February. It finds 28% of all barriers, which means it is in the same medium position as FAE.

Comment by Joy posted on

Just wondering if you tested any applications that run a reports on websites to determine PDF errors and make suggestions on remediating them?

Comment by Steve Green posted on

I like the principle of having access to a page that can be used to compare the performance of different tools, but a lot of tests are missing from it at the moment. In particular, most of the serious non-compliances we encounter relate to JavaScript replacements for native form controls, and the page does not contain any examples of these.

Complex components such as date pickers, tabbed interfaces, carousels etc. are another major source of non-compliances but there are no examples of those either.

These are all issues that tools handle poorly, which is why the results are so much better than our experience would suggest. I fear that those figures may give some people an unjustified level of confidence in the tools they are using.

Comment by Chris Houston posted on

I have used the following tool for HTML & automated accessibility testing, I would be interested to see how it ranks in your test. It's been around for a long time, there is a free version and the paid for license is very reasonable.

https://www.totalvalidator.com

( I have no link to the above company, I just use their product. )
