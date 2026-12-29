---
title: HashiCorp Terraform Associate (004)
layout: default
---

# HashiCorp Certified: Terraform Associate (004) (Primary Track)

- **My plan:** This is my primary certification, with a target exam date of **March 26, 2027** (alternate Mar 28).
- **Tested Version:** Terraform 1.12 (including HCP Terraform concepts).
- **Objectives I need to study (T1–T8):**
  - **T1:** Understand Infrastructure as Code (IaC) concepts
  - **T2:** Understand Terraform's purpose (vs other IaC)
  - **T3:** Understand Terraform basics
  - **T4:** Use Terraform outside of core workflow (incl. 004 additions: `depends_on`/`create_before_destroy`, custom validation conditions, ephemeral values & write-only arguments)
  - **T5:** Interact with Terraform modules
  - **T6:** Use the core Terraform workflow
  - **T7:** Implement and maintain state
  - **T8:** Understand HCP Terraform capabilities (incl. 004 addition: workspaces & projects)

## My Terraform Notes

{% assign tf_pages = site.pages | where: "kind", "daily" | where: "certification", "Terraform Associate (004)" | sort: "date" | reverse %}
{% if tf_pages.size > 0 %}
<ul>
{% for p in tf_pages %}
  <li><strong>{{ p.date }}</strong> — <a href="{{ p.url | relative_url }}">{{ p.title }}</a> {% if p.day_status %}<span class="badge badge-done">{{ p.day_status }}</span>{% endif %}</li>
{% endfor %}
</ul>
{% else %}
<p><em>I plan to start my dedicated Terraform notes on <strong>2027-02-23</strong> (or earlier if I defer ACE). See the <a href="{{ '/daily/2026/12/2026-12-29.html' | relative_url }}">2026-12-29 Baseline Overview</a> for the Terraform 004 domain map.</em></p>
{% endif %}
