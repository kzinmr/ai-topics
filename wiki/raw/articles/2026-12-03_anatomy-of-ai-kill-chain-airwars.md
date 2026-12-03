---
title: "Anatomy of an AI Kill Chain"
url: "https://ai-killchain.airwars.org"
fetched_at: 2026-12-03T11:30:00+00:00
source: "Airwars (investigations nonprofit)"
tags: [blog, raw]
---

# Anatomy of an AI Kill Chain

Source: https://ai-killchain.airwars.org — first appeared on Hacker News front page 2026-12-03 (~140 points).

An interactive investigation by **Airwars** portraying a fictional, simplified account of an AI-enabled attack, built to demystify military AI. Rather than copying a formal kill-chain framework used by a specific state, the schema illustrates the tactical activities and decisions involving AI systems through six stages:

1. **Sensor and Data**
2. **Surveillance**
3. **Intelligence and Identification**
4. **Selection**
5. **Strike**
6. **Post-strike Assessment**

> AI warfare is much discussed, but often little understood. Rather than a single overarching programme, military AI today consists of overlapping machine learning algorithms rapidly automating tasks previously carried out by humans. In turn, human oversight and accountability are steadily disappearing.

> While the story is fictional, the technology is not. The AI described here is in use by advanced militaries today, including in Ukraine, Gaza and Iran.

## The narrative (fictional) and the AI technologies at each stage

**It begins with data.** Phones, cars, and platforms all produce troves of information; militaries capture, log, and track all they can. Human analysts cannot process this tsunami of data at the speed demanded, driving increased reliance on AI. But this rush to make more decisions faster risks deadly mistakes.

- **Anomaly detection (Sensor/Data):** AI algorithms continually scan satellite imagery for anomalies indicating mobilisation or weapons manufacturing. These systems can use convolutional neural networks (CNNs) and autoencoders to identify patterns or changes. When used by militaries they may struggle to distinguish threats from ordinary environmental variation.
- **Geofencing (Surveillance):** The area is geofenced; anyone entering is tracked via phone, each visit logged and monitored by ML algorithms.
- **Automated translation:** A text message is intercepted and translated by an LLM. The analyst must trust the automated translation. Evidence shows LLMs are unable to account for nuances in dialect or context — leading to grave translation errors.
- **Social scoring / risk profiling (Intelligence/ID):** A social scoring system combs passively-collected data (call records, social media, Telegram, facial recognition cameras) to assign residents a risk score from 1–10. Profiles rated 7+ are classified as enemy combatants. These systems rely on **decision tree modeling** and often **overclassify civilians as combatants**. The operator has only three minutes to review evidence, heightening the risk of **automation bias**.
- **Link analysis:** ML algorithms (e.g., random forests) trained to detect members of opposing forces can produce false positives.
- **Computer vision tracking:** CV systems identify and track individuals by face, gait, or movement across CCTV streams; may misidentify people as combatants.
- **Target recognition (Strike):** Drones use CNNs to identify objects in satellite, radar, and drone feeds; CNNs struggle with contexts, lighting, and angles that differ from training data. Civilian-presence estimation from telecoms signals is too flawed (mobile geolocation inaccuracy, network outages, communication scarcity).
- **LLM weapon recommendation:** LLMs synthesise information about targets, available munitions, and acceptable civilian casualties to recommend munitions; low accuracy and tendency to misinterpret data produce faulty outputs.
- **Autonomous guidance:** One-way attack drones use **recurrent neural networks (RNNs)** to lock onto targets in GPS-denied / jammed environments. RNNs perform well in test scenarios but not in unpredictable battlefield conditions.
- **Battle damage assessment (Assessment):** Automated BDA collates satellite, drone, and telecoms data after a strike. Technical errors earlier in the chain and misguided targeting assumptions lead to faulty analyses.

In the story, the system logs the operation as a success (95% confidence "Destroyed", "None" collateral). A day later a newspaper reports nine people killed, including two women and a child — Christo was a school teacher running an aid distribution point; the "weapons crates" were rice, pasta, and vegetables, the "combatants" volunteer aid workers. An internal investigation finds cascading errors through the AI-assisted kill chain; **at no point did a human challenge the AI recommendations**.

## Real-world grounding

- **"Righteous"**: the label the US military initially gave the last drone strike of the 20-year Afghanistan war on a 'suicide bomber' — later revealed to be an aid worker killed with seven children. The US apologized.
- **Gaza**: the Israeli military published a strike video of a man carrying what it called an RPG — later admitted the object was a bicycle.
- **Iran**: in 40 days of striking Iran this spring, the US military declared hitting more than 13,000 targets — a pace of warfare near impossible before AI.
- **Accountability**: after an Airwars investigation into AI-assisted strikes that killed an Iraqi student, the US military said it had "no way of knowing" whether the strike relied on AI.
- A recent book on US military AI revealed that in some operations only **two of the six stages** of the US military kill chain now involve humans in the loop, with a third involving some human oversight. The rest are fully automated.

## Authors
- **Sophia Goodfriend, PhD** — investigator at Airwars, research fellow at Cambridge University (AI's impact on armed conflict).
- **Dr. Heidy Khlaaf** — Chief AI Scientist at the AI Now Institute; safety engineering expert on autonomous systems in safety-critical and national-security settings.
- **Namir Shabibi** — independent journalist/researcher investigating AI and autonomous weapons for Airwars.
- **Joe Dyke** — director of programmes at Airwars, former conflict reporter.
- **Nathan Walker** — visual lead, Airwars Investigations and Accountability unit.
- 3D Animation and Illustration: Azul De Monte. Peer reviewers: Dr. Jessica Dorsey, Wes Bryant, Dr. Lucy Suchman.
