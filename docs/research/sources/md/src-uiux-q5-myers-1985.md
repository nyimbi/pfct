C H I

' 8 5

P R O C E E D I N G S

APRIL

1985

The Importance of P e r c e n t - D o n e P r o g r e s s I n d i c a t o r s for Computer-Human

Interfaces

Brad A. M y e r s Department of Computer Science University of Toronto Toronto, Ontario, M5S 1A4 Canada

I. Introduction.

ABSTRACT

Unfortunately, there will always be computer programs that cannot be executed instantaneously (fast enough so the user does not notice a delay). Examples of slow processes include compilers, text formatters, file loading from floppy diskettes or other slow devices, file transfers to remote machines or printers, and data base processing. Even with supposedly interactive computer systems that may have "easy-to-use" interfaces with menus, icons or whatever, the user will still be faced with periods when the computer has not finished processing a request. Percent-done progress indicators are a technique for graphically showing how much of a long task has been completed. They operate like the giant thermometers in charity drives and "fill up" from empty to full as progress is made (see Figure 1). Progress indicators give the user enough information at a quick glance to estimate how much of the task has been completed and when the task will be finished. Many systems currently present a "busy" picture, such as an hour-glass, clock, or Buddha (for "patience'), to show that computation is in progress, but since this is static, it does not indicate how swiftly the program is progressing towards completion or whether the program has crashed or not. Some systems, such as UNIX* and Accent" (Rashid, 1981), support multi-processing, which means that the computer can be performing more than one task at the same time. When multi-processing is coupled with a window management system, such as on the BLIT (Pike, 1983) or PERQ* (Myers, 1984) then the user is encouraged to multi-process, i.e. run more than one task at a time. For example, the user might be editing one file while having the system compile another file in the background. Progress indicators can be used in this case to show the progress of each process and thereby keep the user informed about the state of the entire environment.

A "percent-done progress indicator" is a graphical technique which allows the user to monitor the progress through the processing of a task. Progress indicators can be displayed on almost all types of output devices, and can be used with many different kinds of programs. Practical experience and formal experiments show that progress indicators are an important and useful userinterface tool, and that they enhance the attractiveness and effectiveness of programs that incorporate them. This paper discusses why progress indicators are important. It includes the results of a formal experiment with progress indicators. One part of the experiment demonstrates that people prefer to have progress indicators. A n o t h e r part attempted to replicate earlier findings to show that people prefer constant to variable response time in general, and then to show that this effect is reversed with progress indicators, but the results were not statistically significant. In fact, no significant preference for constant response time was shown, contrary to previously published results. CR Categories and Subject Descriptors: D.2.2 [Software]: Tools and Techniques-User interfaces; 1.3.6 [Computer Graphics]: Methodologies and Techniques-

Interaction Techniques, Ergonomics. General Terms: Experimentation, Human Factors.

Additional Key Words and Phrases: Progress Indicators, Window Managers, User Interfaces.

Permission to copy without fee all or part of this material is granted provided that the copies are not made or distributed for direct commercial advantage, the ACM copyright notice and the title of the publication and its date appear, and notice is given that copying is by permission of the Association for Computing Machinery. To copy otherwise, or to republish, requires a fee and/or specificpermission.

©

1985 A C M 0 - 8 9 7 9 1 - 1 4 9 - 0 / 8 5 / 0 0 4 / O 0 1 1

*UNIX is a trademark of AT&T Bell Laboratories. Accent is a trademark of Carnegie-Mellon University. PERQ is a trademark of PERQ Systems Corporation.

$00.75

11

C H I

' 85

PROCEEDINGS

APRIL

1985

,.oo% Figure 3.

;o%

A window from Sapphire showing a graphical progress indicator in the title line, and a textual progress indicator using characters.

o% Figure 1. Percent-done thermometer that indicates approximately 70% complete. Figure 4. Two other styles of progress display. The hand on the "clock" face moves clockwise to completion, and the "sand" in the hourglass moves from the top to the bottom. hands moving (Figure 4). There should clearly be a centralized routine to display the actual pictures so progress for all programs is uniform. In addition, there may be auxiliary routines; for example, one might take a file variable (as in UNIX o r P A S C A L ) and show progress for the percent of the file read. No matter how progress indicators are displayed, programs will need to be able to calculate percentage information for the indicators. This will clearly be easiest with algorithms that linearly process their input and are then completed. Luckily, a fairly large number of operations fall into this class. Examples include file transfers, program loading, compilation, text processing, etc. These account for a large proportion of the long programs run on many systems. Unfortunately, all of these may also have non-linear parts. F o r example, a program to be compiled may refer to other programs (such as files that are "imported" or "included") which must also be processed. Also, the "piping" mechanism in UNIX makes it difficult to tell how long the input will be since it may come from another program. This problem might be handled by insuring that all programs in the pipeline are processing their input at approximately the same rate and basing progress on the original data producer (either a file or a program creating the data). In programs that run multiple passes through data, the progress indicator can be divided into sections for each pass. Since progress is just an approximation anyway, programs may be able to estimate how long they will run based on heuristics or past experience. In addition, if a system supports a hierarchy of programs, for example through command files or scripts, it may be useful to present multiple progress indicators for the same process. For example, the Sapphire window manager (Myers, 1984) has two progress indicators in its icons, one for the current program' and another for the entire task (Figure 2).

Figure 2. Two icons from the Sapphire window manager (Myers, 1984), with two progress indicators in each. The first icon shows 25% and 50% complete. The second shows eight pieces of window and process state information including the progress indicators at 75% and 99% complete. A typical implementation of progress indicators will require that the application programs update them explicitly. This means that if the program crashes, the progress indicator will cease to be updated. Thus, progress indicators also tell the user if a program is still running. Progress indicators are usually presented graphically rather than shown as a numerical percentage. This has a number of advantages: first, users can more quickly and easily assimilate a graphical display than a textual one (Myers, 1983) when an accurate value is not required. Second, the graphical display implies that only an approximate estimate of the time is available, since exact times can only rarely be determined. Finally, the graphical picture can be displayed in a small space (as in Figure 2) without interfering with other displays on the screen. 2. Implementing Progress Indicators. Progress indicators can be displayed in a wide variety of formats depending on the display device used, but in every case, there must be some indication of the percent of the entire task that has been completed. F o r example, on a character terminal, a progress indicator might appear as a series of asterisks along the bottom of the screen, with completion signified by the asterisks reaching the right margin (Figure 3). On a bit-map display, such as those found on personal workstations, progress indicators can be shown as a growing bar (Figure 3), an hour glass filling up, or a clock face with the

12

C H I

' 8 5

P R O C E E D I N G S

APRIL

1985

if the average time is shorter for the variable case. A third hypothesis for this experiment was that this effect could be reversed by having progress indicators.

Figure 5. The "busy bee" moves randomly around the screen to show that the system is processing (PERQ, 1983).

3.2. Method. A simplified computerized transportation management system was prepared for this experiment which performed simple pattern matching on a data base containing about 100 travel entries. The task was similar to the Miller (1977) experiment. Subjects first read an instruction sheet explaining the task and the commands available, and then they answered eight questions (see Appendix A ) using the computerized system, which required about 14 queries to the data base. The questions were on a piece of paper and the answers were written onto a separate answer sheet. The computerized system ran on a P E R O personal workstation (Rosen, 1980) and was designed to be easy to use. To make a query, the subjects filled out the form on the screen (Figure 7), and then hit a key to have the system match it against the data base. Before the results were printed, however, there was a delay that was either a constant 10 seconds, or randomly varied with a uniform distribution from 1 to 17 seconds with an empirical mean of 8.601 seconds. During this delay, a progress indicator may have been shown. A f t e r completing all of the queries, the subjects filled out a questionnaire to gauge their feelings about the system. This featured a "semantic differential" scale that attempted to measure the subject's attitude towards the system. There were 10 items with a range of 1 (negative) to 9 (positive); for example: "Anxious...Relaxed" or "Bored...Excited" (see Appendix B). The aim was to measure various aspects of the user's feelings. The dimensions were chosen intuitively. The subject then repeated this process with a different version of the system. The subjects were divided into four groups to determine which versions they used, as follows:

Figure 6. An icon from Sapphire with two progress indicators showing random progress. While the application computes, the appropriate indicator flickers. F o r programs that simply cannot calculate how long they will be running, a system can provide random progress. This can be shown in a number of ways, such as simply printing dots, moving around a "busy bee" (Figure 5), or a constantly changing a pattern (Figure 6). This tells the user that the system is processing his request and has not crashed, even though no information is available to display the percentage completed. A question, however, is whether having some programs with percent-done progress indicators and some with only random progress will be more annoying to users than simply having no progress at all. Experience with l O S (PERO, 1983) suggests that this is not the case. Progress indicators are not a new idea. F o r example, Spence (1976) reported that a graphical count-down clock (Figure 4) was used to show the time left to complete a request in a C A D - C A M application. They are also used for file transfer in the Macterminal program on the A p p l e Macintosh (Williams, 1984). F o r some reason, however, progress indicators have only rarely been used. Experience with the PERQ POS (PERQ, 1983) and Sapphire (Myers, 1984) systems, which have thoroughly integrated progress indicators with their user interfaces, have suggested that progress indicators are very useful for a wide variety of applications. There is clearly some cost, however, associated with progress indicators in algorithm design and execution time, so it is appropriate to try to determine if they are, in fact, perceived as useful by users. This paper reports the results of a formal experiment that shows that people do, in fact, prefer to have progress indicators.

1: Constant time: First "Progress" then "No Progress" 2: Variable time: First "progre~" then "No Progress" 3: No Progress: First "Constant time" then "Variable" 4: Progress: First "Constant time" then "Variable" Each group was further subdivided so that half got one version first and the other half got that version second. The system randomly assigned subjects to the groups, with the constraint that there would be the same number of people in each group. A f t e r answering the second set of questions, the subject answered the same questionnaire as before to evaluate their opinion of the second version. Finally, the subjects answered a different questionnaire that asked the subjects to explicitly compare the two systems and also asked some background information. All subjects completed both versions and all questionnaires in the same session, and the average times were about 5 minutes to read the instructions, 10 minutes for each version, and 5 minutes for each questionnaire, for a total of 40 minutes per subject.

3. The Experiment. 3.1. Hypotheses. This experiment was designed to test three hypotheses. The first was simply that people preferred systems with progress indicators. The second was that the progress indicators would be more useful when the response time of the system was variable rather than constant. Earlier experiments, such as Miller (1977) and practical experience (Carbonelle, 1968 and Weisberg, 1984) have shown that users prefer to have predictable, constant response times rather than variable times, even

13

C H I

'85

PROCEEDINGS

APRIL

•

II

Commands: -----]Oelete previous cha ra ct e r. --~Oelete

