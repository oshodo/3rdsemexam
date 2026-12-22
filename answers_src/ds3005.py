# Model answers for DS3005 / MPU3233 (Public Speaking).
# AI-generated study answers; not official marking schemes.
# Objective items (True/False and MCQ): NO OFFICIAL ANSWER KEY has been published for these papers.
# The keys in ds3005_key1.txt / ds3005_key2.txt are AI-proposed (based on standard public-speaking
# textbook concepts) and are flagged "noOfficialKey". Each key line is
#   <paper-suffix>#<qid>|<letter or T/F>|<h|m confidence>|<explanation>
# and is matched to every paper by question text + option set, so reordered options keep the right letter.
import json, glob, re, os

ANS = {}
STATUS = {}
ALIAS = {}

def _norm(t): return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", t.lower())).strip()

_here = os.path.dirname(os.path.abspath(__file__))
_key = {}
for fn in ("ds3005_key1.txt", "ds3005_key2.txt"):
    for line in open(os.path.join(_here, fn), encoding="utf-8"):
        line = line.rstrip("\n")
        if not line.strip(): continue
        ref, ans, conf, why = line.split("|", 3)
        _key["ds3005-" + ref] = (ans, conf, why)

_papers = [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob("content/papers/ds3005*.json"))]
_byref = {}
for p in _papers:
    for q in p["questions"]:
        _byref[f"{p['id']}#{q['qid']}"] = q

def _sig(q):
    return _norm(q["text"]) + "|" + "|".join(sorted(_norm(o) for o in q.get("options", [])))

_sigkey = {}
for ref, (ans, conf, why) in _key.items():
    q = _byref[ref]  # KeyError here = key line refers to a question that does not exist
    if q.get("type") == "mcq":
        correct = q["options"][ord(ans) - 65]
        _sigkey[_sig(q)] = ("mcq", correct, conf, why)
    else:
        assert ans in ("T", "F"), ref
        _sigkey[_sig(q)] = ("tf", ans, conf, why)

_unkeyed = []
for p in _papers:
    if p.get("duplicateOf"): continue  # aliased by build_answers
    for q in p["questions"]:
        if q.get("type") not in ("mcq", "tf"): continue
        k = f"{p['id']}#{q['qid']}"
        hit = _sigkey.get(_sig(q))
        if not hit:
            _unkeyed.append(k); continue
        kind, val, conf, why = hit
        if kind == "mcq":
            i = [_norm(o) for o in q["options"]].index(_norm(val))
            letter = chr(65 + i)
            txt = f"**({letter}) {q['options'][i]}**\n\n{why}"
            d = {"answer": txt, "choice": letter}
        else:
            word = "True" if val == "T" else "False"
            d = {"answer": f"**{word}**\n\n{why}", "choice": val}
        d["noOfficialKey"] = True
        d["confidence"] = "high" if conf == "h" else "medium"
        d["verificationStatus"] = "ai-generated-unverified"
        d["note"] = "No official answer key is published for this paper; this key is AI-proposed."
        ANS[k] = d
if _unkeyed:
    print("ds3005 objective items without key:", _unkeyed)

# =====================================================================
# Essay / structured questions
# =====================================================================

# ---------- Dec 2019 (Section C, any five) ----------
P = "ds3005-2019-12-17#"
ANS[P+"C1"] = r'''**Ethnocentrism** is the belief that one's own group or culture is superior to all other groups or cultures. A speaker who is ethnocentric judges other cultures by the standards of his or her own culture and may treat them as strange, wrong or inferior. It weakens communication because listeners from other cultures feel disrespected.

**Three ways a speaker can avoid ethnocentrism:**
1. **Respect the cultures of the audience.** Recognise that every culture has its own beliefs, values and customs. Avoid language, jokes or examples that mock or belittle other groups.
2. **Analyse and adapt to the audience.** Find out the cultural backgrounds, values and languages of the listeners before the speech. Use examples, visual aids and language that they can relate to. For an international audience, for example, explain local terms and do not assume everyone shares your customs.
3. **Listen with an open mind and avoid stereotypes.** As a listener and a speaker, judge ideas by their merit, not by the cultural group of the person presenting them. Do not generalise about any group.'''

ANS[P+"C2"] = r'''Three ways to become a better listener:

1. **Take listening seriously.** Recognise that listening is an active skill that needs effort and practice. Prepare to listen, give the speaker your full attention and treat listening as a way to learn.

2. **Resist distractions.** People think much faster than a speaker talks, so the mind tends to wander. Make a conscious effort to keep your mind on the speech:
   - anticipate what the speaker will say next;
   - review mentally what has been said;
   - weigh the evidence offered.

   Also reduce physical distractions, for example by sitting near the front and switching off your phone.

3. **Focus your listening.** Listen for the main points, listen for evidence (is it accurate, relevant and from objective sources?) and listen for technique. Don't be diverted by the speaker's appearance or delivery. Suspend judgement until you have heard the whole message.

*(Other acceptable answers include developing note-taking skills, and not jumping to conclusions or interrupting.)*'''

ANS[P+"C3"] = r'''**Title:** Higher Education: Your Passport to a Better Future

**General Purpose:** To inform *(or "To persuade", if it is treated as a persuasive speech)*

**Specific Purpose:** To inform my audience about the three main advantages of pursuing higher education.

**Central Idea:** Pursuing higher education offers better career opportunities, personal growth, and a wider social and professional network.

**Main Points:**
1. Higher education opens up better career opportunities and higher earning potential. Many professional jobs require a degree, and graduates are eligible for jobs with more responsibility.
2. Higher education promotes personal growth. It develops critical thinking, communication and problem-solving skills, as well as independence and confidence.
3. Higher education builds a valuable network. Students meet lecturers, classmates and industry professionals, which can lead to future jobs, collaborations and friendships.'''

ANS[P+"C4"] = r'''Demographic audience analysis looks at observable traits of a group. Three traits that affect a speech (any three):

1. **Age.** Each age group grew up with different experiences, values and interests. A speech on saving money, for example, would focus on part-time jobs and budgeting apps for teenagers, but on retirement planning for middle-aged listeners. Examples and language must suit the age group.

2. **Gender.** Male and female listeners may have different interests and experiences. The speaker must avoid sexist language and stereotypes and choose examples that include everyone.

3. **Racial, ethnic and cultural background.** Listeners from different cultures have different values, customs and languages. The speaker must avoid ethnocentrism, explain cultural references and use examples everyone can understand.

4. **Religion.** Religious views affect attitudes to many topics, such as food, family and moral issues. The speaker must be sensitive and avoid offending listeners' beliefs.

5. **Education and occupation (group membership).** These determine how much listeners already know. Technical terms may suit engineers but must be explained to a general audience.'''

