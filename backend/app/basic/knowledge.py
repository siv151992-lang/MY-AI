"""The built-in knowledge base. Short, stable facts only; every entry has keywords used for matching.

Edit freely: add {"k": [...keywords...], "a": "answer"} entries. Matching is keyword-based (no AI)."""

ARIA_HELP = [
    {"k": ["connect", "model", "api key", "key", "setup", "set up", "ai model", "start chatting"],
     "a": "To get full AI answers, connect a model on the chat screen: click **Download Ollama** for free AI that runs "
          "on your PC (no key), or paste an Anthropic (`sk-ant-…`) or OpenAI (`sk-…`) API key in the **Connect an AI "
          "model** box. Until then I answer basic questions from my built-in knowledge."},
    {"k": ["ollama", "free", "local", "offline", "without key", "no key"],
     "a": "**Free local AI:** install Ollama from https://ollama.com/download, then open the chat screen and click "
          "**Download and use** to get a model (about 2 GB once). Aria connects to it automatically; your chats stay "
          "on your computer. It needs about 8 GB of RAM."},
    {"k": ["what can you do", "features", "capabilities", "help", "how to use", "aria"],
     "a": "I'm **Aria**. With an AI model connected I can chat, research the web with sources, write and run code, "
          "analyse your documents and spreadsheets, run teams of agents and automate workflows. Right now, without "
          "a model, I can answer basic questions: simple facts, math (`12*7+3`), unit conversions (`5 km in miles`), "
          "the date and time, and search your uploaded documents."},
    {"k": ["project", "projects"],
     "a": "**Projects** group chats, documents, code workspaces and research with shared instructions. Open "
          "**Projects** in the menu, create one, then start a chat inside it."},
    {"k": ["document", "upload", "pdf", "file", "files"],
     "a": "Upload files on the **Documents** page (PDF, Word, Excel, PowerPoint, text, images). Even in basic mode I "
          "can search them by keywords; with a model connected I can summarise, compare and answer questions with "
          "citations."},
    {"k": ["skill", "skills"], "a": "**Skills** are reusable instructions (e.g. Summarize, Translate). Find them in "
          "the menu under **Skills**, or use the ✦ button in the chat box. They need an AI model."},
    {"k": ["automation", "automations", "schedule", "workflow"],
     "a": "**Automations** run multi-step AI workflows on demand, on a schedule or from a webhook. Open "
          "**Automations** in the menu. They need an AI model."},
    {"k": ["memory", "remember", "forget"],
     "a": "Aria can remember things you approve (Memory in the profile menu). You can view, edit, export or delete "
          "every memory at any time."},
    {"k": ["web search", "internet", "search the web", "google", "browse"],
     "a": "Web search needs a free Tavily key (https://tavily.com): paste it on the chat screen after connecting a "
          "model. I can't browse the web in basic mode."},
    {"k": ["privacy", "private", "data", "secure", "security"],
     "a": "Aria runs on your own computer or server. Your chats, files and keys are stored in its local database. "
          "With free local AI (Ollama), nothing leaves your PC."},
]

SMALL_TALK = [
    {"k": ["how are you", "how are you doing", "how's it going"],
     "a": "I'm doing well, thanks for asking! I'm in basic mode right now, so ask me simple facts, math or unit conversions."},
    {"k": ["joke", "tell me a joke", "funny"],
     "a": "Why do programmers prefer dark mode? Because light attracts bugs. 🐛"},
    {"k": ["good night", "bye", "goodbye", "see you"], "a": "Goodbye! Come back any time. 👋"},
]

