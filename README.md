# x-skills

Ek portable X (Twitter) management setup. Ek hi pack teen jagah chalta hai:

1. Muse ki side chat mein, jahan account browser se login hai.
2. OpenBot ke agent mein, Link Pilot ki tarah: skill files plus system prompt plus daily schedule.
3. Claude Code ya Codex mein, skill folder ki tarah.

Boss ko dena ho to poora folder ya `x-skills.zip` bhej do. Isme kisi ka personal data, password, token ya account detail nahi hai. Har banda apna `memory/profile.md` bharta hai.

## Pack mein kya hai

- `SYSTEM-PROMPT.md` : agent ka system prompt, copy paste ke liye ready.
- `SKILL.md` : master skill. Agent pehle ye padhta hai.
- `skills/` : 10 chhoti skills, har kaam ke liye alag.
- `references/` : voice rules, hook formulas, operating rules, publishing routes.
- `memory/` : profile, story bank, log aur plan ke khaali templates.
- `adapters/` : Muse, OpenBot aur Claude Code ke liye alag setup notes.
- `scripts/xcheck.py` : post ki length X ke hisaab se check karne wala chhota tool. Python 3, koi dependency nahi.
- `config.example.yaml` : settings ki misaal. Asli file `config.yaml` naam se banao.

## Teen minute mein shuru karo

1. `memory/profile.md` bharo: handle, niche, audience, goal, voice.
2. `config.yaml` banao `config.example.yaml` se. Publishing route chuno: `browser`, `publora`, `manual` ya `api`.
3. Apne agent ko `SYSTEM-PROMPT.md` do aur `SKILL.md` padhne ko kaho.
4. Pehla command: "x-skills, aaj ka din chalao." Agent niche scan, ek post draft, reply targets aur kal ka plan dega. Post tabhi hoga jab tum haan bologe, jab tak tum config mein approval band na karo.

## Approval rule, saaf shabdon mein

Default setting `approval: required` hai. Matlab draft pehle, post tumhare haan ke baad.
Agar tum chahte ho agent khud post kare, config mein `approval: auto` karo. Ye tumhara faisla hai, lekin jaan lo: X par bina dekhe roz auto post aur auto reply se account par spam ka risk badhta hai. Reply aur DM ke liye auto kabhi mat rakho.

## Paisa kahan lag sakta hai

- Draft, plan, reply, profile: free. Koi API key nahi chahiye.
- Niche ka real data padhna ho to Apify jaisi scraping service lag sakti hai, takreeban $0.15 per 1,000 tweets. Bina iske agent browser se ya tumhare diye numbers se kaam karega.
- Auto publish ke liye Publora ya X API lag sakta hai, dono paid ho sakte hain. Browser route free hai jahan account pehle se login ho.

## Credit aur license

Ye pack original hai, Muse ne banaya hai. Structure ka idea sergebulaev ke linkedin-skills aur x-skills packs se liya gaya hai, jo MIT license par hain. Unka code is pack mein copy nahi kiya gaya.
