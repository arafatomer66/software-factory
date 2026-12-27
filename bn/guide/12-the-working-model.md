# 12. চালানোর মতো model

এই repo তে ছোট একটা factory আছে যেটা laptop এ চলে। এর কাজ **আপনার টিমকে দেখানো অংশগুলো কীভাবে জোড়া লাগে**। এটাকে কোম্পানির আসল factory হিসেবে বসাবেন না। তার জন্য [GitHub এ বসানো](07-set-it-up-on-github.md) দেখুন।

যে কাজে লাগবে:

- টিম বা বসকে দশ মিনিটের demo। `python3 -m factory demo` ফ্রি আর offline।
- নিজের check লেখার আগে একটা check কীভাবে কাজ করে পড়ে নেওয়া। [`gates.py`](../../factory/gates.py) ছোট।
- কিছু জোড়া লাগানোর আগে আসল একটা repo র copy তে পরীক্ষা।

## আসল repo তে চালিয়ে দেখুন

```bash
python3 -m factory init ~/code/myapp        # factory.json আর CLAUDE.md যোগ করে
# দুটো পূরণ করে commit করুন, আর report গুলো রাখুন 001.json, 002.json নামে
python3 -m factory run --app ~/code/myapp --issues ~/code/reports
python3 -m factory status
python3 -m factory approve T-001
```

[Claude Code](https://code.claude.com/docs) এ login করা থাকতে হবে, আর আপনার plan বা API credit খরচ হবে। একটা report দেখতে এমন:

```json
{ "source": "user", "text": "The coffee price says $5.5, it should say $5.50" }
```

## Setting

`factory.json` এর সব setting এর তালিকা [ইংরেজি পাতায়](../../guide/12-the-working-model.md#settings) আছে।

## নিরাপদ থাকুন

- এটা copy তে কাজ করে, git remote মুছে দেয়, আর কখনো push করে না। কোনটা নিজের repo তে আনবেন আপনি ঠিক করেন।
- Agent শুধু ফাইল পড়তে আর বদলাতে পারে। Shell, web বা MCP server পায় না।
- **কিন্তু আপনার test চালানোর সময় agent এর লেখা কোড আপনার মেশিনেই চলে।** Demo র বাইরে কিছু করলে পুরো factory container এ চালান, যেখানে production এর কোনো key নেই।
- Agent কে কখনো আসল কাস্টমারের তথ্য দেবেন না।

## যা এতে নেই

একবারে একটা ticket বানায়, report পড়ে ফাইল থেকে, আগে আর পরে দেখায় লেখায়, আর "production" মানে আপনার মেশিনের একটা branch। আসল agent দিয়ে demo দোকানে চালানো হয়েছে, বড় কোনো codebase এ এখনো না।

পরের পাতা: [Case study](13-case-study.md)