GENERAL = [
    {"k": ["planets", "solar system", "how many planets"],
     "a": "The Solar System has **8 planets**, from the Sun outwards: Mercury, Venus, Earth, Mars, Jupiter, Saturn, "
          "Uranus and Neptune. Pluto is classified as a dwarf planet (since 2006)."},
    {"k": ["largest planet", "biggest planet", "jupiter"], "a": "**Jupiter** is the largest planet in the Solar System."},
    {"k": ["smallest planet", "mercury planet"], "a": "**Mercury** is the smallest planet and the closest to the Sun."},
    {"k": ["distance", "sun", "earth from the sun", "astronomical unit"],
     "a": "Earth is on average about **150 million km** (93 million miles) from the Sun — 1 astronomical unit."},
    {"k": ["moon", "distance to the moon"], "a": "The Moon is on average about **384,400 km** (238,900 miles) from Earth."},
    {"k": ["speed of light", "light speed"], "a": "The speed of light in a vacuum is **299,792,458 m/s** (about 300,000 km/s)."},
    {"k": ["speed of sound"], "a": "Sound travels at about **343 m/s** in dry air at 20 °C."},
    {"k": ["gravity", "acceleration due to gravity", "9.8"],
     "a": "Gravity at Earth's surface accelerates objects at about **9.81 m/s²**. Gravity is the attraction between "
          "masses, described by Newton's law and, more precisely, by Einstein's general relativity."},
    {"k": ["boiling point", "water boil", "boils"],
     "a": "Pure water boils at **100 °C (212 °F)** at sea-level pressure; it boils at lower temperatures at altitude."},
    {"k": ["freezing point", "water freeze", "freezes"], "a": "Pure water freezes at **0 °C (32 °F)** at normal pressure."},
    {"k": ["water formula", "h2o", "chemical formula of water"], "a": "Water is **H₂O**: two hydrogen atoms and one oxygen atom."},
    {"k": ["photosynthesis"],
     "a": "**Photosynthesis** is how plants, algae and some bacteria use sunlight to turn carbon dioxide and water "
          "into glucose (sugar) and oxygen: 6CO₂ + 6H₂O + light → C₆H₁₂O₆ + 6O₂."},
    {"k": ["dna"], "a": "**DNA** (deoxyribonucleic acid) is the molecule that carries genetic instructions in living "
          "things. It is a double helix made of four bases: adenine, thymine, guanine and cytosine."},
    {"k": ["atom", "atoms"], "a": "An **atom** is the smallest unit of a chemical element: a nucleus of protons and "
          "neutrons surrounded by electrons."},
    {"k": ["cell", "cells", "basic unit of life"], "a": "The **cell** is the basic unit of life. Humans have tens of trillions of cells."},
    {"k": ["periodic table", "elements", "how many elements"],
     "a": "The periodic table has **118** confirmed chemical elements, arranged by atomic number. Hydrogen (1) is the lightest."},
    {"k": ["oxygen", "air", "atmosphere", "composition of air"],
     "a": "Earth's air is about **78% nitrogen, 21% oxygen**, 0.9% argon and small amounts of carbon dioxide and other gases."},
    {"k": ["continents", "how many continents"],
     "a": "There are **7 continents** (common English model): Asia, Africa, North America, South America, Antarctica, "
          "Europe and Australia/Oceania. Asia is the largest."},
    {"k": ["oceans", "largest ocean", "pacific"],
     "a": "The five oceans are the Pacific, Atlantic, Indian, Southern and Arctic. The **Pacific** is the largest and deepest."},
    {"k": ["highest mountain", "tallest mountain", "everest"],
     "a": "**Mount Everest** (Nepal/China) is the highest mountain above sea level, about **8,849 m** (29,032 ft)."},
    {"k": ["longest river", "nile", "amazon"],
     "a": "The **Nile** (about 6,650 km) and the **Amazon** (about 6,400 km) are the two longest rivers; which is "
          "longer depends on how the source is measured. The Amazon carries by far the most water."},
    {"k": ["largest country", "biggest country", "russia area"], "a": "By area, **Russia** is the largest country (about 17.1 million km²)."},
    {"k": ["largest desert", "biggest desert", "sahara"],
     "a": "The largest desert is **Antarctica** (a cold desert). The largest hot desert is the **Sahara** in North Africa."},
    {"k": ["human body", "bones", "how many bones"], "a": "An adult human skeleton has **206 bones**."},
    {"k": ["heart", "heartbeat", "resting heart rate"],
     "a": "The heart pumps blood around the body. A normal adult resting heart rate is about **60–100 beats per "
          "minute**. (General information, not medical advice.)"},
    {"k": ["blood types", "blood group"], "a": "The main blood groups are **A, B, AB and O**, each Rh-positive or Rh-negative."},
    {"k": ["vitamin c", "vitamins"], "a": "Vitamins are nutrients the body needs in small amounts. Vitamin C (found "
          "in citrus fruit, peppers, broccoli) supports the immune system and skin. (General information, not medical advice.)"},
    {"k": ["water per day", "drink water", "hydration"],
     "a": "Needs vary with body size, activity and climate; a common guide is roughly **2–3 litres of fluids a day** "
          "for adults, including water in food and drinks. (General information, not medical advice.)"},
    {"k": ["ai", "artificial intelligence", "what is ai"],
     "a": "**Artificial intelligence (AI)** is software that performs tasks that normally need human intelligence, "
          "such as understanding language, recognising images or making decisions. Large language models (LLMs) "
          "like Claude or GPT are AI models trained on large amounts of text."},
    {"k": ["machine learning", "ml"], "a": "**Machine learning** is a branch of AI where computers learn patterns from data instead of being explicitly programmed."},
    {"k": ["internet", "how does the internet work"],
     "a": "The **internet** is a global network of computers that exchange data using shared protocols (TCP/IP). The "
          "World Wide Web is one service on it: web pages linked together and viewed in a browser."},
    {"k": ["cpu", "processor"], "a": "The **CPU** (central processing unit) is the chip that runs a computer's instructions."},
    {"k": ["ram", "memory computer"], "a": "**RAM** is a computer's fast, temporary working memory; it is cleared when the computer turns off."},
    {"k": ["gpu", "graphics card"], "a": "A **GPU** (graphics processing unit) does many calculations in parallel; it draws graphics and speeds up AI."},
    {"k": ["python"], "a": "**Python** is a popular, easy-to-read programming language used for web apps, data analysis, automation and AI."},
    {"k": ["javascript"], "a": "**JavaScript** is the programming language of web pages; it also runs on servers with Node.js."},
    {"k": ["html"], "a": "**HTML** (HyperText Markup Language) describes the structure of web pages; CSS styles them and JavaScript makes them interactive."},
    {"k": ["binary"], "a": "**Binary** is the base-2 number system (only 0 and 1) that computers use internally. Example: decimal 5 = binary 101."},
    {"k": ["password", "strong password"],
     "a": "A strong password is long (12+ characters), unique for each site, and ideally a random passphrase stored in "
          "a password manager. Turn on two-factor authentication where possible."},
    {"k": ["world war 2", "ww2", "second world war"], "a": "**World War II** lasted from **1939 to 1945**."},
    {"k": ["world war 1", "ww1", "first world war"], "a": "**World War I** lasted from **1914 to 1918**."},
    {"k": ["moon landing", "first man on the moon", "armstrong"],
     "a": "**Neil Armstrong** was the first person to walk on the Moon, on **20 July 1969** (Apollo 11)."},
    {"k": ["independence day india", "india independence"], "a": "India became independent on **15 August 1947**. Republic Day is 26 January (constitution in force since 1950)."},
    {"k": ["us independence", "american independence", "july 4"], "a": "The United States declared independence on **4 July 1776**."},
    {"k": ["days in a year", "leap year"],
     "a": "A common year has **365 days**; a leap year has 366 (29 February). Leap years are divisible by 4, except "
          "century years not divisible by 400 (2000 was a leap year, 1900 was not)."},
    {"k": ["week", "days in a week", "months", "months in a year"], "a": "There are **7 days** in a week and **12 months** in a year."},
    {"k": ["pi", "value of pi"], "a": "**π (pi)** ≈ **3.14159**: the ratio of a circle's circumference to its diameter."},
    {"k": ["area of a circle", "circle area"], "a": "Area of a circle = **π × r²** (r = radius). Circumference = 2πr."},
    {"k": ["pythagoras", "pythagorean"], "a": "**Pythagoras' theorem:** in a right triangle, a² + b² = c², where c is the hypotenuse."},
    {"k": ["prime number", "primes"], "a": "A **prime number** has exactly two divisors: 1 and itself. The first primes are 2, 3, 5, 7, 11, 13, 17, 19, 23, 29."},
]