ANS[P+"C5"] = r'''Three types of supporting materials:

1. **Examples.** Specific cases used to illustrate or represent a group of people, ideas or conditions.
   - **Brief examples** are mentioned in passing.
   - **Extended examples** are stories, narratives or anecdotes.
   - **Hypothetical examples** describe imaginary situations.

   Examples make ideas concrete and personal, which helps the audience understand and remember. *Example:* telling the story of one flood victim to show the human cost of climate change.

2. **Statistics.** Numerical data used to quantify ideas and give them precision and authority. *Example:* "According to the WHO, about 1 in 8 people in the world live with a mental disorder." Statistics should come from reliable sources, be explained clearly, be rounded off, and be used sparingly.

3. **Testimony.** Quotations or paraphrases used to support a point.
   - **Expert testimony** comes from people who are recognised authorities on the subject.
   - **Peer testimony** comes from ordinary people with first-hand experience.

   Testimony adds credibility to the speech. The speaker should quote accurately, use qualified and unbiased sources, and identify who the source is.'''

ANS[P+"C6"] = r'''*This is an opinion question; either view earns marks if it is well argued. A model answer arguing that the **persuasive speech** is more challenging:*

1. **The audience may resist or disagree.** An informative speech only shares knowledge, but a persuasive speech tries to change listeners' beliefs, attitudes or actions. Listeners may be sceptical or hostile and may argue against the speaker in their minds.

2. **It needs stronger evidence and reasoning.** The speaker must build a convincing case using logos: sound reasoning and strong evidence (facts, statistics and expert testimony). The speaker must also anticipate and answer objections and avoid fallacies.

3. **It needs credibility and emotional appeal, used ethically.** The speaker must establish ethos and use pathos appropriately. The speaker must also stay ethical and not manipulate or deceive the audience. Balancing all three appeals while staying honest takes more skill than presenting information clearly.

*(The opposite view can also be argued. Informative speeches can be harder because they must explain complex or technical ideas clearly without overloading or boring the audience, and they must stay objective.)*'''

# ---------- May 2023 ----------
P = "ds3005-2023-05-17#"
ANS[P+"B1(a)"] = r'''Two similarities between public speaking and conversation (any two):
1. **Organising your thoughts logically.** In both, you arrange ideas in an order that makes sense to the listener.
2. **Tailoring the message to the audience.** In both, you adapt what you say to the people you are talking to.
3. **Telling a story for maximum impact.** In both, you build up to a point.
4. **Adapting to listener feedback.** In both, you watch the listener's reactions and adjust.'''

ANS[P+"B1(b)"] = r'''1. **Public speaking is more highly structured.**
   - *Explanation:* It usually has a time limit and a planned structure (introduction, body and conclusion), and listeners do not interrupt. A conversation is spontaneous and can change topic at any time.
   - *Example:* A student giving a 7-minute class presentation follows an outline. When chatting with a friend at the café, the topic moves freely.

2. **Public speaking requires more formal language.**
   - *Explanation:* Slang, jargon and bad grammar have little place in public speeches. Listeners react negatively to speakers who do not elevate their language.
   - *Example:* In a conversation you might say "It's gonna be awesome, guys". In a formal speech you would say "This programme will bring great benefits to our students."

3. **Public speaking requires a different method of delivery.** *(an alternative to either of the above)*
   - *Explanation:* The speaker must adjust their voice to be heard clearly by the whole audience, stand with good posture, and avoid distracting mannerisms and vocal fillers ("um", "you know").
   - *Example:* A speaker in a hall projects their voice and uses a microphone. In conversation people talk softly.'''

ANS[P+"B2(a)"] = r'''**Ethnocentrism** is the belief that one's own group or culture is superior to all other groups or cultures.

*Example:* A speaker tells an international audience that "only our country's food is healthy and other people's food is disgusting." Another example is laughing at another ethnic group's customs as strange or backward.'''

ANS[P+"B2(b)"] = r'''Four ways to avoid ethnocentrism:

1. **Learn about the audience's cultures.** Analyse their cultural, racial and ethnic backgrounds, values and beliefs before the speech, and adapt the message to them.

2. **Respect cultural differences.** Avoid jokes, remarks or language that mock or belittle other groups. Never present your own culture as the standard by which others are judged.

3. **Use inclusive, culturally neutral language and examples.**
   - Avoid slang, idioms or local references that some listeners may not understand. Explain any you do use.
   - Choose examples from several cultures.

4. **Avoid stereotypes and generalisations.** Do not assume all members of a group think or behave the same way. Treat each listener as an individual.

*(Also accepted: use visual aids to overcome language barriers; speak slowly and clearly for non-native listeners; listen to and value the views of people from other cultures.)*'''

ANS[P+"B3(a)"] = r'''**Stage fright** is anxiety, fear or nervousness about speaking in front of an audience.

**Impact on the speaker:** Stage fright causes physical symptoms such as:
- a pounding heart, sweating, a dry mouth, shaking hands or knees, and a trembling voice.

It can also make the speaker:
- forget the content;
- speak too quickly or use many vocal fillers;
- avoid eye contact, which lowers the quality and confidence of delivery.

Controlled nervousness can have a positive impact: the adrenaline energises the speaker and makes them more alert.'''

ANS[P+"B3(b)"] = r'''*Personal-experience question: write about **your own** experience. A model structure follows; adapt it to what actually happened to you.*

**The moment:** For example, the first time I had to present a group project in front of the whole class and the lecturer. My hands shook, my heart was racing, and I forgot the opening lines I had planned.

**Reasons for the stage fright:**
- Lack of experience: it was my first formal presentation.
- Insufficient preparation and practice.
- Fear of being judged or laughed at by classmates, and of making mistakes in English.
- The pressure of being assessed by the lecturer.

**Two methods to overcome stage fright:**
1. **Prepare thoroughly and practise many times.** Know the content well, rehearse aloud with notes, time the speech and practise in front of friends or a mirror. Confidence grows with preparation.
2. **Use positive thinking and visualisation.** Replace negative thoughts ("I will fail") with positive ones ("I am prepared"). Imagine giving a successful speech from beginning to end.

*(Other methods: deep breathing and relaxation before speaking; focus on communicating with the audience rather than on yourself; make eye contact with friendly faces; use visual aids; remember that most nervousness is not visible to the audience; gain experience by speaking often.)*'''

ANS[P+"B4(a)"] = r'''Functions of an attention getter ("hook"):
1. **Gains the audience's attention and interest** from the first moment, so they want to keep listening.
2. **Introduces the topic** and connects it to the audience, making them curious about what comes next.
3. **Sets the tone and mood** of the speech (serious, light-hearted, urgent).
4. **Helps build rapport and the speaker's confidence**, creating a good first impression.

*Common types:* a rhetorical question, a startling statement or statistic, a quotation, a story or anecdote, arousing curiosity, or asking the audience to visualise a scene.'''

