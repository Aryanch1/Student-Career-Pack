"""Plan generation logic for the Student Career Pack.

The plan is built from structured data: a rotation of DSA patterns, project
tracks matched to the target role, and fixed daily time splits per week type.
Generation is deterministic: the same inputs always produce the same plan.
"""

PATTERNS = [
    ("Arrays", "hash maps, prefix sums, Kadane's algorithm"),
    ("Strings", "palindromes, anagrams, substring search"),
    ("Two Pointers", "pair sums, removing duplicates, container problems"),
    ("Sliding Window", "longest substring, minimum window, fixed and variable windows"),
    ("Binary Search", "rotated arrays, search on the answer, first and last occurrence"),
    ("Stacks and Queues", "valid parentheses, monotonic stack, queue built from stacks"),
    ("Linked Lists", "reversal, cycle detection, merging, fast and slow pointers"),
    ("Trees", "traversals, depth and diameter, lowest common ancestor"),
    ("Graphs", "BFS, DFS, island counting, topological sort"),
    ("Heaps", "top K elements, merge K lists, streaming median"),
    ("Dynamic Programming Basics", "climbing stairs, house robber, 0/1 knapsack, longest increasing subsequence"),
]

PROJECTS = {
    "software": [
        {
            "title": "Full Stack Task Manager",
            "stack": "A web frontend, a REST API, and a database, deployed live",
            "steps": [
                "Set up the project skeleton: frontend page, API server, database schema",
                "Build the core flow end to end: create, list, update, and delete tasks",
                "Add user accounts: sign up, log in, and per-user task lists",
                "Polish and deploy: input validation, error states, live URL in the README",
            ],
        },
        {
            "title": "Full Stack Community Board",
            "stack": "Posts, comments, likes, and search, with a clean responsive UI",
            "steps": [
                "Design the data model for posts, comments, and users; seed sample data",
                "Build posting and commenting with pagination and search",
                "Add likes, profiles, and a simple moderation view",
                "Deploy, write the case study README, and record a short demo",
            ],
        },
    ],
    "backend": [
        {
            "title": "REST API Service with a Database",
            "stack": "Layered API (routes, services, repositories), SQL database, tests",
            "steps": [
                "Design the schema and build CRUD endpoints with validation",
                "Add authentication with hashed passwords and token based sessions",
                "Add pagination, filtering, and consistent error responses",
                "Write API tests and a README with setup and example requests",
            ],
        },
        {
            "title": "API Platform: Caching, Jobs, and Deployment",
            "stack": "Redis style caching, a background job queue, Docker, CI checks",
            "steps": [
                "Profile the first project or a fresh API and add caching where reads are hot",
                "Move slow work (emails, reports) into a background job queue with retries",
                "Containerize the service and add a CI pipeline that runs the tests",
                "Deploy, add basic logging and health checks, document the architecture",
            ],
        },
    ],
    "ai": [
        {
            "title": "RAG Document Q&A Tool",
            "stack": "Chunking, embeddings or TF-IDF retrieval, cited answers, small eval set",
            "steps": [
                "Build the ingestion pipeline: load documents, chunk them, build the index",
                "Add retrieval with similarity search and answers that cite their sources",
                "Create a 20 question eval set and measure how often retrieval finds the right chunk",
                "Package it as a CLI or small web app with a README explaining the design",
            ],
        },
        {
            "title": "Multi-Step AI Agent Workflow",
            "stack": "A planner, tool using steps, and a reviewer loop, with logging",
            "steps": [
                "Define the task the agent solves and the tools it may call",
                "Build the step loop: plan, act with a tool, observe the result, adjust",
                "Add a review step that checks the output and requests one revision pass",
                "Log every run, compare outcomes on 10 test tasks, and document failure cases",
            ],
        },
    ],
    "data": [
        {
            "title": "Data Cleaning and SQL Analysis",
            "stack": "Python notebooks or scripts, SQL queries, one real public dataset",
            "steps": [
                "Pick a public dataset and write down 5 questions worth answering",
                "Clean the data: missing values, duplicates, wrong types, outliers",
                "Answer the questions with SQL: joins, grouping, window functions",
                "Summarize findings in a short report with charts and the queries used",
            ],
        },
        {
            "title": "Dashboard and ML Basics Project",
            "stack": "A small dashboard plus one trained baseline model with honest metrics",
            "steps": [
                "Build a dashboard that shows the key numbers from your analysis project",
                "Train a baseline model (for example regression or a decision tree) on a clean dataset",
                "Evaluate honestly: train/test split, baseline comparison, error examples",
                "Write up what the model can and cannot do, and deploy the dashboard",
            ],
        },
    ],
}

