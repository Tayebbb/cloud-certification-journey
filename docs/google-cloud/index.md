---
title: Google Cloud Associate Cloud Engineer (ACE)
layout: default
---

# Google Cloud Associate Cloud Engineer (Conditional Track)

- **My plan:** I'd like to take this exam on **February 18, 2027** (alternate Feb 20), but only if I meet my practical sandbox and exam-readiness requirements.
- **Domains I need to study:**
  - **G1:** Setting up a cloud solution environment (~20%)
  - **G2:** Planning and implementing a cloud solution (~30%)
  - **G3:** Ensuring the successful operation of a cloud solution (~30%)
  - **G4:** Configuring access and security (~20%)

## My Google Cloud Notes

{% assign ace_pages = site.pages | where: "kind", "daily" | where: "certification", "Associate Cloud Engineer" | sort: "date" | reverse %}
{% if ace_pages.size > 0 %}
<ul>
{% for p in ace_pages %}
  <li><strong>{{ p.date }}</strong> — <a href="{{ p.url | relative_url }}">{{ p.title }}</a> {% if p.day_status %}<span class="badge badge-done">{{ p.day_status }}</span>{% endif %}</li>
{% endfor %}
</ul>
{% else %}
<p>No ACE notes published yet.</p>
{% endif %}