ANS[P+"B4(b)"] = r'''1. **Rhetorical question.** "How many of you skipped breakfast this morning, slept less than seven hours last night, or haven't exercised this week?"
   - *Why:* It involves the audience directly. Each listener answers in their mind and realises the topic is relevant to them.

2. **Startling fact or statistic.** For example: "According to the World Health Organization, physical inactivity is one of the leading risk factors for death worldwide."
   - Use a real figure from a source you have checked.
   - *Why:* A surprising, credible fact shocks the audience into paying attention. It shows that staying healthy is a serious issue and gives the speech authority.

*(Other good choices: a short personal story about a time you became ill through an unhealthy lifestyle; a quotation such as "Health is wealth"; asking the audience to imagine waking up full of energy every day.)*'''

ANS[P+"B5(a)"] = r'''Three kinds of visual aids (any three) with situations:

1. **Objects or models.** The real thing, or a 3-D copy of it. *Situation:* a first-aid trainer uses a CPR dummy to show how to give chest compressions.
2. **Photographs and drawings.** *Situation:* a speaker on tourism in Nepal shows photographs of Pokhara and Everest Base Camp.
3. **Graphs and charts (bar, pie or line graphs, flowcharts).** *Situation:* a speaker on smartphone use shows a bar graph comparing daily screen time across age groups.
4. **Video or multimedia presentations (PowerPoint).** *Situation:* a speaker on climate change plays a short video clip of melting glaciers.
5. **The speaker's own body.** *Situation:* a yoga instructor demonstrates poses.'''

ANS[P+"B5(b)"] = r'''1. **Clarity and understanding.** Visual aids make complex ideas, statistics and processes easier to understand. A graph shows a trend instantly.

2. **Interest and memory.** Visual aids attract attention and help listeners remember information longer, because people remember what they see and hear better than what they only hear.

*(Also: they increase the speaker's credibility and professionalism, and they can reduce the speaker's nervousness by drawing attention away from the speaker.)*'''

# ---------- Sep 2023 ----------
P = "ds3005-2023-09-25#"
ANS[P+"B1(b)"] = r'''1. **Rhetorical question.** "How many of you have said 'I'm too busy to exercise' or eaten lunch at your desk this week?"
   - *Why:* Busy listeners will recognise themselves, so they immediately see that the topic of finding time for wellness applies to them.

2. **Visualisation or a short story.** "Imagine finishing your workday with energy left to play with your children, because you took three ten-minute walks during the day."
   - Or tell a brief story about a busy office worker who changed their habits.
   - *Why:* A vivid picture makes the benefits feel real and achievable. It arouses curiosity about how to do it and sets a positive tone for the practical tips that follow.

*(A startling statistic from a reliable source about inactivity or stress among working adults is also suitable.)*'''

ANS[P+"B3(a)"] = r'''- **Ethos.** Persuasion through the **credibility and character of the speaker**. Listeners are persuaded because they see the speaker as competent, knowledgeable, trustworthy and of goodwill.
- **Logos.** Persuasion through **logic and evidence**: reasoning supported by facts, statistics, examples and expert testimony.
- **Pathos.** Persuasion through **emotional appeal**. The speaker generates feelings such as fear, compassion, pride or anger to move the audience to accept the message or act on it.'''

ANS[P+"B3(b)"] = r'''Speech: "Creating a Safe Neighborhood: Fighting Crimes as a Community"

- **Ethos (credibility).** The speaker establishes credibility early. For example: "I have been a member of our neighbourhood watch for five years and have worked closely with the local police station."
  - The speaker cites credible sources (the police and official crime reports).
  - The speaker shows goodwill: "Like you, I want my family to feel safe walking home at night."

- **Logos (logic and evidence).** The speaker gives reasons and evidence: local crime statistics from police reports, and examples of other neighbourhoods where watch programmes, better street lighting and CCTV reduced burglaries.
  - The speaker then argues logically: if neighbours watch out for each other and report suspicious activity, criminals have fewer opportunities.

- **Pathos (emotion).** The speaker appeals to the audience's feelings with a short story of a family whose home was broken into, or by asking listeners to imagine their children walking home alone at night.
  - This arouses concern for safety and a sense of community pride and responsibility.
  - The speech then ends with an emotional call to action: "Let us protect what we love. Join the neighbourhood watch tonight."'''

# ---------- Jan 2024 ----------
P = "ds3005-2024-01-11#"
ANS[P+"B1(a)"] = r'''**Ethnocentrism** is the belief that one's own group or culture is superior to all other groups or cultures, and the tendency to judge other cultures by the standards of one's own. It leads to disrespect and poor communication with audiences from different backgrounds.

*Example:* In a speech to an international audience, a speaker says that people from another country "eat strange, disgusting food" and that his own culture's customs are "the only civilised way to live."'''

ANS[P+"B1(b)"] = r'''1. **Analyse and adapt to the audience's cultural backgrounds.** Before the speech, find out the listeners' cultures, languages, values and customs.
   - Choose topics, examples and visual aids they can relate to, and explain local terms.
   - *Example:* When speaking to international students, explain local festivals instead of assuming everyone knows them.

2. **Show respect and use inclusive language.**
   - Avoid jokes, stereotypes and remarks that belittle any culture or religion.
   - Present other cultures' practices as different, not inferior.
   - Use neutral, inclusive words. Acknowledge the diversity of the audience, and value the contributions of different groups.'''

ANS[P+"B2(b)"] = r'''*Personal-experience question: describe **your own** experience. The model below shows the expected structure.*

**The moment:** For example, my first presentation in front of the class in my first semester. My voice shook, my hands were cold, and I rushed through my slides without looking at the audience.

**Reasons:**
- I was inexperienced.
- I had not rehearsed enough.
- I was afraid of making mistakes and being judged by my classmates and lecturer.

**Two methods to overcome stage fright:**
1. **Thorough preparation and rehearsal.** Know the material well, prepare clear notes, and practise aloud several times, including in front of friends. Preparation builds confidence and reduces fear of forgetting.
2. **Relaxation and positive visualisation.** Take slow, deep breaths before speaking. Think positively, and picture yourself delivering the speech successfully. Focus on communicating with the audience rather than on your nerves.'''

ANS[P+"B3(a)"] = r'''Two purposes of an attention getter (any two):
1. **To capture the audience's attention and interest.** It makes listeners stop thinking about other things and focus on the speaker from the first moment.
2. **To introduce the topic and show its relevance to the audience.** It makes listeners curious and motivated to listen to the rest of the speech.
3. **To set the tone of the speech and make a good first impression**, which builds rapport.'''

