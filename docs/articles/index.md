---
title: Consolidated Articles
layout: default
---

# My Technical Articles

Every third day starting **2026-12-31**, I plan to connect three days of topics around one question, with an additional example or decision table.

{% assign article_pages = site.pages | where: "kind", "article" | sort: "date" | reverse %}
{% if article_pages.size > 0 %}
<ul>
{% for p in article_pages %}
  <li><strong>{{ p.date }}</strong> — <a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
{% endfor %}
</ul>
{% else %}
<p><em>My first article is scheduled for <strong>2026-12-31</strong>.</em></p>
{% endif %}
