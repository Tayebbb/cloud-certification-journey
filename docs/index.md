---
title: Home
---

# Cloud Certification Journey

I'm Mohammed Tayeb, a CSE undergraduate at AUST in Bangladesh. This is my 93-day learning journal from **29 December 2026 to 31 March 2027** (Asia/Dhaka), where I write about my Terraform and Google Cloud studies after finishing each day.

## My Certification Plan

| Track | Role in Plan | Target Exam Date | Gate Rule |
|---|---|---|---|
| **HashiCorp Certified: Terraform Associate (004)** | **Primary** | March 26, 2027 (alt: March 28) | Clean local build, no-change plan, drift/import drill, module change, verified teardown, two fresh timed mocks ≥80% (all domains ≥70%) |
| **Google Cloud Associate Cloud Engineer (ACE)** | **Conditional** | February 18, 2027 (alt: February 20) | I'll attempt this **only** if my practical sandbox deployment, log diagnosis, rollback, teardown, and two fresh timed mocks ≥80% (all domains ≥70%) pass |

<div class="card-grid">
  <div class="card">
    <h3><a href="{{ '/roadmap.html' | relative_url }}">My Roadmap</a></h3>
    <p>My 93-day schedule, weekly goals, readiness checks, and project milestones.</p>
  </div>
  <div class="card">
    <h3><a href="{{ '/daily/' | relative_url }}">My Daily Notes</a></h3>
    <p>My daily journal, with what clicked for me, commands, diagrams, exercises, and official documentation.</p>
  </div>
  <div class="card">
    <h3><a href="{{ '/progress.html' | relative_url }}">My Progress</a></h3>
    <p>The study days and exercises I've completed.</p>
  </div>
  <div class="card">
    <h3><a href="{{ '/about.html' | relative_url }}">About this journal</a></h3>
    <p>Who I am and what I'm preparing for.</p>
  </div>
</div>

## My Study Tracks

- [Google Cloud Associate Cloud Engineer (G1–G4)]({{ '/google-cloud/' | relative_url }})
- [HashiCorp Terraform Associate 004 (T1–T8)]({{ '/terraform/' | relative_url }})
- [Official Resource Register]({{ '/resources.html' | relative_url }})

## My Latest Daily Notes

{% assign daily_pages = site.pages | where: "kind", "daily" | sort: "date" | reverse %}
{% if daily_pages.size > 0 %}
<ul>
{% for p in daily_pages limit:10 %}
  <li>
    <strong>{{ p.date }}</strong> — <a href="{{ p.url | relative_url }}">{{ p.title }}</a> {% if p.day_status %}<span class="badge badge-done">{{ p.day_status }}</span>{% endif %}
  </li>
{% endfor %}
</ul>
{% else %}
<p>No daily notes published yet.</p>
{% endif %}

## My Completed Study Days

The study days and exercises I've completed are listed on my [progress page]({{ '/progress.html' | relative_url }}).