ANS[P+"B3(b)"] = r'''1. **Rhetorical question.** "Have you ever received a message online that made you feel embarrassed, scared or alone?"
   - *Impact:* Every listener reflects on their own experience. This makes the topic personal and engages them immediately.

2. **Startling statistic or fact.** Quote a reliable survey (for example, from UNICEF) on the share of young people who report being bullied online, and cite the source.
   - *Impact:* A surprising, credible figure shows how serious and widespread cyberbullying is. It builds the speaker's credibility and creates a sense of urgency.

*(Other types: a short true story of a cyberbullying victim, which creates empathy, or a relevant quotation.)*'''

ANS[P+"B4(a)"] = r'''Two functions or benefits of visual aids (any two):
1. **Clarity.** They make information, especially statistics, processes and complex ideas, easier to understand.
2. **Interest.** They attract and hold the audience's attention.
3. **Retention.** Listeners remember information better when they both see and hear it.
4. **Credibility and confidence.** A well-prepared visual aid makes the speaker look professional. It can also reduce nervousness by drawing attention away from the speaker.'''

ANS[P+"B4(b)"] = r'''Visual aids for "The Impact of Social Media on Teenagers":

1. **Graph or chart.** For example, a bar or pie chart showing the average daily hours teenagers spend on different social media platforms (use data from a reliable survey).
   - *How it helps:* It makes the statistics easy to compare at a glance and supports the speaker's claims with evidence.

2. **Photographs or screenshots.** For example, screenshots of a cyberbullying comment (anonymised) or of a positive educational post.
   - *How it helps:* They give concrete, real-life examples of both the negative and the positive effects, which makes the issue relatable.

3. **Short video clip (multimedia).** For example, a 30-second clip of a teenager describing how social media affected their sleep or self-esteem.
   - *How it helps:* It adds an emotional, human element that captures attention and helps the audience remember the message.

*(Also suitable: PowerPoint slides with key points; a smartphone used as an object to demonstrate privacy settings.)*'''

ANS[P+"C1"] = r'''**Informative speech outline: "The Impact of Social Media on Teenagers"**

**SPECIFIC PURPOSE:** To inform my audience about the impact of social media on teenagers' mental health, education and social relationships.

**INTRODUCTION**
- **A. Attention getter:** Use a rhetorical question followed by a startling fact. "How many times have you checked your phone since you woke up this morning?" Then mention a survey finding about how many hours a day teenagers spend online, citing the source.
  - *How I use it:* The question makes every listener reflect on their own habits. The statistic shows how big the issue is, so the audience wants to know its effects.
- **B. Credibility:** "As a student of Information Technology and an active social media user, I have studied this topic for my coursework, using research from health organisations and academic journals."
- **C. Goodwill:** "Many of you are teenagers, or parents and teachers of teenagers. Understanding these effects will help you use social media wisely and support the young people in your lives."
- **D. Thesis statement:** Social media affects teenagers' mental health, their education and their social relationships.
- **E. Preview of main points:**
  1. First, I will explain the impact of social media on teenagers' mental health.
  2. Next, I will discuss its impact on their education.
  3. Finally, I will describe its impact on their social relationships.

**BODY**
1. **Main point 1: Social media affects teenagers' mental health.**
   - a. Excessive use is linked to anxiety, depression and poor sleep, because teenagers compare themselves with the "perfect" lives they see online.
   - b. Cyberbullying can cause stress, low self-esteem and isolation. Example: hurtful comments on a student's photo spreading through a class group chat.
2. **Main point 2: Social media affects teenagers' education.**
   - a. *Positive:* students can access educational content, tutorials and study groups. Examples: YouTube lessons, and class groups for sharing notes.
   - b. *Negative:* constant notifications distract students, reduce concentration and lead to procrastination and lower grades.
3. **Main point 3: Social media affects teenagers' social relationships.**
   - a. It helps teenagers stay connected with friends and family far away, and lets them find communities with shared interests.
   - b. Too much online interaction can reduce face-to-face communication skills and expose teens to strangers and online predators.

**CONCLUSION**
- **Restatement of thesis:** Today we have seen that social media has a strong impact on teenagers' mental health, education and social relationships.
- **Advice / recommendation:** Teenagers should set daily screen-time limits, turn off notifications while studying, and talk to a trusted adult about anything that upsets them online. Parents and teachers should guide them to use social media responsibly.'''

# ---------- Sep 2024 ----------
P = "ds3005-2024-09-27#"
ANS[P+"B1(a)"] = r'''1. **They make the message clearer and easier to understand.** Charts, diagrams and pictures show statistics, processes and comparisons quickly, which is hard to do with words alone.

2. **They increase interest and help the audience remember.** Visuals attract attention and keep the audience engaged. People remember information better when they see and hear it.

*(Also: they enhance the speaker's credibility and professionalism, and reduce nervousness.)*'''

ANS[P+"B1(b)"] = r'''1. **A live demonstration or screenshots of an AI learning tool.** For example, an AI tutor or language-learning app answering a student's question, or a quiz that adapts to the learner's level.
   - *How it helps:* The audience sees in practice how AI personalises learning and gives instant feedback. This makes an abstract idea concrete and convincing.

2. **A bar graph or line chart.** For example, a graph comparing students' test scores or study time before and after using an AI learning platform, using data from a cited study.
   - *How it helps:* It presents evidence clearly and quickly, so the audience can see the improvement. This supports the speaker's claims with facts.

*(Also suitable: a short video clip, an infographic of AI uses in education, or PowerPoint slides with key points.)*'''

ANS[P+"B2(a)"] = r'''1. **Credibility makes the audience believe and trust the speaker.**
   - When the speaker shows knowledge of or experience with the topic (qualifications, research, personal involvement), listeners take the message seriously and are more likely to accept it.
   - *Example:* "As a nurse for ten years, I have seen..."

2. **Goodwill makes the audience feel the speaker cares about them.**
   - Showing that the speech is for the listeners' benefit, and that the speaker understands their needs, builds rapport. It reduces resistance and makes the audience willing to listen, especially when they might disagree.
   - *Example:* "I know how hard it is for students to balance study and work, so today's tips will save you time."'''

ANS[P+"B2(b)"] = r'''1. **Rhetorical question.** "How would you feel if you could have more energy, sleep better and feel less stressed, with only thirty minutes a day?"
   - *How it helps:* Every listener imagines the benefits for themselves. This makes the topic personal and prepares them to listen to the specific health benefits.

2. **Startling statistic, cited from a reliable source.** For example, the World Health Organization's finding that a large share of adults worldwide do not get enough physical activity.
   - *How it helps:* The fact shows how common inactivity is and why the topic matters. It adds credibility, and it leads naturally into the benefits of exercise.

*(Also suitable: a short personal story of how exercise changed someone's health; a quotation such as "Take care of your body. It's the only place you have to live." (Jim Rohn).)*'''