ROLE_NAMES = {
    "software": "Software Engineer",
    "backend": "Backend Engineer",
    "ai": "AI Engineer",
    "data": "Data Roles",
}

# Daily time splits per week type, as (label, fraction of the day).
SPLITS = {
    "core": [("DSA practice", 0.50), ("Project build", 0.35), ("Revision and notes", 0.15)],
    "resume": [("Resume building", 0.50), ("LinkedIn profile", 0.30), ("DSA maintenance", 0.20)],
    "apps": [("Applications", 0.40), ("Interview prep and mocks", 0.40), ("Networking and follow-ups", 0.20)],
}

DIFFICULTY_MIX = {
    "beginner": "Easy 70% / Medium 30%",
    "intermediate": "Easy 30% / Medium 60% / Hard 10%",
}

PROBLEMS_PER_HOUR = {"beginner": 1.5, "intermediate": 2.0}

STUDY_DAYS = 6


def split_hours(hours, week_type):
    """Split the daily hours for a week type into (label, hours) pairs.

    Values are rounded to the nearest quarter hour and the residual is given
    to the largest block, so the parts always add up to exactly `hours`.
    """
    raw = [(label, hours * frac) for label, frac in SPLITS[week_type]]
    rounded = [(label, round(v * 4) / 4) for label, v in raw]
    residual = round(hours - sum(v for _, v in rounded), 2)
    if rounded:
        idx = max(range(len(rounded)), key=lambda i: rounded[i][1])
        label, value = rounded[idx]
        rounded[idx] = (label, round(value + residual, 2))
    return rounded


def phase_layout(weeks):
    """Return (core_weeks, resume_week, app_weeks) as lists of week numbers."""
    if weeks >= 6:
        core = list(range(1, weeks - 2))
        return core, weeks - 2, [weeks - 1, weeks]
    if weeks >= 4:
        core = list(range(1, weeks - 1))
        return core, weeks - 1, [weeks]
    # weeks == 3
    return [1], 2, [3]


def _fmt_hours(value):
    return f"{value:g}"


