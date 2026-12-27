# 4. লাইনটা

প্রতিটা station একটা কাজ করে, আর এমন কিছু হাতে তুলে দেয় যেটা পরের station যাচাই করতে পারে। বেশিরভাগ tool আপনার হয়তো আগে থেকেই আছে।

![Agentic software factory](../../assets/factory.svg)

| Station | কাজ | যা আছে তাই ব্যবহার করুন | কে দেখে |
|---|---|---|---|
| **Report** | সব এক জায়গায় আসে | GitHub Issues, Jira, Linear, Sentry, Slack, help desk | Support |
| **1. Triage agent** | আসল bug, আগেই আছে, নাকি bug ই না | Coding agent, শুধু পড়ার অনুমতি সহ | Factory owner |
| **2. Refinement agent** | ছোট একটা ticket, যার ফল test করে মেলানো যায় | একই agent, সাথে bug ঘটিয়ে দেখার জন্য browser | Product |
| **3. Prioritizer** | এরপর কোনটা, আর কোনটায় মানুষ লাগবে | Label আর সহজ নিয়ম, AI লাগে না | Product |
| **4. Implementer agent** | আলাদা branch এ fix আর test | Claude Code বা অন্য coding agent | Factory owner |
| **5. Quality pipeline** | পাস, নাহলে সমস্যার তালিকা | আপনার CI: GitHub Actions, GitLab CI, Jenkins | Factory owner |
| **6. Pull request** | প্রমাণ সহ ছোট একটা change | GitHub, GitLab, Bitbucket | Reviewer |
| **7. AI reviewer** | Test যা দেখতে পায় না সেটা খোঁজে | দ্বিতীয় একটা agent, যে আগের কিছু জানে না | Factory owner |
| **রিস্ক check** | কার অনুমতি লাগবে ঠিক করে | Code owner আর branch protection | Security contact |
| **8. Staging** | Merge হওয়া কোডে জরুরি test | আপনার staging | Platform |
| **9. QA agent** | কাস্টমারের মতো feature টা চালিয়ে দেখে | Browser সহ agent, শুধু staging এ | QA |
| **10. Production** | Release হয়, দরকারে ফেরানো যায় | আপনার স্বাভাবিক release | Platform |

মাঝখান থেকে বানানো শুরু করুন। শুধু 4 থেকে 6 বসালেই লাভ পাবেন। এরপর 7, তারপর 1 থেকে 3, আর সবার শেষে 9।

## Blast radius

একটা change ভুল হলে কতটা ভাঙতে পারে, সেটাই blast radius। কার অনুমতি লাগবে তা এটা দিয়ে ঠিক হয়। এটা মাপবেন **কোন ফাইল বদলেছে** তা দেখে, agent কী বলছে তা শুনে না।

| মাত্রা | সাধারণত | কে অনুমতি দেয় |
|---|---|---|
| কম | লেখা, styling, একটা screen | একজন reviewer। পরে হয়তো কেউ না |
| মাঝারি | ব্যবসার নিয়ম, অনেক জায়গায় লাগা component, API | যে টিমের কোড |
| বেশি | Payment, login, database, permission, ব্যক্তিগত তথ্য | দুইজন, তার মধ্যে একজন senior |

তালিকায় যেটা লিখতে ভুলে গেছেন, সেটা বেশি রিস্ক ধরা হবে। তালিকাটা রাখুন [রিস্ক পলিসিতে](../templates/risk-policy.md)।

## চারটা জিনিস নকল করার মতো

- **Reviewer শূন্য থেকে শুরু করে।** Fix টা কীভাবে হলো সে জানে না, তাই একই ভুল যুক্তিতে সে আটকায় না।
- **প্রতি ticket এ আলাদা branch।** আধা করা কাজ অন্য ticket কে ছোঁয় না।
- **Check পাস করলেই main বদলায়।** Change ব্যর্থ হলে main আগের মতোই থাকে।
- **একটা kill switch আছে।** একটা setting পুরো লাইন থামায়, আর on call এ থাকা সবাই জানে সেটা কোথায়।

পরের পাতা: [Check গুলো](05-the-checks.md)