ANS[P+"B3(b)"] = r'''Speech: "We Must Ban Single-Use Plastics to Protect Our Oceans"

- **Ethos.** The speaker builds credibility, for example: "As a volunteer with a beach clean-up group for three years, I have personally collected thousands of plastic bottles and bags."
  - The speaker cites credible organisations such as UNEP and marine scientists.
  - The speaker shows goodwill: "We all want clean beaches for our children."

- **Logos.** The speaker presents facts and logical reasoning, for example: millions of tonnes of plastic enter the oceans every year (cite UNEP). The speaker also explains that single-use plastics break into microplastics that enter the food chain.
  - The speaker gives examples of countries where bans on plastic bags reduced plastic waste.
  - The logical conclusion is that banning single-use plastics will reduce ocean pollution.

- **Pathos.** The speaker shows images or describes a sea turtle tangled in a plastic bag, or a whale found with plastic in its stomach. The speaker asks the audience to imagine their favourite beach covered in rubbish.
  - This creates sadness, guilt and concern that motivate action.
  - The speech ends with an emotional appeal: "Our oceans cannot speak for themselves. We must speak, and act, for them."'''

ANS[P+"C1"] = r'''**Persuasive speech outline (Monroe's Motivated Sequence)**

**Topic:** "Clean Parks, Clean Streets: Join the Green Hands Campaign"

**Specific Purpose:** To persuade my audience of university students to join our club's campaign to clean local parks and streets.

**A. INTRODUCTION**
- **Attention getter (strategy: visualisation and a rhetorical question):** "Picture walking to campus tomorrow through a park full of plastic bottles, food wrappers and overflowing bins. Would you want to sit there with your friends?"
  - This makes listeners picture the problem personally and gets their attention immediately.
- **Credibility (strategy: show personal involvement and research):** "As president of the Environmental Club, I have organised three clean-ups this year. I have also worked with the municipal sanitation office, which gave us information about waste in our area."
- **Goodwill (strategy: show shared interests and benefits to the audience):** "We all use these parks and streets every day. A cleaner area means a healthier and more pleasant place for every student and every resident."
- **Thesis statement:** Every student should join the Green Hands Campaign to help clean our local parks and streets.

**B. BODY**
- **Need**
  - i. *Main idea:* Our local parks and streets are polluted with litter, which harms health and the environment.
  - ii. *Supporting details:* Litter blocks drains and causes flooding during heavy rain. Rotting rubbish attracts mosquitoes and rats that spread diseases such as dengue. Plastic waste takes hundreds of years to break down.
  - iii. *Example:* Last monsoon, the drains beside the main road to campus overflowed because they were blocked with plastic bags, flooding the street for two days.
- **Solution**
  - i. *Main idea:* The Green Hands Campaign gives students a simple, organised way to clean and protect these areas.
  - ii. *Supporting details:*
    - Volunteers meet for two hours every Saturday morning.
    - The club provides gloves, bags and refreshments.
    - We work with the municipality to collect and recycle the waste.
    - We also put up "No Littering" posters and recycling bins.
  - iii. *Example:* In our pilot clean-up last month, 40 volunteers collected over 200 bags of rubbish from the city park in one morning.
- **Visualization**
  - i. *Main idea:* Imagine the positive result if everyone takes part.
  - ii. *Supporting details:* If we act, our parks will be clean, green places to study, exercise and relax. Diseases and flooding will decrease. Volunteers gain friends, leadership experience and certificates for their résumés.
  - iii. *Example:* Picture yourself next semester having a picnic with friends in a clean park, knowing you helped make it that way. If we do nothing, the litter will only get worse.

**C. CONCLUSION**
- **Restatement of thesis:** Joining the Green Hands Campaign is the best way for each of us to help keep our parks and streets clean.
- **Call to action:** "Sign up today at the club booth outside the library, or scan the QR code on our poster. Join us this Saturday at 7 a.m. at the city park. Bring a friend, and let's make a difference together!"'''

# ---------- Jan 2025 ----------
P = "ds3005-2025-01-06#"
ANS[P+"B1(a)"] = r'''**Stage fright** is the anxiety, fear or nervousness a person feels before or while speaking in front of an audience.'''

ANS[P+"B1(b)"] = r'''1. **Physical and vocal effects on delivery.** The speaker may experience:
   - a racing heart, a dry mouth, sweating, and shaking hands or knees;
   - a trembling or very fast voice.

   These make the delivery less clear and confident. The speaker may also use many vocal fillers ("um", "uh") and avoid eye contact.

2. **Mental effects on content and performance.**
   - Anxiety can make the speaker forget what they planned to say or lose their place.
   - They may skip important points or rush to finish.
   - This lowers the quality of the speech and the audience's confidence in the speaker.

*(A positive effect is also accepted: controlled nervousness releases adrenaline, which energises the speaker and makes them more alert and enthusiastic.)*'''

ANS[P+"B1(c)"] = r'''1. **Prepare thoroughly and practise.** Know your topic well, organise a clear outline and rehearse the speech aloud several times, for example in front of a mirror or friends. Confidence comes from knowing you are well prepared.

2. **Think positively and visualise success.** Replace negative thoughts with positive ones ("I am ready, and the audience wants me to succeed"). Picture yourself giving the speech confidently from start to finish.

*(Others: deep-breathing and relaxation techniques; focus on communicating the message rather than on yourself; make eye contact with friendly listeners; use visual aids; gain experience by speaking often.)*'''

ANS[P+"B2(a)"] = r'''**Ethnocentrism** is the belief that one's own group or culture is superior to all other groups or cultures, and judging others by the standards of one's own culture.

*Example in public speaking:* A speaker at an international event says that the traditional dress of another country "looks silly" and that only his own country's culture is truly civilised.'''

ANS[P+"B2(b)"] = r'''Impact of ethnocentrism in a speech:
- **It offends and alienates listeners** from other cultures, who feel disrespected, so they stop listening or reject the message.
- **It damages the speaker's credibility and goodwill.** The speaker appears biased, closed-minded and unprofessional.
- **It blocks understanding and communication.** The speaker fails to adapt the message to the audience's frame of reference, so the purpose of the speech is not achieved. It can also create conflict and reinforce stereotypes.'''

ANS[P+"B2(c)"] = r'''1. **Analyse the audience and adapt to their cultures.** Learn about the listeners' cultural backgrounds, values and languages. Choose examples, language and visual aids that suit them, and explain terms or customs they may not know.

2. **Respect differences and avoid stereotypes.**
   - Do not mock or criticise other cultures, religions or customs.
   - Avoid generalisations about groups, and use inclusive language.
   - Show appreciation for the diversity of the audience.'''

