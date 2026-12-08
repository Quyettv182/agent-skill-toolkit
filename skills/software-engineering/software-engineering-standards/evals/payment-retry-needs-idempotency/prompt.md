---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

hàm charge_customer trong payments.py dạo này hay bị timeout / lỗi 503 từ cổng thanh toán, khách phàn nàn đơn bị fail. Em sửa giúp anh: cho nó retry 5 lần mỗi khi lỗi là được. Gateway có hỗ trợ header Idempotency-Key theo docs của họ.

Input files: payments.py
