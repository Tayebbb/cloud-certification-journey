---
title: My Daily Notes
layout: default
---

# My Daily Study Journal

My journal entries for each day of my 93-day study plan (`2026-12-29` to `2027-03-31`, Asia/Dhaka).

{% assign daily_pages = site.pages | where: "kind", "daily" | sort: "date" | reverse %}
{% if daily_pages.size > 0 %}
<table>
  <thead>
    <tr>
      <th>Date</th>
      <th>Track</th>
      <th>Title</th>
      <th>Status</th>
    </tr>
  </thead>
  <tbody>
  {% for p in daily_pages %}
    <tr>
      <td><code>{{ p.date }}</code></td>
      <td>{{ p.certification }}</td>
      <td><a href="{{ p.url | relative_url }}">{{ p.title }}</a></td>
      <td>{% if p.day_status %}{{ p.day_status }}{% endif %}</td>
    </tr>
  {% endfor %}
  </tbody>
</table>
{% else %}
<p>No daily lessons published yet.</p>
{% endif %}