MORE = [
    # money and finance (general information, not financial advice)
    {"k": ["inflation"], "a": "**Inflation** is the general rise in prices over time, which means the same money buys less. Central banks usually aim for low, stable inflation (often around 2% a year)."},
    {"k": ["compound interest"], "a": "**Compound interest** is interest earned on both the original amount and on interest already added. Formula: A = P × (1 + r/n)^(n·t), where P is the principal, r the yearly rate, n compounding periods per year and t years. Example: 10,000 at 8% yearly for 10 years ≈ 21,589."},
    {"k": ["simple interest"], "a": "**Simple interest** = principal × rate × time. Example: 10,000 at 8% for 3 years = 2,400 interest."},
    {"k": ["emi", "loan emi", "monthly installment"], "a": "An **EMI** (equated monthly instalment) is the fixed monthly loan payment: EMI = P × r × (1+r)^n / ((1+r)^n − 1), with P the loan, r the monthly rate (yearly rate ÷ 12) and n the number of months."},
    {"k": ["credit score", "cibil"], "a": "A **credit score** summarises how reliably you repay debt; lenders use it to decide loans and rates. Paying on time, keeping card balances low and not applying for many loans at once help it. (General information, not financial advice.)"},
    {"k": ["mutual fund"], "a": "A **mutual fund** pools money from many investors to buy a portfolio of stocks, bonds or both, managed by professionals. Returns are not guaranteed. (General information, not financial advice.)"},
    {"k": ["sip", "systematic investment plan"], "a": "A **SIP** (systematic investment plan) invests a fixed amount in a mutual fund at regular intervals, usually monthly, which spreads purchases over time. (General information, not financial advice.)"},
    {"k": ["stock", "stocks", "stock market", "share market"], "a": "A **stock (share)** is a small piece of ownership in a company. Its price moves with supply, demand and the company's prospects. (General information, not financial advice.)"},
    {"k": ["bond", "bonds"], "a": "A **bond** is a loan you give to a government or company, which pays interest and returns the amount at maturity. Usually less risky than stocks."},
    {"k": ["emergency fund"], "a": "An **emergency fund** is savings kept for unexpected costs; a common guideline is 3–6 months of essential expenses in an easily accessible account. (General information, not financial advice.)"},
    {"k": ["budget", "50 30 20", "budgeting"], "a": "A common budgeting rule is **50/30/20**: about 50% of take-home pay for needs, 30% for wants and 20% for savings or debt repayment. Adjust it to your situation."},
    {"k": ["gdp"], "a": "**GDP** (gross domestic product) is the total value of goods and services produced in a country in a period, used to measure the size of an economy."},
    # technology
    {"k": ["cloud", "cloud computing"], "a": "**Cloud computing** means using computing power, storage or software over the internet from providers like AWS, Azure or Google Cloud, instead of your own hardware."},
    {"k": ["api"], "a": "An **API** (application programming interface) is a defined way for programs to talk to each other, for example an app asking a weather service for today's forecast."},
    {"k": ["sql", "database"], "a": "A **database** stores data in an organised way. **SQL** is the language used to query relational databases such as PostgreSQL, MySQL and SQLite, e.g. `SELECT name FROM users WHERE age > 30;`."},
    {"k": ["linux"], "a": "**Linux** is a free, open-source operating system kernel; distributions like Ubuntu and Fedora build full systems on it. It runs most servers and Android phones."},
    {"k": ["git", "github", "version control"], "a": "**Git** is a version-control system that records changes to files so you can review history, branch and merge work. **GitHub** hosts Git repositories online."},
    {"k": ["vpn"], "a": "A **VPN** (virtual private network) encrypts your internet traffic between your device and the VPN server, hiding it from the local network; it does not make you fully anonymous."},
    {"k": ["phishing", "scam email", "scam"], "a": "**Phishing** is a scam where messages pretend to be from a trusted source to steal passwords or money. Check the sender, don't click unexpected links, never share one-time codes, and log in by typing the site address yourself."},
    {"k": ["two factor", "2fa", "two-factor authentication", "mfa"], "a": "**Two-factor authentication (2FA)** adds a second step to logging in, such as a code from an app or a security key, so a stolen password alone isn't enough. Turn it on for email and banking first."},
    {"k": ["wifi", "wi-fi", "router"], "a": "**Wi-Fi** connects devices to a network by radio through a router. For security, use WPA2 or WPA3, a strong password, and change the router's default admin password."},
    {"k": ["backup", "back up"], "a": "A good backup habit is the **3-2-1 rule**: 3 copies of important data, on 2 different kinds of storage, with 1 copy off-site (or in the cloud)."},
    {"k": ["url", "domain", "dns"], "a": "A **URL** is a web address (like https://example.com/page). The **domain** is the name part (example.com), and **DNS** translates domain names into the numeric IP addresses computers use."},
    {"k": ["ip address"], "a": "An **IP address** is a numeric label that identifies a device on a network, like 192.168.1.10 (IPv4) or a longer IPv6 address."},
    {"k": ["llm", "large language model", "chatbot", "how does chatgpt work"], "a": "A **large language model (LLM)** is an AI trained on huge amounts of text to predict the next word; that lets it answer questions, write and summarise. It can sound confident while being wrong, so check important facts."},
    {"k": ["byte", "kilobyte", "megabyte", "gigabyte", "terabyte"], "a": "Storage units: 1 byte = 8 bits; 1 KB ≈ 1,000 bytes, 1 MB ≈ 1,000 KB, 1 GB ≈ 1,000 MB, 1 TB ≈ 1,000 GB (in binary units, multiples of 1,024)."},
    # health basics (general information, not medical advice)
    {"k": ["bmi", "body mass index"], "a": "**BMI** = weight (kg) ÷ height (m)². For adults, 18.5–24.9 is the usual 'healthy' range; it's a rough screening tool that doesn't account for muscle. (General information, not medical advice.)"},
    {"k": ["blood pressure", "normal blood pressure"], "a": "For adults, blood pressure below about **120/80 mmHg** is generally considered normal. Readings consistently at 130/80 or above are worth discussing with a doctor. (General information, not medical advice.)"},
    {"k": ["body temperature", "normal temperature", "fever"], "a": "Normal body temperature is about **37 °C (98.6 °F)**, varying a little through the day. A temperature of 38 °C (100.4 °F) or higher is usually considered a fever. (General information, not medical advice.)"},
    {"k": ["sleep", "how much sleep"], "a": "Most adults need about **7–9 hours** of sleep a night; teenagers need more (about 8–10). (General information, not medical advice.)"},
    {"k": ["exercise", "how much exercise"], "a": "Health guidelines for adults suggest at least **150 minutes of moderate activity a week** (like brisk walking) plus muscle-strengthening twice a week. (General information, not medical advice.)"},
    {"k": ["calories", "calorie"], "a": "A **calorie** (kcal on food labels) measures energy in food. Adult needs vary widely, roughly 1,800–2,500 kcal a day depending on size, sex and activity. (General information, not medical advice.)"},
    {"k": ["first aid", "cpr"], "a": "In an emergency, call your local emergency number first (112 in India and Europe, 911 in the US). For an unresponsive adult who isn't breathing normally, push hard and fast in the centre of the chest about 100–120 times a minute until help arrives. (General information; take a certified first-aid course.)"},
    # science
    {"k": ["newton laws", "newton's laws", "laws of motion"], "a": "**Newton's laws of motion:** 1) an object stays at rest or keeps moving unless a force acts on it; 2) force = mass × acceleration (F = ma); 3) every action has an equal and opposite reaction."},
    {"k": ["e mc2", "e=mc2", "relativity"], "a": "**E = mc²** (Einstein) says mass and energy are equivalent: energy equals mass times the speed of light squared. Special relativity also says time and space depend on the observer's speed."},
    {"k": ["evolution", "natural selection"], "a": "**Evolution** is the change in living things over generations. Through **natural selection** (Darwin), traits that help survival and reproduction become more common."},
    {"k": ["climate change", "global warming", "greenhouse effect"], "a": "**Climate change** is the long-term warming of Earth, mainly caused by greenhouse gases (like CO₂ from burning fossil fuels) trapping heat in the atmosphere. Global average temperature has risen roughly 1.1–1.3 °C since pre-industrial times."},
    {"k": ["electricity", "voltage", "current"], "a": "**Voltage** (volts) is electrical 'pressure', **current** (amps) is the flow of charge and **resistance** (ohms) opposes it. Ohm's law: V = I × R. Power: P = V × I (watts)."},
    {"k": ["light year", "light-year"], "a": "A **light-year** is the distance light travels in one year: about **9.46 trillion km** (5.88 trillion miles)."},
    {"k": ["black hole"], "a": "A **black hole** is a region of space where gravity is so strong that nothing, not even light, can escape. They form when very massive stars collapse."},
    {"k": ["vaccine", "vaccines"], "a": "A **vaccine** trains the immune system to recognise a germ (using a harmless piece or weakened form of it), so the body can fight the real infection faster. (General information, not medical advice.)"},
    # history and world
    {"k": ["united nations", "un"], "a": "The **United Nations** was founded in **1945** to promote peace and cooperation; it has 193 member states and its headquarters is in New York."},
    {"k": ["internet invented", "world wide web invented", "tim berners-lee"], "a": "The internet grew out of ARPANET (1969). The **World Wide Web** was invented by **Tim Berners-Lee** in 1989 at CERN."},
    {"k": ["french revolution"], "a": "The **French Revolution** began in **1789** and ended the absolute monarchy in France."},
    {"k": ["industrial revolution"], "a": "The **Industrial Revolution** began in Britain in the late 18th century (around 1760), shifting work from hand production to machines and factories."},
    {"k": ["gandhi", "mahatma gandhi"], "a": "**Mahatma Gandhi** (1869–1948) led India's non-violent independence movement against British rule. His birthday, 2 October, is a national holiday in India."},
    {"k": ["languages", "most spoken language"], "a": "By total speakers, **English** and **Mandarin Chinese** are the most spoken languages in the world; by native speakers, Mandarin is first, followed by Spanish."},
    {"k": ["population", "world population"], "a": "The world population passed **8 billion** in late 2022. India and China are the most populous countries, each with over 1.4 billion people."},
    {"k": ["time zones", "ist", "utc"], "a": "**UTC** is the world's reference time. India Standard Time (**IST**) is UTC+5:30, and India uses one time zone with no daylight saving."},
]

