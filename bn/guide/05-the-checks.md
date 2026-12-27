# 5. Check গুলো

এটাই সবচেয়ে জরুরি অংশ, setup এর বেশিরভাগ সময় এখানেই দিন। Check দুর্বল হলে factory শুধু আরও তাড়াতাড়ি bug release করবে।

এমন check নিন যেটা প্রতিবার একই উত্তর দেয়। এক agent দিয়ে আরেক agent এর কাজ দেখালে লাভ আছে, কিন্তু ওটা দ্বিতীয় মতামত, দরজা না।

| Check | কী ধরে | যে tool দেখতে পারেন |
|---|---|---|
| Protected file | পাস করার জন্য agent পুরনো test বা নিয়ম বদলালে | Code owner, আর আমাদের [starter workflow](../../examples/github/factory-checks.yml) |
| Lint আর type | ছোটখাটো ভুল | ESLint আর TypeScript, Ruff আর mypy, PHPStan |
| জটিলতা, একই কোড দুইবার, মরা কোড | যে জঞ্জাল মানুষ আর agent দুজনকেই ধীর করে | JavaScript আর TypeScript এ fallow, অনেক ভাষায় SonarQube |
| End to end test | ভাঙা feature | Playwright, Cypress |
| Secret আর package | ফাঁস হওয়া key, রিস্কি নতুন dependency | Gitleaks, Dependabot, Semgrep |
| **Fix এর প্রমাণ** | যে test কিছুই প্রমাণ করে না | নতুন test টা পুরনো কোডে চালান |
| আগে আর পরে | Fix যা বদলানোর কথা না তা বদলালে | প্রতি pull request এ screenshot |
| নিয়মের প্রমাণ | বিরল কোনো ক্রমে ভেঙে যাওয়া payment এর নিয়ম | TLA+, property test |

## Fix এর প্রমাণ

Agent রা এমন test লিখতে ভালোবাসে যেটা সবসময় পাস করে। তাই নতুন test দুইবার চলে। **পুরনো কোডে fail** করতে হবে, **নতুন কোডে pass** করতে হবে। দুটোতেই পাস করলে change ফেরত যায়।

এটা নিখুঁত না। হাস্যকর কোনো কারণে পুরনো কোডে fail করলেও, যেমন একটা import নেই, সেটা গোনা হয়ে যায়। Reviewer এটাও খেয়াল করে।

## নিয়মের প্রমাণ

কিছু নিয়ম কখনো ভাঙা যাবে না, যেমন "5 সেকেন্ডের মধ্যে কেউ দুইবার টাকা দেবে না"। সাধারণ test একটা উদাহরণ দেখে। [আমাদের উদাহরণটা](../../demo/app/rules/check_payments.py) দুইজন user এর তিনটা click, মাঝে পাঁচ রকম বিরতি, এভাবে মোট 1,000 রকম ক্রম চালিয়ে দেখে।

ওই কেসগুলোর জন্য এটা আসল প্রমাণ, তার বাইরে কিছু না। TLA+ একই ধরনের কাজ করে অনেক বড় system এর model নিয়ে।

## Unit test নাকি end to end test?

ভিডিওতে end to end test এর কথা বলা হয়েছে, কারণ কোড এত তাড়াতাড়ি বদলায় যে ছোট unit test এর পেছনে token খরচ পোষায় না। আমি বলব login, checkout আর payment এর end to end test দিয়ে শুরু করুন, তারপর প্রতিটা bug fix এর সাথে একটা করে regression test চান।

প্রতি release এ ছোট একটা জরুরি সেট চালান, পুরোটা চালান রাতে। বড় test চালাতে টাকা লাগে।

## কোনটার পর কোনটা

1. এখন যে test আছে সেগুলো, প্রতি pull request এ বাধ্যতামূলক।
2. Lint আর type।
3. Protected file আর code owner।
4. যে তিনটা জিনিস ভাঙলে সবচেয়ে বেশি কষ্ট, তার end to end test।
5. Fix এর প্রমাণ।
6. একই কোড দুইবার, মরা কোড আর জটিলতা। শুরুতে শুধু বদলানো ফাইলে চালান, নাহলে পুরনো codebase সবখানে fail করবে।

পরের পাতা: [রিস্ক আর নিরাপত্তা](06-risk-and-safety.md)