ANS[P+"B3(a)"] = r'''Four benefits of visual aids:
1. They make ideas **clearer and easier to understand**.
2. They **attract and hold the audience's attention**.
3. They help the audience **remember** the information longer.
4. They increase the speaker's **credibility and professionalism**, and can **reduce the speaker's nervousness**.'''

ANS[P+"B3(b)"] = r'''Visual aids for "The Benefits of Online Banking":

1. **Live demonstration or screenshots of a mobile banking app**, showing how to transfer money or pay a bill in a few taps.
   - *Benefit:* The audience sees exactly how easy and fast online banking is, which makes the benefit of convenience concrete.

2. **Chart or graph.** For example, a bar chart comparing the time and cost of paying a bill at a bank counter with paying online, or the growth of online banking users (cite the source).
   - *Benefit:* It presents numerical evidence clearly at a glance and supports the speaker's points.

3. **Infographic or PowerPoint slide** listing the security features (two-factor authentication, OTP and encryption) with icons.
   - *Benefit:* It summarises key points in a memorable way, reassures the audience about safety, and helps them remember the information.'''

ANS[P+"C1"] = r'''**Informative speech outline** *(example country: Nepal; use your own country)*

**Topic:** Three Must-Visit Places in Nepal

**Specific Purpose:** To inform my audience of international students about three interesting places to visit in Nepal: Kathmandu Valley, Pokhara and Chitwan National Park.

**A. INTRODUCTION**
- **Attention getter (strategy: visualisation):** "Imagine standing on a hilltop at sunrise, watching the first light turn the snow-capped Himalayas gold."
  - Asking the audience to picture this beautiful scene immediately sparks their curiosity about Nepal.
- **Credibility (strategy: personal experience and research):** "I was born and raised in Nepal. I have travelled to all three places with my family and on study trips. I have also read the Nepal Tourism Board's guides to prepare this talk."
- **Goodwill (strategy: show the audience how they benefit):** "Many of you are new to this country. I hope this information helps you plan memorable trips during your semester break and enjoy your time here."
- **Thesis statement:** Kathmandu Valley, Pokhara and Chitwan National Park are three of the most interesting places to visit in Nepal.

**B. BODY**
- **Main idea 1: Kathmandu Valley is rich in history and culture.**
  - *Supporting details:* It has seven UNESCO World Heritage Sites, including ancient palaces, temples and stupas.
  - *Examples:* Kathmandu Durbar Square, Swayambhunath (the "Monkey Temple") and Boudhanath Stupa, where visitors can see centuries-old architecture and traditional festivals.
- **Main idea 2: Pokhara is famous for natural beauty and adventure.**
  - *Supporting details:* The city lies beside Phewa Lake and has views of the Annapurna range. It is the starting point for many treks.
  - *Examples:* Boating on Phewa Lake, watching the sunrise from Sarangkot, and paragliding over the valley.
- **Main idea 3: Chitwan National Park offers wildlife experiences.**
  - *Supporting details:* It is a UNESCO World Heritage Site in the lowland Terai, home to the one-horned rhinoceros, Bengal tigers and many bird species.
  - *Examples:* Jungle safaris by jeep, canoe rides on the Rapti River, and visits to Tharu villages to learn about local culture.

**C. CONCLUSION**
- **Restatement of thesis:** In short, Kathmandu Valley, Pokhara and Chitwan National Park show the history, natural beauty and wildlife that make Nepal special.
- **Opinion / advice:** I encourage you to visit at least one of these places during your stay. Travel in the dry season (October to November or March to April), respect local customs at temples, and you will take home unforgettable memories.'''

# ---------- May 2025 ----------
P = "ds3005-2025-05-27#"
ANS[P+"B1(a)"] = r'''1. **To capture the audience's attention.**
   - It immediately makes listeners stop thinking about other things and focus on the speaker.
   - *Example:* opening a speech on road safety with a startling fact from official road-safety statistics, citing the source.

2. **To introduce the topic and make it relevant to the audience.**
   - It creates curiosity and shows listeners why the topic matters to them.
   - *Example:* "How many of you used your phone while crossing the road today?" This links the topic of road safety to the listeners' own behaviour.

*(Also: it sets the tone and builds rapport.)*'''

ANS[P+"B1(b)"] = r'''1. **Rhetorical question.** "How many hours did you spend scrolling through social media yesterday? And how did you feel afterwards?"
   - *How it engages:* Each listener reflects on their own habits and feelings. This makes the dangers personal and relevant from the first moment.

2. **Short real-life story (anecdote).** For example, the story of a teenager who shared personal information online and was then targeted by a scammer or cyberbully.
   - *How it engages:* A story creates empathy and emotion. It shows the real consequences of social media dangers, so the audience is motivated to listen for ways to protect themselves.

*(Also suitable: a startling statistic about cyberbullying or screen time from a reliable source; a quotation.)*'''

ANS[P+"B2(a)"] = r'''- **Credibility** is the audience's perception of whether the speaker is **qualified to speak on the topic**: their competence and character. It is important because listeners are more likely to believe, trust and accept the message of a speaker they see as knowledgeable and honest.

- **Goodwill** is the audience's perception that the speaker **cares about them and has their best interests at heart**. It is important because it builds rapport and makes the audience open and willing to listen, even if they might disagree.

Together they make the speech more persuasive and effective, and they help hold the audience's attention.'''

ANS[P+"B2(b)"] = r'''1. **Show personal experience and research (credibility).**
   - Kevin can say, for example: "I have been an active member of our campus Green Club for three years, organising recycling drives. In preparing this talk, I also studied reports from the environment ministry and international environmental organisations."
   - This shows he knows the topic from both experience and reliable sources.

2. **Relate the topic to the students' interests and needs (goodwill).**
   - He can say: "I know many of you are busy with assignments and money is tight. Recycling is easy, takes only minutes, and some recycling centres even pay for bottles and cans. A cleaner campus benefits all of us."
   - This shows he understands his audience and that his message benefits them.

*(Also: being friendly and enthusiastic, making eye contact and smiling, thanking the audience for their time, and dressing appropriately.)*'''

ANS[P+"B3"] = r'''Four different kinds of visual aids for a speech persuading people to stop smoking:

1. **Object or model.** A model of a healthy lung next to a smoker's lung (blackened), or a jar showing the tar collected from a year of smoking.
   - *How it helps:* The shocking, concrete image shows the physical damage smoking causes. This creates a strong emotional impact (pathos) that words alone cannot.

2. **Graph or chart.** For example, a bar graph comparing the risk of lung cancer, heart disease and stroke for smokers and non-smokers, using cited WHO or health-ministry data.
   - Alternatively, a line graph showing health improving over time after quitting.
   - *How it helps:* It provides clear numerical evidence (logos) and makes the comparison easy to understand at a glance.

3. **Photographs.** Pictures of smoking-related diseases (such as mouth cancer, or a patient on oxygen), or the warning images printed on cigarette packets.
   - Contrast them with photographs of a healthy family enjoying outdoor activities.
   - *How it helps:* The photos make the consequences real and personal, and motivate the audience to quit.

4. **Video or multimedia presentation.** A short video testimony from a former smoker describing their illness and how quitting changed their life, followed by slides with quit-smoking helpline numbers.
   - *How it helps:* Real voices create empathy and credibility, and the slides give practical steps for taking action.

*(Also: a handout with a quit plan, distributed after the speech.)*'''

