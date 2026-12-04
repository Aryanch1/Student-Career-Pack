# STAR Story Worksheet

Interviewers ask "tell me about a time when..." and the STAR shape is how you
answer: **S**ituation, **T**ask, **A**ction, **R**esult. Prepare 4 to 6 stories
before interviews start. One strong story can answer several questions if you
adjust which part you emphasize.

## The prompts

**Situation** — Set the scene in two sentences. What was the project or team, and what went wrong or what was at stake?
**Task** — What was your specific responsibility? Say "I", not "we", for this part.
**Action** — The steps you personally took, in order. This is the longest part. Name the tools, the decision, and the trade off.
**Result** — How it ended, with a number if you have one. What did you learn, in one line?

Questions each story can answer: a hard bug, a conflict with a teammate, a deadline
save, a failure and what changed, learning something fast, leading without a title.

## Filled example

**Question it answers:** "Tell me about a difficult bug you solved."

- **Situation:** Two days before our class project demo, the task app my three person team built started losing tasks whenever two users edited at the same time. The demo was 30 percent of our grade.
- **Task:** I owned the backend, so finding and fixing the data loss was my job, without slipping the deadline.
- **Action:** I reproduced the bug with two browser sessions, added logging around the save endpoint, and found both sessions were reading the same task list and overwriting each other. I changed the save to update one task at a time with a version check, and added a small retry when versions clashed. Then I wrote a test that simulated the clash so it could not come back quietly.
- **Result:** The demo ran clean with the whole class testing at once. We scored in the top group, and I kept the habit of writing a failing test before fixing any bug.

## Your stories

### Story 1: [short title, e.g. "The demo day data loss"]

- **Situation:**
- **Task:**
- **Action:**
- **Result:**
- **Questions it can answer:**

### Story 2: [short title]

- **Situation:**
- **Task:**
- **Action:**
- **Result:**
- **Questions it can answer:**

### Story 3: [short title]

- **Situation:**
- **Task:**
- **Action:**
- **Result:**
- **Questions it can answer:**

### Story 4: [short title]

- **Situation:**
- **Task:**
- **Action:**
- **Result:**
- **Questions it can answer:**

## Quick self check

- Can you tell each story in about two minutes?
- Does every Action section say what *you* did, not the team?
- Does every Result have a number or a clear outcome?
- Do you have at least one story where something went wrong and you recovered?
