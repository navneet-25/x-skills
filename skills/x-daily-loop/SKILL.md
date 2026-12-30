---
name: x-daily-loop
description: Run the full X day: niche scan, yesterday's result, today's post draft, reply targets, short report.
---

# X Daily Loop

1. `memory/profile.md`, `config.yaml` aur `memory/log.md` ke pichhle 14 din padho.
2. Scan: niche ke bade aur apne size ke account dekho. Browser, Apify ya owner ke diye numbers, jo route config mein hai. Har daave ke saath source rakho.
3. Kal ke post ka result ek line mein: views, replies, bookmarks, aur seekh.
4. Aaj ka ek post `x-post-writer` se draft karo, `x-humanizer` se check karo.
5. `x-reply-drafter` se 5 se 10 reply targets aur unke draft banao.
6. Report do: scan ki 3 baatein, aaj ka draft, reply targets, kal ki ek try.
7. Approval rule follow karo. Post ho jaye to log mein likho.