ANS[P+"B4"] = r'''| Pattern | Example topic | What the speech is about |
|---|---|---|
| **a. Spatial** | "A Tour of Our University Campus" | Main points follow physical locations, moving from the main gate to the library, then the lecture halls, and finally the sports complex. |
| **b. Causal (cause–effect)** | "The Causes and Effects of Air Pollution in Kathmandu" | The first main point explains the causes (vehicle emissions, dust, brick kilns). The second explains the effects (respiratory diseases, reduced visibility, harm to tourism). |
| **c. Chronological** | "The History of the Internet" | Main points follow time order: ARPANET in the 1960s, the World Wide Web in the 1990s, and social media and mobile internet in the 2000s to today. |
| **d. Problem–solution** | "Reducing Plastic Waste on Campus" | The first main point describes the problem (overflowing plastic waste in the cafeteria and its harm). The second presents the solution (ban single-use plastics, provide refill stations and recycling bins). |'''

ANS[P+"B5(a)"] = r'''- **Question of value.** A persuasive question about the **worth, rightness, morality or quality** of an idea or action: whether something is good or bad, right or wrong, better or worse.
  - The speaker must set standards (criteria) for judging and then show the subject meets them.
  - *Example:* "Is it ethical to use AI tools like ChatGPT to write university assignments?"

- **Question of policy.** A persuasive question about **whether a specific course of action should or should not be taken**. It usually contains the word "should".
  - The speaker shows that there is a need for change, gives a plan (solution) and shows the plan is practical.
  - *Example:* "Should the university ban single-use plastics on campus?"'''

ANS[P+"B5(b)"] = r'''Speech: "Be a Lifesaver! Join the Blood Donation Movement"

- **Ethos.** Build credibility and trust. *Example:* "I have donated blood six times. As a volunteer with the Red Cross blood drive, I have seen how every donation is used."
  - Citing the Red Cross or the health ministry as sources also strengthens credibility.
  - The audience trusts a speaker who practises what they recommend.

- **Logos.** Use facts and logical reasoning. *Example:* "One donation can help save up to three lives, and a healthy adult can donate every three months. The process takes less than an hour and is safe, because sterile, single-use needles are used."
  - Statistics on how much blood the national blood bank needs (from official sources) show logically why more donors are needed.

- **Pathos.** Appeal to emotions. *Example:* tell the story of a child with thalassemia who needs regular transfusions, or of an accident victim who survived because of donated blood.
  - Then ask: "What if it were your mother or your best friend waiting for blood?"
  - This creates compassion and urgency, motivating listeners to sign up.'''

ANS[P+"C1"] = r'''**INFORMATIVE SPEECH OUTLINE**

**Topic:** Three Keys to a Healthy Lifestyle

**Specific Purpose:** To inform my audience about three ways to lead a healthy lifestyle: balanced nutrition, regular exercise and enough sleep.

**A. INTRODUCTION**
- **I. Attention getter:** "How many of you skipped breakfast this morning, or went to bed after midnight last night?" This rhetorical question makes the audience reflect on their own habits.
- **II. Credibility and goodwill:** "As a member of the campus Health Club, I have attended workshops by nutritionists and fitness trainers. I know how busy student life is, so today I want to share simple habits that can help all of us feel better and study better."
- **III. Thesis statement:** A healthy lifestyle depends on balanced nutrition, regular exercise and adequate sleep.

**B. BODY**
- **I. Main idea 1: Eat a balanced diet.**
  - a. Include all food groups (vegetables, fruits, whole grains, protein and healthy fats) and drink enough water every day.
  - b. Limit junk food, sugary drinks and excessive salt. For example, choose fruit instead of a fizzy drink between classes.
- **II. Main idea 2: Exercise regularly.**
  - a. Health organisations such as the WHO recommend at least 150 minutes of moderate activity a week, about 30 minutes on 5 days.
  - b. Simple options for students: walk or cycle to campus, take the stairs, and join campus sports clubs or online workout videos.
- **III. Main idea 3: Get enough rest and sleep.**
  - a. Young adults generally need about 7–9 hours of sleep a night for memory, concentration and a strong immune system.
  - b. Keep a regular sleep schedule and avoid phones for an hour before bed. Take short breaks to manage stress during study.

**C. CONCLUSION**
- **I. Restatement of thesis:** A healthy lifestyle is built on balanced nutrition, regular exercise and enough sleep.
- **II. Summary:** Today we discussed eating a balanced diet, staying active for at least 30 minutes a day, and getting 7–9 hours of quality sleep.
- **III. Recommendation or opinion:** Start small: change one habit this week, such as drinking more water or walking to class. Small daily steps lead to a healthier and happier life.'''

# ---------- Nov 2025 ----------
P = "ds3005-2025-11-27#"
ANS[P+"B1(a)"] = r'''**Speaker's credibility** in the introduction is important because it tells the audience **why they should listen to and believe this speaker**.
- When the speaker shows their knowledge, experience or research on the topic, listeners see them as competent and trustworthy.
- They are then more likely to accept the information or arguments.'''

ANS[P+"B1(b)"] = r'''**Goodwill** in the introduction is important because it shows the audience that **the speaker cares about them and that the speech will benefit them**.
- This builds rapport and makes listeners feel respected.
- It reduces resistance, so the audience is willing and open to listen to the rest of the speech.'''

ANS[P+"B1(c)"] = r'''1. **Share relevant experience and credible sources (credibility).** For example: "I have been a member of the university athletics team for four years and I work part-time as a gym instructor. For this talk I have also used research from the World Health Organization."
   - This shows Ganesan is qualified to speak on exercise and that his information is reliable.

2. **Connect the benefits to the students' own needs (goodwill).** For example: "I know many of you feel tired and stressed during exam weeks. Just 20 minutes of exercise a day can improve your concentration, mood and sleep, so it can actually help your grades."
   - This shows he understands his audience and that the speech is for their benefit.

*(Also: greet and thank the audience warmly, smile and make eye contact, use inclusive words such as "we" and "us", and share a short personal story about how exercise helped him.)*'''