CAPITALS = {
    "algeria": "Algiers", "angola": "Luanda", "bhutan": "Thimphu", "bolivia": "Sucre (constitutional) and La Paz (seat of government)",
    "bulgaria": "Sofia", "cambodia": "Phnom Penh", "cameroon": "Yaoundé", "croatia": "Zagreb", "cuba": "Havana",
    "czech republic": "Prague", "czechia": "Prague", "ecuador": "Quito", "estonia": "Tallinn", "fiji": "Suva",
    "hungary": "Budapest", "iceland": "Reykjavík", "jamaica": "Kingston", "jordan": "Amman", "kazakhstan": "Astana",
    "kuwait": "Kuwait City", "laos": "Vientiane", "latvia": "Riga", "lebanon": "Beirut", "lithuania": "Vilnius",
    "luxembourg": "Luxembourg", "madagascar": "Antananarivo", "maldives": "Malé", "malta": "Valletta",
    "mongolia": "Ulaanbaatar", "morocco": "Rabat", "mozambique": "Maputo", "myanmar": "Naypyidaw",
    "oman": "Muscat", "panama": "Panama City", "paraguay": "Asunción", "romania": "Bucharest", "rwanda": "Kigali",
    "senegal": "Dakar", "serbia": "Belgrade", "slovakia": "Bratislava", "slovenia": "Ljubljana",
    "sudan": "Khartoum", "syria": "Damascus", "taiwan": None, "tanzania": "Dodoma", "tunisia": "Tunis",
    "uganda": "Kampala", "uruguay": "Montevideo", "uzbekistan": "Tashkent", "venezuela": "Caracas",
    "zambia": "Lusaka", "zimbabwe": "Harare", "north korea": "Pyongyang", "scotland": "Edinburgh", "wales": "Cardiff",
    "afghanistan": "Kabul", "argentina": "Buenos Aires", "australia": "Canberra", "austria": "Vienna",
    "bangladesh": "Dhaka", "belgium": "Brussels", "brazil": "Brasília", "canada": "Ottawa", "chile": "Santiago",
    "china": "Beijing", "colombia": "Bogotá", "denmark": "Copenhagen", "egypt": "Cairo", "ethiopia": "Addis Ababa",
    "finland": "Helsinki", "france": "Paris", "germany": "Berlin", "ghana": "Accra", "greece": "Athens",
    "india": "New Delhi", "indonesia": "Jakarta", "iran": "Tehran", "iraq": "Baghdad", "ireland": "Dublin",
    "italy": "Rome", "japan": "Tokyo", "kenya": "Nairobi", "malaysia": "Kuala Lumpur", "mexico": "Mexico City",
    "nepal": "Kathmandu", "netherlands": "Amsterdam (the government sits in The Hague)", "new zealand": "Wellington",
    "nigeria": "Abuja", "norway": "Oslo", "pakistan": "Islamabad", "peru": "Lima", "philippines": "Manila",
    "poland": "Warsaw", "portugal": "Lisbon", "qatar": "Doha", "russia": "Moscow", "saudi arabia": "Riyadh",
    "singapore": "Singapore", "south africa": "Pretoria (executive), Cape Town (legislative) and Bloemfontein (judicial)",
    "south korea": "Seoul", "spain": "Madrid", "sri lanka": "Sri Jayawardenepura Kotte (official); Colombo is the largest city",
    "sweden": "Stockholm", "switzerland": "Bern", "thailand": "Bangkok", "turkey": "Ankara",
    "united arab emirates": "Abu Dhabi", "uae": "Abu Dhabi", "united kingdom": "London", "uk": "London",
    "england": "London", "united states": "Washington, D.C.", "usa": "Washington, D.C.", "us": "Washington, D.C.",
    "america": "Washington, D.C.", "vietnam": "Hanoi", "ukraine": "Kyiv", "israel": None,
}

ENTRIES = ARIA_HELP + SMALL_TALK + GENERAL + MORE
