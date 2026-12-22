def outline(topic_line):
    return topic_line + """

Create an outline for your speech with numerical points. Use the outline below as your guide.

SPECIFIC PURPOSE : To ________ (1 mark)

INTRODUCTION
A. Attention getter : (explain how you use the attention getter) (3 marks)
B. Credibility : ________ (2 marks)
C. Goodwill : ________ (2 marks)
D. Thesis statement : ________ (2 marks)
E. Preview of Main Points : 1. ____ (2 marks)  2. ____ (2 marks)  3. ____ (2 marks)

BODY
Main Points (note: provide 3 main points) and supporting details: (1 mark for each main point) (3 marks for each supporting detail)
(Example)
1. Main Point 1: ____  Supporting details: a. ____ b. ____
2. Main Point 2: ____  Supporting details: a. ____ b. ____
3. Main Point 3: ____  Supporting details: a. ____ b. ____
*(4 marks x 3 for main points and supporting details = 12 marks)

CONCLUSION
Restatement of thesis statement : ________ (1 mark)
Advice, solution or recommendation: ________ (1 mark)"""

PERSUASIVE_GRID = """Create a suitable campaign and write AN OUTLINE for your persuasive speech. DO NOT WRITE AN ESSAY. Use the guideline below.

Topic : ________ (1 MARK)
Specific Purpose : ________ (1 MARK)
A INTRODUCTION
Attention getter : (Explain the strategy of your attention getter) (2 MARKS)
Credibility : (Explain the strategy to create credibility in your speech) (2 MARKS)
Goodwill : (Explain the strategy to create goodwill in your speech) (2 MARKS)
Thesis Statement : ________ (1 MARK)
B BODY
Need : i. (main idea) ii. (supporting details, explanation) iii. (specific or relatable examples) (4 MARKS)
Solution : i. (main idea) ii. (supporting details, explanation) iii. (specific or relatable examples) (4 MARKS)
Visualization : i. (main idea) ii. (supporting details, explanation) iii. (specific or relatable examples) (4 MARKS)
C CONCLUSION
Restatement of thesis statement : ________ (1 MARK)
Call to action : ________ (2 MARKS)
Language (grammar, vocabulary, format, coherence) (6 MARKS)
TOTAL (30 MARKS)"""
def persuasive(scenario):
    return scenario + "\n\n" + PERSUASIVE_GRID

INFORMATIVE_GRID = """Create an outline for your informative speech. Use the outline below as your guide.

Topic : ________ (1 mark)
Specific Purpose : ________ (1 mark)
A. INTRODUCTION
Attention getter : (explain the strategy of your attention getter) (2 marks)
Credibility : (explain the strategy to create credibility in your speech) (2 marks)
Goodwill : (explain the strategy to create goodwill in your speech) (2 marks)
Thesis Statement : ________ (1 mark)
B. BODY
Main Idea 1 : (main idea + supporting details + specific or relatable examples) (4 marks)
Main Idea 2 : (main idea + supporting details + specific or relatable examples) (4 marks)
Main Idea 3 : (main idea + supporting details + specific or relatable examples) (4 marks)
C. CONCLUSION
Restatement of thesis statement : ________ (1 mark)
Opinion / advice : ________ (2 marks)
Allocation of marks for language (grammar, vocabulary, format, coherence) (6 marks)
TOTAL (30 MARKS)"""
def informative(scenario):
    return scenario + "\n\n" + INFORMATIVE_GRID

SIMPLE_INFORMATIVE = """INFORMATIVE SPEECH OUTLINE
Topic:
Specific Purpose:
A. INTRODUCTION
I. Attention getter
II. Credibility and goodwill
III. Thesis statement
B. BODY
I. Main Idea 1 — a. Supporting Details  b. Supporting Details
II. Main Idea 2 — a. Supporting Details  b. Supporting Details
III. Main Idea 3 — a. Supporting Details  b. Supporting Details
C. CONCLUSION
I. Restatement of Thesis Statement
II. Summary
III. Recommendation or opinion"""
