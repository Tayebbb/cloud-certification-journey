---
title: Weekly Reports
layout: default
---

# My Weekly Reviews

Every Sunday starting **2027-01-03**, I'll review the week's topics and any labs I've completed, and I'll add a final review on March 31.

{% assign weekly_pages = site.pages | where: "kind", "weekly" | sort: "date" | reverse %}
{% if weekly_pages.size > 0 %}
<ul>
{% for p in weekly_pages %}
  <li><strong>{{ p.date }}</strong> — <a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
{% endfor %}
</ul>
{% else %}
<p><em>My first weekly review is scheduled for <strong>2027-01-03</strong>.</em></p>
{% endif %}
