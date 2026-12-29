---
title: My Progress
---

# My Progress

Here are the study days and exercises I've completed. I don't share my diagnostic, mock, or exam scores here.

## Summary

| Metric | Count | Notes |
|---|---:|---|
| Days in my study plan | 93 | Scheduled from 2026-12-29 through 2027-03-31 (Asia/Dhaka) |
| Completed study days | {% assign done = site.pages | where: "kind", "daily" | where: "day_status", "Done" | sort: "date" | reverse %}{{ done.size }} | Each entry describes the day's topic and exercise |

## Completed Study Days

{% if done.size > 0 %}
<ul>
{% for p in done %}
  <li><strong>{{ p.date }}</strong> — <a href="{{ p.url | relative_url }}">{{ p.title }}</a> <span class="badge badge-done">Done</span></li>
{% endfor %}
</ul>
{% else %}
<p>No completed study days yet.</p>
{% endif %}

## My Exam Plans

| Exam | My Plan | Status |
|---|---|---|
| HashiCorp Certified: Terraform Associate (004) | Primary (Target: 2027-03-26) | Not booked |
| Google Cloud Associate Cloud Engineer | Conditional (Target: 2027-02-18) | Not booked |

## Additional Records

Any further records I choose to share will be listed in my [evidence index]({{ '/evidence-index.html' | relative_url }}).