e n t r y in t h i s f'ielcl.

~

Go to next f i e l d .

~

Erase a l l +'ields and s t a r t over

FI--NS--1Evaluate the form.

~-~Finished

i Date:

Person Name:

!I

Ronth: Jul Day:

!D e s t l n a t i o n :

People Accom-

w i t h a l l questions.

t: z:

panying:

Progress: Results: 1. Robert Frost to Kansas C i t y on Ju l ZZ N it h Rcla= S a i t h , Alan S c h ~ r t z . Z. Larry N i l l a r to San Diecjo on Jul 4 Hith Rl~y Milson. 3. RI~x Nilson to R t l a n t a on Jul 18 Hith Jane F i e r o , Sis Fe ra r. 4. Robert Frost to Ne~ Orleans on Ju] ZI w i t h Rrnold 5 e r k i n . 5S~ Rl~y Hilson to S e a t t l e on Ju l |Z Hith David Simpson, Jane F i e r o . L a r r y M i l l e r to San giL=cJO on Ju l 5 w it h David Simpson. ?. Robert Frost to R t l a n t s on Jul 9 Nith David SimpSOn. 8. RI~F Milson to R t l a n t a on Ju1 t Hith Rda= S s i t h . 9. R¢lam Smith to Nm4 ,Orleans on Ju l 15 H it h Sarah Smith. 19. Rdam Smith to Iliami on Ju l 31 Hith David Simpson. 11. Rclam Smith to Des Roines on Ju l 7. IZ. S i l Farar to London on Ju l Z8.