ANS[P+"B2(b)"] = r'''1. **Startling statistic, cited from a reliable source.** For example, the World Health Organization's figures on how many people tobacco kills each year.
   - *How it engages:* The shocking size of the problem grabs attention immediately and shows how serious smoking is. A cited source also builds credibility.

2. **Visualisation or rhetorical question.** "Imagine climbing just one flight of stairs and having to stop because you can't breathe. Is one cigarette worth that?"
   - *How it engages:* It makes the listener picture the consequences personally. This creates an emotional connection that motivates them to listen to the dangers.

*(Also suitable: a short true story of a smoker who developed lung disease; a quotation.)*'''

ANS[P+"C1"] = r'''**Persuasive speech outline (Monroe's Motivated Sequence)**

**Topic:** "Move for Life: Join the Campus Health Challenge"

**Specific Purpose:** To persuade my audience of university students to join our club's 30-day campus health campaign, the "Move for Life" challenge.

**A. INTRODUCTION**
- **Attention getter (strategy: rhetorical question and visualisation):** "How many of you sat for more than eight hours yesterday, in class, at your desk or scrolling on your phone? Imagine your body slowly paying the price for that every day."
  - This makes every listener think about their own lifestyle.
- **Credibility (strategy: show experience and reliable sources):** "As president of the Health and Wellness Club, I have organised fitness programmes for two years and worked with the university clinic. The facts I share today come from the World Health Organization and our clinic's doctors."
- **Goodwill (strategy: show the audience how they benefit):** "I know you are busy with assignments and exams. This campaign is designed to fit your timetable and help you feel more energetic and less stressed."
- **Thesis statement:** Every student should join the Move for Life campaign to build healthy habits for a better student life.

**B. BODY**
- **Need**
  - i. *Main idea:* Many students live unhealthy lifestyles that harm their health and studies.
  - ii. *Supporting details:* Long hours of sitting, fast food, skipped meals and late nights lead to weight gain, low energy, stress and poor concentration. Health organisations such as the WHO warn that physical inactivity raises the risk of heart disease and diabetes.
  - iii. *Example:* During last semester's exam period, the university clinic saw many students for stress, headaches and exhaustion.
- **Solution**
  - i. *Main idea:* The Move for Life campaign is a simple 30-day programme to build healthy habits.
  - ii. *Supporting details:*
    - Daily 20-minute group workouts at the sports hall at 7 a.m. or 5 p.m.
    - Free health screening (blood pressure and BMI) by the clinic.
    - Healthy meal tips with discounts at the cafeteria.
    - A mobile group chat to track steps and support each other.
  - iii. *Example:* Students can choose the session that fits their timetable. Last year's pilot group of 50 students reported better sleep and more energy after one month.
- **Visualization**
  - i. *Main idea:* Picture yourself after 30 days of healthy habits.
  - ii. *Supporting details:* You wake up with more energy, concentrate better in lectures, handle exam stress more calmly, and make new friends who share your goals. If you do nothing, tiredness and stress will continue to affect your grades and health.
  - iii. *Example:* Imagine finishing your final exams feeling fresh and confident, and celebrating with your new workout friends.

**C. CONCLUSION**
- **Restatement of thesis:** Joining the Move for Life campaign is an easy and effective way to build healthy habits for a better student life.
- **Call to action:** "Register today at the club booth in the student centre, or scan the QR code on our poster. The challenge starts next Monday, so bring a friend and take the first step towards a healthier you!"'''

# ---------- Feb 2026 ----------
P = "ds3005-2026-02-27#"
ANS[P+"B1(iii)"] = r'''Two attention-grabbing strategies for "Managing Child Obesity" (audience: parents):

1. **Startling statistic, from a reliable cited source.** For example, the World Health Organization's figures on how many children under five are overweight worldwide, followed by a local figure if one is available.
   - *Benefit:* The surprising numbers grab the parents' attention, show that child obesity is a serious and growing problem, and build the speaker's credibility through a reliable source.

2. **Rhetorical question or visualisation.** "When your child comes home from school, what do they reach for first: fruit, or a packet of chips and a sugary drink?" Or: "Imagine your child struggling to run and play with friends because of their weight."
   - *Benefit:* Each parent immediately thinks about their own child. This makes the topic personal and emotionally engaging, and motivates them to listen to the practical solutions.

*(Also suitable: a short true story about a child who improved their health; a relevant quotation.)*'''

ANS[P+"B2(i)"] = r'''1. **To clarify and simplify information.** Visual aids help the audience understand complex data or processes quickly.
   - *Example:* a pie chart showing how a family's monthly budget is spent is easier to understand than reading out all the numbers.

2. **To attract attention and improve memory.** Visuals make a speech more interesting and help listeners remember key points.
   - *Example:* a photo of a polluted river in a speech on water pollution captures attention and stays in the audience's memory.

*(Also: they increase the speaker's credibility and help reduce nervousness.)*'''

ANS[P+"B2(ii)"] = r'''1. **Live demonstration or screenshots of a banking app.** Show the steps to check a balance, transfer money or pay a bill.
   - *Why it is effective:* The audience sees how quick and convenient online banking is, so the advantage becomes concrete and easy to understand.

2. **Chart or graph.** For example, a bar chart comparing the time (and cost) of a bank transaction at the counter versus online, or a line graph of the growth in online banking users (cite the source).
   - *Why it is effective:* It presents evidence clearly at a glance and strengthens the speaker's argument.

3. **Infographic or PowerPoint slides.** Use icons to summarise the advantages: 24/7 access, saving time, lower fees, and security features such as OTP and two-factor authentication.
   - *Why it is effective:* It organises the key points visually, keeps the audience engaged and helps them remember the advantages.'''

# ---------- explicit aliases (same question, reworded or different marks) ----------
ALIAS["ds3005-2023-09-25#B1(a)"] = "ds3005-2023-05-17#B4(a)"
ALIAS["ds3005-2023-09-25#B2(a)"] = "ds3005-2023-05-17#B5(a)"
ALIAS["ds3005-2023-09-25#B2(b)"] = "ds3005-2023-05-17#B5(b)"
ALIAS["ds3005-2024-01-11#B2(a)"] = "ds3005-2023-05-17#B3(a)"
ALIAS["ds3005-2024-09-27#B3(a)"] = "ds3005-2023-09-25#B3(a)"
ALIAS["ds3005-2025-11-27#B2(a)"] = "ds3005-2025-05-27#B1(a)"
ALIAS["ds3005-2025-11-27#B3"] = "ds3005-2025-05-27#B4"
ALIAS["ds3005-2026-02-27#B3"] = "ds3005-2025-05-27#B4"
ALIAS["ds3005-2026-02-27#B1(i)"] = "ds3005-2025-11-27#B1(a)"
ALIAS["ds3005-2026-02-27#B1(ii)"] = "ds3005-2025-11-27#B1(b)"
