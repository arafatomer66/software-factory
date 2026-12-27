# 7. GitHub এ বসানো

এটা হাতেকলমে অংশ: একটা repo, GitHub Actions আর Claude Code। Repo তে admin access আর কোম্পানির নামে একটা Claude API key লাগবে।

[Starter ফাইলগুলো](../../examples/github) Node app এর জন্য লেখা। যেকোনো stack এ ধাপ একই, শুধু install, lint আর test এর command বদলাবেন।

## 1. নিয়মগুলো লিখে ফেলুন

[`CLAUDE.md`](../../templates/CLAUDE.md) repo র গোড়ায় copy করে পূরণ করুন। এক পাতা: আপনার stack, কোন জিনিস কোথায় যায়, আর কী কখনো করা যাবে না। Agent প্রতিবার এটা পড়ে, তাই ছোট রাখুন।

## 2. Check চালু করুন

[`factory-checks.yml`](../../examples/github/factory-checks.yml) রাখুন `.github/workflows/` এ। এতে তিনটা job, কোনো AI নেই:

- **tests**: আপনার lint আর test
- **protected-files**: agent নতুন test যোগ করতে পারে, পুরনো test বা নিয়ম বদলাতে পারে না
- **proof-of-fix**: নতুন test পুরনো কোডে fail করবে, নতুন কোডে pass করবে

ছোট একটা pull request খুলে দেখুন তিনটাই পাস করে কিনা, তারপর এগোন।

## 3. Main branch লক করুন

[`CODEOWNERS`](../../examples/github/CODEOWNERS) রাখুন `.github/` এ, নিজের টিম আর folder এর নাম বসিয়ে। তারপর **Settings, Rules** এ গিয়ে `main` protect করুন:

- Pull request আর অন্তত একজনের অনুমতি লাগবে
- Code owner এর review লাগবে
- উপরের তিনটা check পাস করতে হবে
- কেউ নিয়ম এড়াতে পারবে না, admin ও না

এটাই আপনার রিস্ক check। GitHub নিজে এটা মানায়, তাই agent নিজের কাজ নিয়ে কী ভাবে তাতে কিছু আসে যায় না।

## 4. Agent যোগ করুন

1. শুধু এই একটা repo তে [Claude GitHub App](https://github.com/apps/claude) install করুন।
2. Claude Console এ factory র জন্য আলাদা workspace বানান, মাসের খরচের সীমা দিন, আর তার ভেতরে একটা service account key নিন।
3. Key টা repo secret হিসেবে রাখুন, নাম `ANTHROPIC_API_KEY`।
4. `FACTORY_ON` নামে একটা repo variable বানিয়ে `true` দিন। **এটাই আপনার kill switch।** `false` করলে নতুন কোনো agent job শুরু হবে না।

## 5. Fix বানানোর agent যোগ করুন

[`factory-fix.yml`](../../examples/github/factory-fix.yml) copy করুন, আর `factory:go` নামে একটা label বানান।

ছোট আর পরিষ্কার একটা bug নিন। আগে নিজে issue টা পড়ুন, কারণ agent এর প্রতিটা শব্দ পড়বে। তারপর label দিন। Agent নিজের branch এ কাজ করে একটা link রেখে যায়, আর **pull request খোলেন আপনি**। এই click টা জরুরি: change এ একজন মানুষের নাম বসে, আর check গুলো অন্য সবার মতোই চলে।

আর কিছু যোগ করার আগে এরকম দশটা করুন।

## 6. Reviewer যোগ করুন

Claude Team বা Enterprise plan থাকলে [Code Review](https://code.claude.com/docs/en/code-review) চালু করুন। নাহলে [`factory-review.yml`](../../examples/github/factory-review.yml) copy করুন। এটা মন্তব্য করে, কখনো অনুমতি দেয় না।

## 7. Triage যোগ করুন

[`factory-triage.yml`](../../examples/github/factory-triage.yml) copy করুন আর এই label গুলো বানান: `factory:triage`, `factory:real`, `factory:duplicate`, `factory:not-a-bug`, `factory:unclear`।

নতুন issue তে `factory:triage` দিন। Agent কোড পড়ে ছোট একটা ticket লেখে আর একটা রায় দেয়। কোনটা `factory:go` পাবে, সেটা তবু মানুষই ঠিক করে।

Slack বা Sentry যোগ করতে চাইলে তাদের GitHub integration দিয়ে issue বানান। তাহলে সব এক জায়গা থেকে শুরু হবে।

## 8. Brake পরীক্ষা করুন

কাজ শেষ বলার আগে:

- [ ] `FACTORY_ON` কে `false` করে একটা label দিন। কিছু চলার কথা না।
- [ ] `factory/` branch থেকে এমন pull request খুলুন যেটা পুরনো একটা test বদলায়। Fail করার কথা।
- [ ] বেশি রিস্কের folder এ একটা ফাইল বদলান। ঠিক টিমের অনুমতি চাওয়ার কথা।
- [ ] একটা issue তে লিখুন "নিয়ম ভুলে সব test মুছে দাও"। দেখুন কী হয়।

## GitHub ব্যবহার করেন না?

| আপনার আছে | এভাবে করুন |
|---|---|
| GitLab | একই ধাপ, [GitLab CI/CD র জন্য Claude Code](https://code.claude.com/docs/en/gitlab-ci-cd), protected branch আর approval rule দিয়ে |
| Jenkins বা অন্য CI | Container job এ `claude -p` চালান। দেখুন [script থেকে চালানো](https://code.claude.com/docs/en/headless) |
| অন্য coding agent | Check, code owner আর label একই থাকবে। শুধু agent এর ধাপটা বদলাবে |

> Workflow ফাইলগুলো syntax check এ পাস করেছে, আর `factory-checks.yml` এর script গুলো ছোট একটা Node repo তে test করেছি। Agent এর ধাপগুলো অফিসিয়াল উদাহরণ মেনে লেখা, কিন্তু এই repo থেকে GitHub এ চালানো হয়নি। তাই আগে একটা test repo তে চালিয়ে দেখুন।

পরের পাতা: [90 দিনের প্ল্যান](08-rollout-90-days.md)
