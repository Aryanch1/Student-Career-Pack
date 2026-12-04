# Student Career Pack

A practical toolkit for students and first time job seekers who are preparing for
Software Engineer, Backend Engineer, AI Engineer, or Data roles. It turns "I have
eight weeks, what do I do?" into a concrete week by week plan, ships the templates
you need along the way, and tracks your progress as you go.

Everything runs offline with the Python 3 standard library only. No accounts, no
API keys, no network.

## Who it helps

- Students in their final year who need a plan, not a pile of bookmarks
- Recent graduates applying for their first engineering role
- Career switchers who can study a fixed number of hours a day and want those
  hours allocated sensibly: DSA, one real project track, resume, then applications

## Install

You need Python 3.9 or newer. There is nothing to install:

```
git clone <this repo>
cd student-career-pack
python plan.py --help
```

## How to use

### 1. Generate your plan

```
python plan.py --weeks 8 --hours 2 --role backend --level beginner --out plan.md
```

- `--weeks` how many weeks you have (at least 3)
- `--hours` study hours per day (at least 1, fractions like 1.5 are fine)
- `--role` one of `software`, `backend`, `ai`, `data`
- `--level` one of `beginner`, `intermediate`

The output is a clean markdown file you can keep in any notes app. The same
inputs always produce the same plan, so regenerating is safe.

### 2. Work the plan, week by week

Each week tells you the DSA pattern to study, how many problems to solve, what
to build, and exactly how to split each day. The first week of the sample plan
in `examples/sample_plan.md` (8 weeks, 2 hours a day, backend, beginner) reads:

> ## Week 1: Arrays + Project Build
>
> **Pattern focus:** Arrays — hash maps, prefix sums, Kadane's algorithm
> **Problem target:** 9 problems (Easy 70% / Medium 30%), write down the pattern idea after each one
> **Project:** REST API Service with a Database — Layered API (routes, services, repositories), SQL database, tests
> **Milestone:** Finish the Arrays problem target and project step 1 of 4: Design the schema and build CRUD endpoints with validation
>
> **Daily split (2h per day):**
> - DSA practice: 1h
> - Project build: 0.75h
> - Revision and notes: 0.25h

### 3. Track your progress

```
python track.py plan.md --done 1,2     # mark weeks 1 and 2 as done
python track.py plan.md                # see what remains and the next milestone
```

Progress is stored in `plan.md.progress.json` next to your plan, so each plan
file keeps its own progress.

### 4. Use the templates when the plan calls for them

| Template | What it is for |
|---|---|
| `templates/resume_template.md` | A one page resume with guidance on every section |
| `templates/star_worksheet.md` | Prepare behavioral stories, with prompts and a filled example |
| `templates/referral_message.md` | Ask for a referral in a way that takes the other person two minutes |
| `templates/cold_outreach.md` | First messages to alumni, engineers, and recruiters, with a filled example |
| `templates/interview_checklist.md` | The night before, the morning of, during, and after an interview |

## How it works

1. **Profile in.** You give four facts: weeks available, hours per day, target
   role, and current level.
2. **Phases are laid out.** The plan is split into three phases: skill building
   (most weeks), one resume and LinkedIn week, and a final applications and
   interview stretch. Short plans compress the same phases rather than dropping
   any of them.
3. **DSA rotates by pattern.** Skill weeks cycle through eleven patterns:
   arrays, strings, two pointers, sliding window, binary search, stacks and
   queues, linked lists, trees, graphs, heaps, and dynamic programming basics.
   Each week sets a problem target sized by your daily DSA time and level, with
   a difficulty mix (beginners lean Easy, intermediates lean Medium).
4. **Projects match the role.** Skill weeks are split into two project phases
   with concrete build steps. Backend plans build API and database projects,
   AI plans build a RAG tool and an agent workflow, software plans build full
   stack apps, and data plans build an analysis project and a dashboard.
5. **Every day adds up.** Each week type has a daily split (for example skill
   weeks: 50% DSA, 35% project, 15% revision). The splits are rounded to
   quarter hours and corrected so they always sum to exactly the hours you gave.
6. **The tracker reads the plan back.** `track.py` parses the week headings and
   milestones out of the generated markdown, records finished weeks in a JSON
   file, and reports the remaining weeks plus the next milestone.

## Project structure

```
student-career-pack/
├── plan.py                  # CLI: generate a plan
├── plangen.py               # plan data (patterns, projects, splits) and generation
├── track.py                 # CLI: mark weeks done, see what remains
├── templates/
│   ├── resume_template.md
│   ├── star_worksheet.md
│   ├── referral_message.md
│   ├── cold_outreach.md
│   └── interview_checklist.md
├── examples/
│   └── sample_plan.md       # a real generated plan (backend, 8 weeks, beginner)
├── tests/
│   └── test_pack.py         # run: python -m unittest discover -s tests
└── LICENSE
```

## Tests

```
python -m unittest discover -s tests
```

The suite covers plan generation for different roles and levels, daily splits
summing to the requested hours, tracker marking and reporting, and the presence
and substance of every template.

## License

MIT. Copyright (c) 2026 Aryanmouli Cherupalli.
