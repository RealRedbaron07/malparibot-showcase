# MalpariBot — Voiceover Script

> Read naturally while recording `python showcase.py --slow`.  
> All numbers on screen are **synthetic demo data**.

---

## English (primary)

**Intro (0:00–0:20)**  
"This is MalpariBot — a paper-trading research project I built for crypto futures. What you're seeing is a public demo shell with fake data. It's not financial advice, and it doesn't place live orders."

**Why I built it (0:20–0:40)**  
"I wanted a system that learns and promotes models based on profit and loss after fees — not accuracy on a chart. Paper mode is the default; live trading stays locked until multiple safety gates pass."

**Architecture (0:40–1:10)**  
"Data flows through a regime analyzer — technicals, macro context, volume — then through a risk manager with cost and drawdown gates, then either paper execution for crypto or alert-only output for ETFs. Closed trades feed a PnL-gated retraining loop."

**Paper trading & risk (1:10–1:50)**  
"Here you see sample crypto candidates classified as short-term or swing. Trades that can't beat fees get rejected — you can see a cost-gate example. That's intentional on a small paper account."

**PnL-gated learning (1:50–2:20)**  
"When the model retrains, a better validation loss doesn't automatically go live. The candidate is staged and only promoted if walk-forward paper metrics pass — profit factor, expectancy, drawdown, fee drag. Accuracy is diagnostic only."

**Macro & swing (2:20–2:50)**  
"Macro and news aren't treated as 'stop trading' switches. The regime layer classifies opportunity versus chop. Swing positions can trail winners; short-term noise doesn't force an exit if the thesis still holds."

**ETF alerts (2:50–3:10)**  
"In parallel, ETF symbols like SPY or QQC produce alert-only research — DCA, trim, watch — with no broker execution and no fake Wealthsimple adapter."

**Live safety (3:10–3:40)**  
"Live readiness is deliberately blocked in the demo. Real live would need env confirmation, config unlocks, API keys, and passing paper-performance gates. The bot never auto-starts live."

**Public safety (3:40–4:00)**  
"The public repo is just this showcase — no strategy source, no keys, no weights. A secret scanner blocks dangerous files before commit."

**Closing (4:00–4:20)**  
"That's the architecture. The real engine is private. If you want the deep dive, see the technical walkthrough in the docs. Thanks for watching."

---

## Turkish / English casual (optional)

**Giriş**  
"Bu MalpariBot — kripto futures için yaptığım bir paper trading araştırma projesi. Ekranda gördüğünüz veriler tamamen demo; gerçek trade yok, yatırım tavsiyesi değil."

**Mimari**  
"Veri önce regime analyzer'dan geçiyor — teknik, makro, hacim — sonra risk manager, cost gate'ler, paper execution veya ETF alert. Model promotion PnL-first; accuracy sadece diagnostic."

**Kapanış**  
"Asıl kod private repoda. Public tarafta sadece güvenli showcase var. Sorularınız varsa TECHNICAL_WALKTHROUGH'a bakabilirsiniz."