F i g u r e 7. The screen for the forms-based query system used in the experiment. The subjects typed into the various fields (e.g. "Month', "Person N a m e ' ) and then hits the INS keyboard key to have the query processed.

14

1985

C H I

' 85

P R O C E E D I N G S

APRIL

1985

1st V : P C:P V : N P C:NP NP:C P:C NP:V P:V 2nd V:NP C:NP V : P C : P NP:V P:V NP:C P:C Mean 1st 6.250 5.867 5.917 5.767 5233 6.067 6.367 6.216 Score 2nd 4.317 5.233 6.087 5.733 5.033 5.383 6.683 5.950

1st V : P C:P V:NP C:NP NP:C P:C NP:V P:V 2nd V:NP C:NP V : P C:P NP:V P:V NF:C P:C Mean 1st 4.16 7.83 7.33 7.83 6.33 8.33 6.33 6.50 Varia- 2nd 4 . 3 3 6.67 4.00 7.00 6.33 3.17 6.83 7.66 bility

T a b l e 1. Unnormalized means of the scores on the semantic differential (1=negative, 9=positive) on each of the 16 versions. Each column represents one group of 6 subjects (each subject used two versions). The top entry in each pair is the first version the subject used, and the bottom is the second. Code: P=Progress indicator, NP=No progress, V=Variable time, C=Constant time.

T a b l e 3. Unnormalized means of the perceived variability of the response time (1--very variable, 9=constant time) on each of the 16 versions. Format is the same as Table 1. Code: P=Progress indicator, NP=No progress, V=Variable time, C=Constant time.

Source df Sum of Squares Mean Square F Value pr > F 47 197.1667 5.507 1.45 0.1079 Subject 35.0208 35.0208 12.11 0.0011 Var-Const 1 1 7.5208 7.5208 2.60 0.1140 Prog-No 1 28.1667 28 3667 9.74 0.0032 First-Sec 35.0417 35.0417 12.12 0.0011 V.C.*P.N. 1 44 127.2500 2.8920 Error

Source

df Sum of Squares Mean Square F Value pr > F 47 10713.5729 227.9484 5.78 0.0001 Subject Var-Const 1 65.3333 65.3333 1.66 02046 1 540.0208 540.0208 13.70 0.0006 Prog-Not 1 4042604 404.2604 10.26 0.0025 First-See V.C.*P.N. 1 94.0104 94.0104 2.39 0.1296 44 1733.8750 39.4063 Error

T a b l e 4. Evaluation of significance of the subjects' rating of the variability perceived in their versions of the system.

T a b l e 2. Evaluation of significance of semantic differential scores.

"9ood" 6.05.S: S.e ~

3.3. P o p u l a t i o n . F o r t y - e i g h t s u b j e c t s w e r e t e s t e d , m o s t of w h o m w e r e c o m p u t e r science g r a d u a t e s t u d e n t s , b u t a b o u t o n e fifth w e r e c o m p u t e r novices. All s u b j e c t s w e r e u n p a i d volunteers.

S.?I S.Sl S.S I

?

3.4. Results. T h e s u b j e c t s did n o t h a v e a n y t r o u b l e l e a r n i n g o r using t h e system. A l l v e r s i o n s w e r e r a t e d as easy to use, b a s e d o n t h e f a v o r a b l e c o m m e n t s f r o m s u b j e c t s a n d t h e fact t h a t t h e r e w e r e f e w e r r o r s .

"bad" I 0

I

Variable

I

Constant

F i g u r e 8. Graph of the mean scores on the semantic differential for progress versus no progress and variable versus constant time. The sixteen versions were summed into these four groups. It is interesting that constant time is rated better (higher) than variable time when there is no progress, but this affect is reversed when there is progress, as hypothesized. This affect, unfortunately, is not statistically significant.

T a b l e 1 gives t h e m e a n s f o r t h e s u b j e c t s ' score o n t h e s e m a n t i c d i f f e r e n t i a l scale b a s e d o n t h e d i f f e r e n t versions. T h e s e d a t a w e r e f e d i n t o t h e S A S statistics p r o g r a m ( S A S , 1984) w h i c h g e n e r a t e d t h e d a t a f o r T a b l e 2. T a b l e 2 d e m o n s t r a t e s t h a t t h e d i f f e r e n c e f o r p r o g r e s s i n d i c a t o r s v e r s u s n o p r o g r e s s i n d i c a t o r s is highly significant ( p r = 0.0006). A l s o , r e s u l t s f r o m t h e c o m p a r i s o n q u e s t i o n n a i r e show t h a t 86.1% p e r c e n t of the subjects liked progress indicators, and the mean rating f o r t h e m was 2.94, w h e r e 1 m e a n s " V e r y U s e f u l " a n d 9 m e a n s "Useless, A n n o y i n g . " O t h e r significant r e s u l t s are t h a t t h e r e was a s u b s t a n t i a l d i f f e r e n c e b e t w e e n subjects, a n d t h e first v e r s i o n p e o p l e used was r a t e d h i g h e r than the second.

T a b l e s 3 a n d 4 show t h e r e s u l t s w h e n t h e s u b j e c t s ' e v a l u a t i o n of t h e v a r i a b l e n e s s of t h e v e r s i o n is e v a l u a t e d . T h e significant r e s u l t h e r e is t h a t t h e r e is a high c o r r e l a t i o n b e t w e e n h a v i n g a p r o g r e s s i n d i c a t o r and correctly rating the variability.

A n i n t e r e s t i n g r e s u l t is t h a t t h e r e is n o s t a t i s t i c a l l y significant p r e f e r e n c e f o r t h e v e r s i o n w i t h c o n s t a n t response time over the version with variable response t i m e (pr = 0~.046). E v e n w h e n o n l y t h e v e r s i o n s w i t h o u t p r o g r e s s i n d i c a t o r s are c o n s i d e r e d , t h e r e s u l t is still n o t significant (pr = 0.1497). F i g u r e 8 s h o w s t h e a v e r a g e s c o r e s f o r v a r i a b l e a n d c o n s t a n t t i m e f o r versions w i t h p r o g r e s s a n d n o progress.

3.S. Discussion o f E x p e r i m e n t a l Results. C l e a r l y , this e x p e r i m e n t s t r o n g l y s u p p o r t s t h e h y p o t h e s i s t h a t users p r e f e r p r o g r e s s i n d i c a t o r s . T h i s result is statistically significant at p r = 0.0006, w h i c h m e a n s t h a t t h e r e is o n l y 6 c h a n c e s o u t of 10,000 t h a t this e f f e c t w o u l d h a p p e n b y r a n d o m c h a n c e .

15

C H I

'85

PROCEEDINGS

APRIL

Unfortunately, the last two hypotheses, that progress indicators would affect their feelings towards variable response times, and that variable response times would affect their feelings towards progress indicators, were not supported. It is interesting to note, however, that subjects prefered constant time (mean = 5.73) over variable time (5.41) without progress bars, but prefered variable (5.98) over constant (5.90) with progress bars as hypothesized (see Figure 8). Since this difference is not statistically significant, the experiment failed to duplicate the results of earlier experiments such as Miller's (1977) which said that subjects should favor constant time over variable time, at least without progress indicators.

1985

system (due, no doubt, to the long response times) and were annoyed at having to use it again. Since the experiment controlled for this affect, however, it does not bias the normalized results.

4. Interpretation of Advantages of Progress Indicators. This section attempts to propose some explanations for why people prefer the versions with progress indicators. Since applications will typically not start showing the progress indicators until they have parsed and understood a command, progress indicators provide the following important messages listed by Miller (1968): the user knows (a) his request has been listened to, (b) his request has been accepted, (c) that an interpretation of his request has been made, and (d) that the system is now busy trying to provide him with an answer.

By observing the subjects perform the experiment, it was clear that when the progress indicator is present, the subjects tended to watch it on the screen since they had no other task to do. Without a progress indicator, however, the subjects apparently got bored with the screen and looked around the room or at the questions or instruction sheet. When the answers appeared on the screen, the subjects would notice this in their peripheral vision, and then look up. This is supported by the data in Tables 3 and 4 which show that the subjects rated the variability of the constant and variable versions the same without progress indicators, but there is a significant difference when progress indicators were present (correlation V.C. with P.N. at pr = 0.0011 in Table 4).

Progress bars are important for novice users since they are likely to believe that everything on the computer should operate quickly, and therefore is more likely to panic (Foley, 1974) and think that the computer has crashed if it does not provide feedback while the computer is working. Although experts typically have a feel for how long most tasks will take, they should also benefit from progress indicators. Experts will be more likely to run multiple tasks in parallel since their time is valuable, but most people find it difficult to keep track of what is happening when multi-processing. Progress indicators help users plan and monitor the various tasks so their time can be more effectively used. A n interesting experiment would be to attempt to measure the affect of progress indicators in a multi-processing environment.

This calls into question, therefore, the general applicability of the earlier experiments; variable time is not always perceived as worse than constant time. I n the Miller experiment, for example, the variability was apparently in the rate at which characters were displayed, which is an entirely different situation from the one tested here. Clearly, if the degree of variability is very low, the system will seem constant, and if it is very high, e.g. 1 second to 1 hour, it will be unacceptable no matter what the mean is. A n experiment to investigate the range of variability that is acceptable, with and without progress indicators, and under various wait conditions, would be interesting. Another approach would be to try to insure that the subjects paid more attention to the screen, possibly by making the test timed and having a very faint signal when answers were ready, or by having the questions displayed on the screen so there is no paper to look at. A n o t h e r interesting result is that subjects overall had a lower opinion of the second version they used than the first version which is statistically significant (pr = 0.0025). This suggests that people got bored with the

A n o t h e r reason people may prefer systems with progress indicators is that they rarely like to sit idle and waste time. Therefore, any "wait" time is annoying. There are many examples of this effect in areas other than computers, e.g. waiting "on hold" on the phone. When people do not know how long the wait will be, it is impossible for them to schedule a different task of the appropriate duration, or even to relax effectively. This tends to raise the level of tension while waiting for completion. If there is an indication of progress, however, or if the user knows a p r i o r i how long the task will take, then the time can be used in some productive manner. This lowering of the users' anxiety is an important benefit of progress indicators. Therefore, an alternative to progress indicators might be an actual number or an analog display of the actual time left until the task is completed, if this can be estimated.

16

C H I

' 8 5

P R O C E E D I N G S

APRIL

5. Conclusion. Percent done progress indicators appear to be an important user interface tool that helps users in a number of ways. They help novices feel better about the system by showing that a command has been accepted and the task is progressing successfully. They are also useful for experienced users since they provide enough information to allow them to estimate completion times and therefore plan their time more effectively. This is especially important with multiprocessing systems with windows. The experimental evidence presented here demonstrates that systems with progress indicators are prefered by users. This indicates that the benefits of progress indicators are probably sufficient to warrant the extra cost in computation and implementation required to include them in future systems.

References Carbonelle, Jaime, Elkind, Jerome I., and Nickerson, Raymond S. (1968). On the Psychological Importance of Time in a Time Sharing System. Human Factors I0(2), A p r i l 1968. 135-142. Foley, James D. (1974). The A r t of Natural Graphic Man-Machine Conversation. Proceedings of the 1EEE 62(4), A p r i l 1974. 462-471. Miller, Lawrence H. (1977). A Study in Man-Machine Interaction. Proceedings of the National Computer Conference 46. A F I P S Press, 1977. 409-421. Miller, Robert B. (1968). Response Time in ManComputer Conversational Transactions. Proceedings Fall Joint Computer Conference 33(part 1). AFIPS Press, 1968. 267-277. Myers, Brad A. (1983). Incense: A System for Displaying Data Structures. Computer Graphics: SIGGRAPH '83 Conference Proceedings 17(3), July 1983. 115-125.

Appendix A. The questions that the subjects were asked to answer using the query system in the experiment included: Who wanted to go to Fresno in December? Who wanted to go to Santa Barbara on August 8? How many requests for trips to Oakland are there in the data base? List the data of travel for requests that William Powers made, where he requested Ned Maxwell to also travel. If the people who accompanied Scott Derry to Oakland in May, how many trips did each request for themselves in that month? Which of Walter Scdlak, Rosa Velaseo, or William Powers booked the most trips?

Myers, Brad A. (1984). The User Interface for Sapphire: A Screen Allocation Package Providing Helpful Icons and Rectangular Environments. IEEE Computer Graphics and Applications. 4(12), December 1984. 13-23. PERQ POS Operating System Manual. (1983). PERQ

System Software Reference Manual, POS Version G3. P E R Q Systems Corporation, Pittsburgh, PA. May 1983. Pike, Rob. (1983). Graphics in Overlapping Bitmap Layers. ACM Transactions on Graphics. 2(2), A p r i l 1983. 135-160. Rashid, R. and Robertson, G. (1981). Accent: A Communication Oriented Network Operating System Kernel. Proceedings of the 8th Symposium on Operating Systems Principles. Asilomar, C A , December 1981.64-75.

Appendix B. The following is the semantic differential scale used in the questionnaire:

Rosen, Brian. (1980). PERQ: A Commercially Available Personal Scientific Computer. IEEE CompCon Digest. Spring 1980.

This version of the program made me feel:

Sad 1 Anxious 1 Impatient 1 Annoyed 1 Tired 1 Uncomfortable 1 Helpless 1 Bored 1 Tense 1 Confused 1

2 2 2 2 2 2 2 2 2 2

3 3 3 3 3 3 3 3 3 3

4 4 4 4 4 4 4 4 4 4

5 5 5 5 5 5 5 5 S 5

6 6 6 6 6 6 6 6 6 6

7 7 7 7 7 7 7 7 7 7

8 8 8 8 8 8 8 8 8 8

9 9 9 9 9 9 9 9 9 9

1985

Happy Relaxed Pstient Calm Energetic Comfortable Powerful Excited At Ease Confident

SAS. (1984). The Statistical Analysis System, Release 82.4. SAS Institute Inc. SAS Circle, PO Box 8000, Cary, N.C. 27511-8000. Spence, Robert. (1976). Human Factors in Interactive Graphics. Computer Aided Design S(I), January 1976.49-53. Weisberg, David E. (1984). The Impact of Network System Architecture on C A D / C A M Productivity.

IEEE Computer Graphics and Applications 4(g),

ACKNOWLEDGEMENTS

August 1984. 36-40.

I would especially like to thank William Buxton for extensive help in preparing this paper and the experiment. I would also like to thank the many volunteers who participated in the experiment. For help and support with this paper, I would like to thank my wife, Bernita Myers, Neville Moray, Alain Fournier, and many others at the University of Toronto and PERQ Systems Corporation. The research described in this paper was partially funded by the National Science and Engineering Research Council (NSERC) of Canada.

Williams, Gregg. (1984). The A p p l e Macintosh Computer. Byte Magazine. 9(2), F e b r u a r y 1984. 30-54.

17
