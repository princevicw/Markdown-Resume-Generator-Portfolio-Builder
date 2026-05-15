# {{ data.name }}

**{{ data.title }}**

---

## Summary
{{ data.summary }}

---

## Skills
{% for skill in data.skills.split(",") %}
- {{ skill.strip() }}
{% endfor %}

---

## Projects
{% for project in data.projects.splitlines() %}
- {{ project }}
{% endfor %}