def generate_plan(weeks, hours, role, level):
    """Generate the full preparation plan as a markdown string."""
    if role not in PROJECTS:
        raise ValueError(f"unknown role: {role}")
    if level not in DIFFICULTY_MIX:
        raise ValueError(f"unknown level: {level}")
    if weeks < 3:
        raise ValueError("a plan needs at least 3 weeks")
    if hours < 1:
        raise ValueError("hours per day must be at least 1")

    core, resume_week, app_weeks = phase_layout(weeks)
    projects = PROJECTS[role]
    half = (len(core) + 1) // 2
    project_of_week = {}
    for pos, wk in enumerate(core):
        project_of_week[wk] = 0 if pos < half else 1
    phase_positions = {0: [], 1: []}
    for pos, wk in enumerate(core):
        phase_positions[project_of_week[wk]].append(pos)

    lines = []
    lines.append(f"# Career Preparation Plan: {ROLE_NAMES[role]}")
    lines.append("")
    lines.append(f"- **Target role:** {ROLE_NAMES[role]}")
    lines.append(f"- **Current level:** {level}")
    lines.append(f"- **Duration:** {weeks} weeks, {STUDY_DAYS} study days a week")
    lines.append(f"- **Time budget:** {_fmt_hours(hours)} hours per study day")
    lines.append("")
    lines.append("## How this plan is organized")
    lines.append("")
    lines.append(
        f"Weeks {core[0]}-{core[-1]} build skill: one DSA pattern per week plus a "
        f"project build matched to the {ROLE_NAMES[role]} role. "
        f"Week {resume_week} is for the resume and LinkedIn profile. "
        f"The final stretch (weeks {app_weeks[0]}-{app_weeks[-1]}) is applications "
        "and interview practice. Mark weeks done with the tracker: "
        "`python track.py <this file> --done 1,2`."
    )
    lines.append("")

    for wk in range(1, weeks + 1):
        if wk in project_of_week:
            week_type = "core"
        elif wk == resume_week:
            week_type = "resume"
        else:
            week_type = "apps"
        split = split_hours(hours, week_type)
        split_map = dict(split)

        lines.append("---")
        lines.append("")
        if week_type == "core":
            pattern, subtopics = PATTERNS[(wk - 1) % len(PATTERNS)]
            project = projects[project_of_week[wk]]
            lines.append(f"## Week {wk}: {pattern} + Project Build")
            lines.append("")
            lines.append(f"**Pattern focus:** {pattern} — {subtopics}")
            dsa_hours = split_map.get("DSA practice", 0)
            target = int(round(dsa_hours * STUDY_DAYS * PROBLEMS_PER_HOUR[level]))
            lines.append(
                f"**Problem target:** {target} problems ({DIFFICULTY_MIX[level]}), "
                "write down the pattern idea after each one"
            )
            phase_list = [w for w in core if project_of_week[w] == project_of_week[wk]]
            pos_in_phase = phase_list.index(wk)
            steps = project["steps"]
            step_idx = min(len(steps) - 1, pos_in_phase * len(steps) // len(phase_list))
            step = steps[step_idx]
            lines.append(f"**Project:** {project['title']} — {project['stack']}")
            lines.append(f"**Milestone:** Finish the {pattern} problem target and project step {step_idx + 1} of {len(steps)}: {step}")
            lines.append("")
            lines.append(f"**Daily split ({_fmt_hours(hours)}h per day):**")
            for label, value in split:
                lines.append(f"- {label}: {_fmt_hours(value)}h")
            lines.append("")
            lines.append("**Tasks:**")
            lines.append(f"- [ ] Solve the {pattern} set; redo every missed problem the next day")
            lines.append(f"- [ ] Project step: {step}")
            lines.append("- [ ] End of week: update your notes with one page per pattern idea")
        elif week_type == "resume":
            lines.append(f"## Week {wk}: Resume and LinkedIn")
            lines.append("")
            lines.append("**Focus:** Turn the project work from the earlier weeks into a one page resume and a complete LinkedIn profile.")
            dsa_hours = split_map.get("DSA maintenance", 0)
            target = int(round(dsa_hours * STUDY_DAYS * PROBLEMS_PER_HOUR[level]))
            lines.append(f"**Problem target:** {target} maintenance problems (mixed patterns, timed)")
            lines.append("**Milestone:** Resume finished and reviewed, LinkedIn profile complete, two STAR stories written")
            lines.append("")
            lines.append(f"**Daily split ({_fmt_hours(hours)}h per day):**")
            for label, value in split:
                lines.append(f"- {label}: {_fmt_hours(value)}h")
            lines.append("")
            lines.append("**Tasks:**")
            lines.append("- [ ] Build the one page resume from templates/resume_template.md, one bullet per real achievement with its metric")
            lines.append("- [ ] Fill the LinkedIn headline, About, experience, skills, and Featured links to your projects")
            lines.append("- [ ] Write two STAR stories using templates/star_worksheet.md")
            lines.append("- [ ] Ask one person to review the resume and fix what they stumble on")
        else:
            final = wk == weeks
            lines.append(f"## Week {wk}: Applications and Interviews")
            lines.append("")
            lines.append("**Focus:** Apply in focused batches, keep DSA warm, and practice interviews out loud.")
            lines.append(
                "**Milestone:** "
                + (
                    "Apply to 15 more roles, finish 2 mock interviews, review replies and adjust targets"
                    if final
                    else "Apply to 15 roles, finish 2 mock interviews, send 5 referral or outreach messages"
                )
            )
            lines.append("")
            lines.append(f"**Daily split ({_fmt_hours(hours)}h per day):**")
            for label, value in split:
                lines.append(f"- {label}: {_fmt_hours(value)}h")
            lines.append("")
            lines.append("**Tasks:**")
            lines.append("- [ ] Apply to 15 roles that match your level; tailor the resume summary per role")
            lines.append("- [ ] Two mock interviews: one DSA, one project deep dive")
            lines.append("- [ ] Use templates/referral_message.md and templates/cold_outreach.md for outreach")
            lines.append("- [ ] Before any real interview, run through templates/interview_checklist.md")
        lines.append("")

    lines.append("---")
    lines.append("")
    lines.append("## Finish line")
    lines.append("")
    lines.append(
        "By the end of this plan you should have: the DSA patterns covered with notes, "
        f"{len(projects)} finished projects for the {ROLE_NAMES[role]} role, a one page "
        "resume, a complete LinkedIn profile, written STAR stories, and live applications "
        "with interview practice done. Keep the tracker updated and repeat the final "
        "two weeks while replies come in."
    )
    lines.append("")
    return "\n".join(lines)
