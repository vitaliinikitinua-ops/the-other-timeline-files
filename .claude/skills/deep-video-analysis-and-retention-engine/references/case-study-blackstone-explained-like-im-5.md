# Кейс-стаді: «Blackstone Explained Like You're 5» (16:07)

> Еталонний розбір, на якому побудовано Skill. Усі таймкоди перевірені за кадрами (322 кадри, крок 3 с + щільні кадри 0–36 с крок 1,5 с), дослівною транскрипцією (Whisper small.en) і виміряними метриками (`scripts/metrics.py`).
> **Retention-оцінки нижче — якісні судження аналітика. Реальної аналітики YouTube не надано; жодних відсотків не вигадано.**
> **Не відтворювати цей сценарій і персонажів** — лише принципи. Цитати короткі й слугують доказом таймкоду.

## 0. Паспорт відео

| Параметр | Значення |
|---|---|
| Тривалість | 966,9 с (16:07); дикторська мова до 15:54, далі 12 с end-card «SUBSCRIBE!» |
| Роздільність / fps | 512×288, 30 fps, моно-аудіо AAC |
| Слів / темп | ≈2 540 слів ≈ 158 слів/хв (швидко, але з чіткою артикуляцією) |
| Монтаж | 242 детектованих склейки (поріг сцени 0,25) / 279 різких кадрових стрибків; **≈15–18 змін кадру на хвилину, середній план ≈3,5–4 с**; плавних переходів лише ≈14 за відео |
| Звук | Тиші ≥0,8 с — **0** за все відео; рівень майже константний (−16,7…−18 dB RMS по хвилинах) → безперервна «подушка» (голос, ймовірно + музика/ефекти). **Не перевірено:** чи різні голоси у Timmy/оповідача, чи є музика, які саме SFX — розділити доріжки неможливо |
| Формат | Мультиплікаційний «explainer»: наставник-оповідач + учень-«проксі глядача» Timmy, метафора дитячого майданчика, документи-«докази», 6 актів |
| Тема-механіка | Складна фінансова структура → одна повторювана метафора (лимонадний кіоск) → одна формула (Buy–Fix–Sell + fee) |

### Структура актів (виміряно за чорними картками)

| Блок | Таймкод | Тривалість | Картка (чорний екран 2–4,3 с, друкарський шрифт з «набором» тексту) |
|---|---|---|---|
| Cold open + теза + обіцянка | 0:00–1:49 | 1:49 | — |
| Act I | 1:49 → 4:10 | 2:21 | «The rock that got away» (1:49,2 · 3,1 с) |
| Act II | 4:10 → 6:20 | 2:10 | «The borrowed lemonade stand» (249,8 с · 3,3 с) |
| Act III | 6:20 → 8:35 | 2:15 | «Blackstone buys the neighborhood» (380,2 с · 3,8 с) |
| Act IV | 8:35 → 11:35 | 3:00 | «The fee that always gets paid» (514,9 с · 3,6 с) |
| Act V | 11:35 → 13:20 | 1:45 | «Wait… who owns Blackstone?» (695,2 с · 4,3 с) |
| Act VI | 13:20 → 15:49 | 2:29 | «The AI endgame» (799,9 с · 2,0 с — коротка картка) |
| End-card | 15:50 → 16:07 | 0:17 | «SUBSCRIBE!» (світлий фон, без діалогу) |

Ритм: **новий «акт-ресет» кожні 105–180 с** (в середньому ≈2,3 хв). Найдовший акт (IV) — найабстрактніший (комісії) — і саме перед ним найпряміший «контракт уваги».

---

## 1. Сценова розкадровка (Етап 1)

Позначення: **F** = функція у структурі · **Дія/Кадр** · **Звук/Текст**.
Типові елементи формату: *whiteboard/chalkboard* (дані), *стос грошей* (масштаб), *червона мітка-штамп* (ключова цифра), *документ згори на коричневому столі* (доказ), *мапа-силует* (географія/масштаб), *картка-цитата у білій бульбашці із серифом* (дослівна цитата реальної людини), *«Q-бульбашка» Timmy* (питання глядача).

### COLD OPEN (0:00–1:49)

| Час | Що на екрані / камера | Мова / текст | F |
|---|---|---|---|
| 0:00–0:06 | Клас: дошка з «Hello, class!», картина «Wall Street» зі зростаючою стрілкою. Timmy (коричневий чубчик, помаранчева толстовка) у центрі; lower-third «Timmy» (0:00). Міміка: 0:00 радісний → 0:01,5 прищурений/підозрілий → 0:03 усмішка. Кадр статичний, легкий drift | «Meet Timmy. Timmy is a teacher who doesn't trust Wall Street, so he keeps his life simple.» (0–6,9) | Представити героя-проксі + його упередження («не довіряє Wall Street» = упередження глядача) |
| 0:06–0:12 | 3 швидкі інтер’єри/екстер’єри: 0:06 будинок + банка (оренда); 0:09 банка з підписом «PENSION» (радісний Timmy); 0:10,5 смартфон із фото-хмарою біля вікна | «rents a little house, saves into his pension, keeps his family photos in the cloud» | Три життєві «точки дотику» — впізнаваність: **кожен глядач має принаймні одну** |
| 0:12–0:18 | Міська вулиця, висотка з **чорною плашкою замість назви**; Timmy з трьома іконками (дім/банка/хмара) хмуриться; 0:15 наїзд на чорну плашку; 0:18 різка зміна на графік | «Except every one of those things leads back to the same company. Blackstone.» (12,6–18,2) | **ГОЛОВНИЙ HOOK: «Except…» + замазана назва → іменований виклик.** Мікро-curiosity gap ≈6 с |
| 0:18–0:26 | Whiteboard: заголовок «Money Blackstone manages vs. one year of Switzerland's economy»; стовпець Blackstone росте (0:18–0:21), підпис «$1.4 trillion» (0:21), 0:24 червоний стовпець «Switzerland's economy» нижчий. Джерела дрібним шрифтом знизу | «It manages about $1.4 trillion. That's more than Switzerland's whole economy makes in a year.» | **Масштаб через порівняння з відомим (країна)** + візуальне «зростання» стовпця синхронно зі словами |
| 0:26–0:33 | Кабінет, Schwarzman (сивий, темний костюм), lower-third «Stephen Schwarzman» (0:27–0:28,5); на столі іграшкова фабрика; 0:30 червона мітка **«BUY IT»** + фабрика змінює колір (сіра→червона), 0:31,5 мітка **«SELL IT»** (а «FIX IT» ≈0:30,5) | «Its boss is Steven Schwarzman, and its game is simple. Buy it, fix it, sell it.» | Ввести антагоніста/суб’єкта та **формулу з трьох слів** (якір усього відео) |
| 0:33–0:41 | Вулиця: ліворуч темна будівля «BLACKROCK», праворуч «BLACKSTONE»; над Timmy **бульбашка-питання** «Wait. Blackstone? Isn't that BlackRock?» (0:33); Timmy піднімає палець, 0:36 крупний план вивіски Blackstone; 0:39 нахмурений погляд | «Wait, Blackstone? Isn't that BlackRock? Not quite. BlackRock was born inside Blackstone in 1988,» | **Q-бульбашка = голос сумніву глядача**; відкритий loop (BlackRock) |
| 0:41–0:57 | 0:42 здивований Timmy + на тротуарі з’являється чорна «скеля» (мотив); 0:45 Timmy біля будинку із табличкою «TRICON»; 0:48 табличка «Blackstone funds», штамп року **2024** (курсив); 0:51–0:57 коридор дата-центру зі світлячками-серверами, екран із фото-людцями, 0:57 мітка **«“THE LARGEST”»** | «…let it walk out the door. Timmy's landlord… Tricon… bought by Blackstone Funds in 2024. His pension may well invest… and his photos, they live in data centers… largest data center provider in the world» | Конкретизація «усі дороги ведуть до Blackstone» у три факти |
| 0:57–1:09 | 1:00–1:03 три картки поруч (конверт+дім, банка, хмара), під ними чорна «скеля» на кожній; 1:06 Timmy стоїть на гігантській чорній плямі під будинками (поперечний переріз землі, сонце-захід) 1:09 здивований | «…if you rent, save for retirement, or use the cloud, the same may be true for you. Every way Timmy turned, the same Blackstone was underneath.» (57,8–69,7) | **Прямий поворот до глядача** («for you»); візуальна метафора «під усім» (скеля під містом) |
| 1:10–1:36 | Пекарня: мітка **«ALTERNATIVE ASSET MANAGER»** (1:12); торт на вітрині = «цілі речі» (1:12–1:18), дитина-ведучий (руда, веснянки, червона кофта — «Explain-like-I'm-5 перса») показує на торт (1:15), дорослий їсть слайс (1:18); 1:21 мапа світу «13,000 BUILDINGS»; 1:24 «270+ COMPANIES»; 1:27–1:33 стос купюр росте, мітка **«$24 MILLION A DAY»** (1:30), 1:33 табличка «One day» / «Your whole life» над стосом | «In five-year-old words, it doesn't buy tiny slices… it buys whole things… $24 million in fees. Every single day. That's more than you'll probably earn in your whole life.» (70,6–96,2) | Визначення простою метафорою + **вимірювальний шок** (день vs. все життя глядача, 1:33) |
| 1:36–1:45 | 1:36 кабінет, стос листів ростиме (1:39 мітка **«400 LETTERS»**), 1:42 порожня дошка зі сходинками-лінією (графік росту); 1:45 **ігровий майданчик**, банер «Explain like you're 5» | «So how did a firm whose first 400 letters brought in nothing end up this big? Every step was legal, and every step was simple. Let's explain Blackstone like you're five.» (96,96–108,3) | **Відкрите питання-«парадокс» (нуль → гігант)** + **обіцянка формату (брендинг формату на 105-й с)** + попередження про легальність (знімає «це скандал?») |
| 1:49–1:52 | Чорна картка ACT I (набір тексту курсором) | — | Pattern interrupt + «роздільник розділу» |

### ACT I — «The rock that got away» (1:49–4:10)

| Час | Кадр | Мова | F |
|---|---|---|---|
| 1:51–2:03 | Офіс: двоє бізнесменів (Schwarzman, **Peterson** — лисий, окуляри, сірий костюм) біля коробок; 1:57 вулиця, Peterson опускає листа у поштову скриньку, мітка **«OVER 400 LETTERS»**; 2:00 бульбашка-цитата **«Not a single piece of business came in.»** (серіф); 2:03 табличка «LEHMAN BROTHERS», lower-third «Pete Peterson» | 1985, два банкіри, 400 листів, нуль бізнесу | Underdog-старт: **початок із невдачі героя** |
| 2:06–2:24 | Наративна дошка: 2:09 «A name?» (червоним), 2:12 «Schwarz (German) = black», 2:15 «Petropoulos» → 2:18 «Black» → 2:21 **«Black + stone»** → «Blackstone» (іскри ✦); 2:24 «Blackstone» + табличка «Clients» (чорна, порожня) | «Schwartz is German for black, and Pete's father's Greek name… means stone or rock. Black plus stone. Blackstone.» | Міні-розгадка: «звідки назва» (curiosity micro-payoff) |
| 2:27–2:36 | Банка «BUYOUT FUND» у прожекторі між двома героями (2:27); 2:30 графік «first buyout fund: $1 billion promised» (пунктир) → 2:33 «$175 million — raised in America» (мала вежа під пунктиром) | «publicly promise $1 billion. In America, they gather only $175 million.» | Контраст «обіцяли vs. отримали» (візуальна прогалина) |
| 2:36–2:51 | 2:36 літак → Фудзі (Японія), 2:39 японські бізнесмени з табличкою «$325 million»; 2:42 бульбашка **«No Japan, no Blackstone.»**; 2:45 новий офіс, Larry Fink (окуляри, червона краватка), 2:48 lower-third «Larry Fink» | «Japan puts in $325 million, nearly 40% of the final fund. No Japan, no Blackstone.» | Поворот-порятунок; **«лайфлайн» героям** |
| 2:51–3:06 | 2:54 круг 50/50 «Blackstone» vs. Larry; 3:00 порожня дошка, Fink з маркером; 3:03 «New name? Black Pebble»; 3:06 цитата **«Larry consulted me, and I told him that bigger was better.»** | «…half owned by Blackstone and half by Larry's team… Black Pebble was on the list.» | Ключова «сімейна історія» двох назв |
| 3:09–3:15 | 3:09 цитата **«I pushed for Rock.»**; 3:12 викреслення «Black Pebble» → «Rock»; 3:15 «Blackstone | BlackRock» поруч | «So by Schwartzman's own account, BlackRock got the rock in its name from Blackstone's founder.» (190,56) | **Payoff на відкритий loop 0:33** (відповідь «чи BlackRock = Blackstone»), але лише часткова |
| 3:18–3:30 | 3:18 **Q-бульбашка «So they're basically cousins?»**; 3:21 двоє дітей-«братів» у однакових футболках перед будинком (метафора: «two kids from the same house»); 3:24 один вантажить мішок, інший — повний рюкзак; 3:27 обидва сміються | «More like two kids from the same house. One grew up buying whole things… and the other… tiny slices of almost everything.» | Метафора рідних: відносини компаній → людські |
| 3:30–3:51 | Зал ради: 3:30 два керівника (Schwarzman, Fink), портрети на стіні; 3:33 коло «40% / 40%» + золотий сектор працівників; 3:36 нахмурений голова; 3:39 мітка **«REFUSED»**; 3:42 **«SOLD»**, порожні крісла, Fink відкинувся; 3:45 Fink сумний; 3:48 графік **BlackRock $15.5 trillion** vs. крихітний Blackstone; 3:51 червона мітка **«ABOUT 11 TIMES»** | «1994, the family split… Schwarzman refused. Blackstone sold its stake that same year, so the man who pushed for the rock had let it go. Today, BlackRock manages $15.5 trillion… about 11 times Blackstone.» | **Повернення до BlackRock: драма розлучення + масштаб (11×)** |
| 3:54–4:06 | 3:54 тепла лампа, Schwarzman пише в щоденнику; 3:57 червоний фон, розкрита книга; 4:00 підкреслене «far bigger»; 4:03 сумний Schwarzman; 4:06 Kid-ведучий на майданчику, усміхається | «Years later, Schwarzman looked back… his firm's market value would almost certainly be far bigger. Then he put it in five words. It was a colossal mistake.» | **Емоційний пік Act I (жаль)**: цитата-визнання помилки |
| 4:06–4:10 | Kid-ведучий: «But Blackstone still had its own game, and that game runs on borrowed money.» | Хук-міст до Act II («borrowed money») | Переходи між актами несуть **нову обіцянку** |

### ACT II — «The borrowed lemonade stand» (4:10–6:20) — серцевина формату: метафора

| Час | Кадр | Мова | F |
|---|---|---|---|
| 4:12–4:21 | Майданчик: kid-ведучий (чорна футболка з сірою смугою — «Blackstone kid») + троє друзів по краях; 4:18–4:21 кіоск «Lemonade» + табличка **«For Sale» + ярлик «$100»** | «There's a lemonade stand on the corner for sale, and the price is $100.» | Світ метафори; **ціна = ціле число, яке легко тримати в голові** |
| 4:24–4:30 | Друзі складають гроші (виключно **$30** з мішка); **4:27** позикодавець у зеленому плащі/капелюсі (стіл «Loans»); 4:30 папірець **«IOU $70»** на кіоску | «his friends hand him $30… He borrows the other $70… The stand itself has to pay that loan back.» | Механіка леверіджу **візуалізована як 30 + 70 = 100** |
| 4:33–4:42 | Ремонт кіоску: нова вивіска «Ice-Cold Lemonade», довша черга; продаж (хлопець із мішком); 4:42 мітка **«LOAN PAID FIRST»**; позикодавець сидить біля столу | «fixes it up with a new sign, colder lemonade… sells the stand. The loan gets paid off first» | Покроково (3 кроки Buy-Fix-Sell) |
| 4:45–4:51 | Чорна дошка: «The Stand» (малий стос монет) vs. «Their Pile» (малий стос монет): 4:48 «Their Pile» росте швидше за «The Stand» зі стрілкою вгору; 4:51 мітка **«THE WHOLE GAME»** | «their small pile grew much faster than the stand did. That's the whole game, on one street corner.» | **Мета-формулювання: «це і є вся гра»** — глядач відчуває, що «зрозумів» |
| 4:54–5:03 | Документ «Blackstone Annual Filing — Risk Factors» (4:54); графік «How a Buyout Gets Paid For»: 4:57 лише зелений «Own money», 5:00 червоний **«70% or More» (Borrowed/Debt)**; 5:03 графік «Wins Bigger / Losses Too» | «In grown-up words, that's a leveraged buyout. And Blackstone's own filing warns that debt can be 70% or more… Borrowing makes the wins bigger, and the losses, too.» | **Перехід «дитяче → дорослий термін» + доказ-документ** |
| 5:06–5:15 | Біржа/дошка: **IPO** — Schwarzman і Peterson з піднятими руками під табличкою «The Blackstone Group»; 5:12 Timmy із телефоном; табло «BX» зелене; 5:15 діаграма «Blackstone» з золотим сектором; 5:18 лід **«$3 BILLION SLICE»**, «No Votes» | «In June 2007, Blackstone itself goes public… A fund set up by China's government buys a $3 billion slice, with no votes.» | «Тепер дивись, як виграш відбувається насправді» (3:07 → контекст) |
| 5:21 | Цитата **«I chose China without hesitation.»** | | Сильна цитата-«гачок» |
| 5:24–5:33 | Сейф; Peterson у кадрі з написом **$1.92 Billion** + стос; 5:27 Schwarzman; **5:30 документ «Salary»**; 5:33 діаграма «Profits» + мітка **«A BIG SHARE OF THE PROFITS»** | «Peterson gets about $1.92 billion, and Schwarzman gets… $684 million. His promised salary is just $350,000, plus a big share of the profits. **So remember that.**» (330,4–336,3) | **PLANT (посадка деталі) — payoff на 10:06–10:18** |
| 5:36–6:06 | Hilton Hotels (екстер’єр, жовті вікна); 5:42 цінова таблиця «Yesterday's price / Blackstone pays» (+40%); 5:48 жовта табличка **«$26 Billion»**; 5:51–5:54 Jon Gray у вестибюлі, lower-third «Jon Gray», цитата «…for us than Hilton.»; 5:57 графік «Hilton Buyout: Who Paid?» → «About 1/5 — Fund's Own Cash»; 6:00 кіоск з будинком Hilton і табличкою **«Borrowed»** | «It's the lemonade stand, but with hotels.» (361,9) | **Перша прив’язка метафори до реального випадку** (callback #1) |
| 6:03–6:15 | Hilton вночі→захід сонця (час проходить, 11 років); 6:09 графік **«Hilton: Profit at the Final Exit — About $14 Billion»**; 6:12 вулиця з табличками «For Sale» (кадрів 6:12–6:18 ряд будинків множиться) | «at its final exit, the industry counted about $14 billion of profit. But not long after… America's housing market crashed, and all over the country, houses went up for sale.» | **Перемикач-хук до Act III: «багато будинків на продаж»** |

### ACT III — «Blackstone buys the neighborhood» (6:20–8:35)

| Час | Кадр | Мова | F |
|---|---|---|---|
| 6:24–6:36 | Аукціон забору: аукціоніст із молотком; мітка **«Foreclosure Auction»**; 6:27 штамп року **2012**; 6:30 бульбашка-«пауза»; 6:33 кіоск «Houses» (метафора) | «Invitation Homes… Its plan was the lemonade stand, but with houses. Same three steps, bigger stand.» | callback #2; «той самий шаблон, але більший кіоск» |
| 6:36–6:57 | Дошка: **«Bought at Auction, As Is»** — 10 будиночків, 3 червоні (≈3 з 10, 6:45); 6:48 мітка **«STEP TWO: FIX IT»** + будівельники у касках; 6:54 плашка **«$25,000 per Home»** | «Step one, buy it… about three in 10. Step two, fix it… more than $1.2 billion… about $25,000 per home.» | Три кроки: структура = **числа + піктограма на кожен крок** |
| 6:57–7:09 | Розріз будинку: «3 Bedrooms», потім «2 Bathrooms»; 7:03 «For Rent»; 7:06 вулиця, **«About 48,000 Homes»**; 7:09 **Q-бульбашка «So my landlord could be a fund?»** | «A typical one had three bedrooms and two bathrooms. The kind of house you might rent yourself.» | **Ідентифікація глядача + Timmy ставить його питання** |
| 7:12–7:21 | 3 орендарі стоять на вулиці; 7:15 «Invitation Homes — INVH», мітка **«STEP THREE: SELL IT»**; 7:18–7:21 діаграма «Blackstone Kept a Majority» | «Step three, sell it. Invitation Homes sold shares to the public.» | Крок 3 |
| 7:24–7:33 | Стіл у прожекторі: сертифікати «Share», штамп **«November 2019»**; 7:30 стос росте → **«About $1.73 Billion»** | «In November 2019, it sold almost all of the last ones… $1.73 billion.» | Payoff суми (гроші як «будівля з кубиків») |
| 7:36–7:45 | «Invitation Homes» будівля; 7:39 мапа США з червоними будиночками **«About 86,000 Homes»**; 7:42 бізнесмен з мішком на вулиці | «Today, Invitation Homes is its own public company… The fund got its cash, and the houses stayed rentals.» | Наслідок для реального життя (орендарі) |
| 7:48–8:09 | Штамп **«January 2024»** (7:48); 7:51–7:54 **«About 38,000 Rental Houses»** (End of 2023); 7:57 **«$3.5 Billion for the Shares»**; 8:00–8:03 Timmy біля будинку з табличкою «Tricon», мітка **«WALL STREET BOUGHT HIS LANDLORD»**; 8:06–8:09 підйомний кран + будівництво (нюанс «to be fair»: план будувати нові будинки) | «Remember Timmy's landlord? That's this one. Timmy ran from Wall Street, and Wall Street bought his landlord. To be fair, the deal came with a plan to build, too…» (476–492) | **Payoff хука 0:45 (callback через 7 хв)** + баланс «to be fair» |
| 8:12–8:30 | Timmy на кухні з аркушем; 8:15 «What the Filings Show» (документ); 8:18 мапа США густо вкрита будиночками; 8:21 порожній аркуш (пауза); 8:24 «The Pattern» — штампи **Buy**, **Fix** (+ **Rent**, **Sell** 8:27, обведено колом); 8:30 «Sold» будинок | «So did Blackstone make houses unaffordable? The filings can't settle that… But they do show the pattern. Buy, fix, rent, sell. It never changed.» | **Чесна межа знань + формула «Pattern» (4 штампи)** |
| 8:33–8:35 | Сейф «Blackstone Fund», Timmy хмуриться; чорна картка ACT IV | «Selling a house is easy. Getting your own money back out of Blackstone is not always so easy.» | **Cliffhanger-міст (loop)**: «не завжди так легко повернути гроші» |

### ACT IV — «The fee that always gets paid» (8:35–11:35) — «контракт уваги»

| Час | Кадр | Мова | F |
|---|---|---|---|
| 8:39–8:45 | Секундомір 8:39 мітка **«3 MINUTES»**, стрілка біжить; 8:42 Timmy усміхається, стос грошей; 8:45 класна дошка + **Mike** (lower-third «Mike»), 4 порожні квадрати | **«Pay close attention for the next three minutes, because this is where the real money is made.»** (515–521) | **Явний контракт уваги: час + винагорода («тут справжні гроші»)** |
| 8:48–8:57 | Фасад «Pension Fund» зі США-прапорами; Sarah (медсестра, стетоскоп), Mike (вчитель), Dave (пожежник з бородою) тримають конверти; 8:54 Blackstone з банкою; 8:57 Sarah і Timmy біля дошки | «Meet Sarah the nurse, Mike the teacher, and Dave the firefighter…» | **Нові «мікро-герої»: професії, що викликають довіру/емпатію** |
| 9:00–9:21 | Дошка «What happens to Sarah's money?» (9:00); «Step 1» (9:03) → «Step 2» (9:06); 9:09–9:12 шлагбаум «Blackstone Buyout Fund», мітка **«UP TO ABOUT $1.75 A YEAR»** (Sarah з мішком «$100»); 9:15–9:18 «Step 3» фабрика, мітка **SOLD**; 9:21 «Step 4» | «Step one… $100. Step two, Blackstone charges a yearly fee… about $1.75 a year. Step three, buys, fixes, sells, with borrowed money on top. Step four, the profit gets split…» | **Покрокова нумерація на білій дошці + одна герой-сума ($100)** |
| 9:24–9:33 | Кухня, пиріг «profit» (9:24), 9:27 Sarah сміється, 9:30 Blackstone-костюм із мітками **«UP TO 20%»**; 9:33 коло зі сектором **«carried interest — up to 20%»** | «Sarah's side gets the first slice… After that, Blackstone can keep up to 20 percent… carried interest.» | **Пиріг = розподіл**; термін подається **після** образу |
| 9:36–9:42 | Два стеки «$100 → doubles»; 9:39 Blackstone-блок «about $20»; 9:42 документ **«Management fees received are not subject to clawback.»** | «if Sarah's $100 doubles, Blackstone's slice… about $20. In the yearly fee, Blackstone's filing says it is not subject to clawback.» | **Числовий приклад → юридичний доказ** |
| 9:45–9:51 | Sarah біля шлагбаума з пустим екраном; 9:48 мітка **«DOESN'T HAND THE FEE BACK»** | «In plain words, it doesn't hand the fee back. Win or lose.» | **Ключова теза («win or lose») — перше згадування** |
| 9:51–10:06 | Мапа США з крапками (9:51); 9:54–9:57 юрба, мітка **«OVER 135 MILLION PENSIONERS»**; 10:00 графік «Where Blackstone's money comes from — roughly 3/4»; 10:03–10:06 «wealthy families» + «everyday savers», Timmy з грошима | «Multiply Sarah by millions… roughly three-quarters from big institutions… and the rest from wealthy families and everyday savers, maybe even you.» | Масштабування і **«maybe even you»** |
| 10:09–10:18 | Графік «Schwarzman's pay, last year» (10:09–10:12): «$350,000 salary» (малий круг); 10:15–10:18 Schwarzman у кабінеті, на столі гора грошей + ярлики «incentive fees» / «carried interest» | «And remember Schwarzman's promised salary? … $350,000. But his total pay was about $126 million. And most of it came from carried interest and incentive fees.» (606–623) | **Payoff плант-у з 5:30 (≈4 хв 40 с)** |
| 10:21–10:42 | Вивіска «Blackstone» (10:21 мітка **«THE CATCH»**), Timmy стоїть з грішми, черга силуетів; 10:30 вивіска **«BREIT»**; 10:33 мітка **«LIMIT»** на дверях, юрба; 10:39 таблички «at most 2% a month» / «at most 5% a quarter» | «Now, here's the catch. And it matters if you're an everyday saver… BREIT… its rules always had a limit on how much money could leave. 2 percent… a month, and 5 percent a quarter.» | **«The catch» — мікро-хук до ключового ризику; побудова напруги через «двері і юрба»** |
| 10:42–11:00 | Ніч (зміна палітри: синьо-чорна, ліхтарі): 10:42 «End of 2022» + черга; 10:48–10:51 графік «BREIT: requests paid out — **43%** November, December (…)»; 10:54 Q-бульбашка **«Wait. They can't just take their money back?»**; 10:57 темна вулиця, мітка LIMIT | «At the end of 2022, too many people asked for their money at once. In November, 43 percent… in December, just 4 percent. Wait, they can't just take their money back? Not all at once, Timmy.» | **Найтемніший момент: зміна палітри на «ніч» = страх; питання глядача** |
| 11:00–11:21 | День («That January»): BREIT фасад; 11:03 Університет Каліфорнії (брама) + професор; 11:06 **«$4 BILLION»**; 11:09 **«$1 BILLION OF ITS OWN HOLDINGS»**; 11:12–11:18 мішок над будиночками «own holdings»; рядок **«minimum 11.25% a year»**; 11:21 «a floor» | «a giant new investor arrived. The University of California put in $4 billion. Blackstone pledged $1 billion of its own holdings… a minimum return of 11 and a quarter percent a year.» | **Контраст: «підлога» для гіганта vs. обмеження для простих людей** |
| 11:24–11:36 | Дві панелі: «one giant investor — a floor» vs. «everyday savers — … (Timmy у черзі)»; 11:27–11:33 Schwarzman за столом + скибочка пирога; 11:33 мітка **«WHO TAKES A SLICE OF BLACKSTONE?»**; 11:36 ACT V | «one giant investor got a floor under its return, while everyday savers kept the same limits. Which raises a strange question… who takes a slice of Blackstone?» | **Кульмінація Act IV + ПЕРЕВЕРТНЕ питання як міст у Act V** |

### ACT V — «Wait… who owns Blackstone?» (11:35–13:20)

| Час | Кадр | Мова | F |
|---|---|---|---|
| 11:39–11:51 | Документ «Blackstone's yearly report: Biggest outside shareholders — Common stock»; 11:42 кругова діаграма «Biggest outside owners of Blackstone's common stock», 11:45 **Vanguard «About 7–8%»**, 11:51 **BlackRock «About 6%»** (темний сегмент) | «At the top of the outside owners is Vanguard… right behind it, with about 6 percent, is BlackRock. Yes, the same BlackRock that Blackstone let walk out the door.» | Payoff **BlackRock-loop (3-й раз)** — несподіваний поворот |
| 11:54–12:00 | Двоє в офісі з чорною скелею на столі (11:54); Schwarzman біля будинку «Blackstone» (11:57); **12:00 Q-бульбашка «Hold on. BlackRock owns part of Blackstone?»** + чорна скеля на дошці | «The kid that left home now owns a piece of the house.» | **Метафорична фраза-афоризм; Timmy озвучує подив** |
| 12:03–12:21 | 12:03–12:09 торт «Blackstone» з червоним сектором «Schwarzman ≈1/5» (мітка «The whole company, partnership units included»); lower-third «Stephen Schwarzman»; 12:12–12:18 «Special share» на постаменті, мітка **«PRESIDENT»** (Jon Gray); **12:21 «змовник у фольгованій шапці» біля дошки з червоними нитками** | «Schwartzman… owns about a fifth… one special share sits on top… John Gray, now the president, is named to take over… **Before you put on a tinfoil hat, none of this is a secret.**» | **Гумор + превентивне зняття «конспірології»; доказ — «все у filing»** |
| 12:24–12:33 | Документ «Blackstone's own filing: Biggest owners / Special share / Jon Gray, president»; 12:27 Sarah-подібна жінка за стійкою «Pension Fund — Sign up»; 12:30 синя «машина Blackstone» з лійкою, манометром і стосом; 12:33 мітка **«$481 BILLION»** | «It's all printed in Blackstone's own filing, and nobody forces a pension to sign up. To be fair, the machine pays other people, too. $481 billion in gains…» | **Баланс (to be fair) + введення нової метафори «Машина»** |
| 12:36–13:20 | «Банки пенсій» (12:36); три листи-радість (12:39); телефон «Blackstone stock — Dividend paid» (12:42); графік **«About 85% Paid out as dividends»** (12:45); 12:48–13:12 **Машина Blackstone**: «Other people's money» падає в лійку (12:51) → «Borrowed money» (12:54) → «Pensions» банка (12:57–13:00) → «Fee» циферблат (13:06) → зображення будинку/документа всередині (13:09); Timmy нахмурений (12:48, 13:12) | «So, is Blackstone a villain? Not by the math. It's a machine. It takes other people's money. It borrows more on top. And it charges for minding it. When a bet wins, the pensions win. And Blackstone wins a slice. When a bet loses, the pensions take the hit. But the yearly fee was already paid… That's the real engine. Not the deals, but the pile.» (766–793) | **ГОЛОВНА ТЕЗА ВІДЕО (thesis reveal): «двигун — не угоди, а купа (AUM) + комісія»** ← «the part almost everyone gets wrong» (hook інсайту) |

### ACT VI — «The AI Endgame» (13:20–15:49)

| Час | Кадр | Мова | F |
|---|---|---|---|
| 13:15–13:20 | Конвеєр: будинок з червоними штампами «Buy it», «Fix it» (13:15), 13:18 лічильник «Fee»; чорний екран «Act 6» (13:20–13:22) | «Buy it. Fix it. Sell it. And charge a fee the whole way.» (793–799,8) | **Підсумок формули** перед новим актом (механічна метафора: конвеєр) |
| 13:21–13:39 | 13:21 висотка Blackstone; 13:24–13:27 Timmy з телефоном, **фото летять у хмару**; 13:30 склад-дата-центр, гроші летять до дверей, штамп **2021**; 13:33 мітка **«ABOUT $10 BILLION» (QTS)**; 13:36–13:39 коридор серверів, Timmy усміхнений | «So, what does Blackstone want to own next? Think about every photo you've ever saved to the cloud… In 2021, Blackstone bought… QTS for about $10 billion» | **Нова обіцянка (what's next)** + **персональне «твої фото»** (callback 0:09) |
| 13:42–13:51 | 13:42 стовпчикова діаграма будинків-дата-центрів з червоними/синіми будинками «Biggest US data center operators, by Blackstone's count» (QTS 5-й); 13:45 «…in the world, as Blackstone says»; 13:48 QTS стає першим, мітка **«LARGEST IN THE WORLD»** | «Back then… it was the fifth largest in the U.S. Today, Blackstone says QTS is the largest data center operator in the world.» | **Анімація «підйому» в рейтингу: 5-й → 1-й** |
| 13:51–14:03 | Кабінет Schwarzman (lower-third «Latest results»); 13:54 цитата **«Including AI and energy infrastructure.»**; 13:57 ноутбук «Stock market — Data center trust — Buy»; 14:00–14:03 табло «New listing» → **«B X D C»** друкується | «And in May, it found a way to let you buy into data centers, too, a new trust called BXDC…» | **«Ти теж можеш купити»: пряме залучення, шлях до дій глядача** |
| 14:06–14:30 | NYSE з прапором США, 14:09 **«ABOUT $1.9 BILLION»**; 14:12 документ «BXDC announces a deal — November 16 — Amazon Web Services»; 14:15 діаграма «BXDC's stake in the new buildings — **$5 BILLION**»; 14:18 **«13 BRAND-NEW BUILDINGS»**; 14:21 «Amazon Web Services»; 14:24 документ «Lease — Amazon Web Services leases back all of them — **UP TO 32 YEARS**»; 14:27 «Cash raised» + «BXDC»; 14:30 **«ABOUT $2.5 BILLION»** | «a giant deal, $5 billion, for a 75% stake in 13 brand new buildings with Amazon Web Services. Amazon leases back… up to 32 years. And how is it paid for? With the cash the trust raised, plus about $2.5 billion of new mortgage loans. Borrowed money, again.» | **Фінальний випадок — той самий шаблон (cash + борг)**; підтвердження формули |
| 14:33–14:57 | «Mortgage loans» (14:33); **календар «December» → «DECEMBER 31»** (14:36–14:45), `Deal deadline` на екрані зали ради (14:39); крани/кубики (14:48); 14:51 «January → Full-year results» | «And this deal already has a date on it. If it hasn't closed by the end of the year, either side can walk away… watch December 31st. It's the first real test… Then, in late January… Blackstone reports its full year.» (875–905) | **Відкритий loop у реальному часі — «стеж за календарем»** (виходить за межі відео → рестарт інтересу/повернення, коментарі) |
| 15:00–15:33 | Дошка: чорна скеля → коло «Pension → Blackstone → Hotel/house/data center → Fee» (15:03) + штамп **1985**; 15:06 Timmy: 4 кружечки; 15:09 «Pension Fund → Blackstone»; 15:12 Hilton + гроші; 15:15 дата-центр «Fee»; 15:18–15:21 BlackRock-будівля, чоловік тримає слайс пирога; **15:24–15:27 скеля у центрі «павутини» доріг до будиночків** (Timmy здивований); 15:30 лимонадний кіоск + Blackstone-костюм, 15:33 Timmy сміється | «Think about the closed loop… since 1985… Win or lose. And even BlackRock, the firm Blackstone let go, now owns a piece of Blackstone. Timmy tried to stay away from Wall Street. Every road led back to the same Blackstone.» | **Замкнене коло (recap), bookending: повернення чорної скелі та метафори кіоска** |
| 15:36–15:49 | Schwarzman за столом зі скелею; **15:39 цитата «I told him that bigger was better.»** (повтор цитати з 3:06 → тепер з новим сенсом); 15:42 Timmy серйозний; **15:45–15:48 дві панелі: «будинок | дата-центр» — чорна скеля сідає на дах будинку і всередину дата-центру** | «Blackstone didn't need a secret plan… borrowed money for the lemonade stand, fixed the sign, and kept a slice of every glass… So here's my question for you. If one firm can own your landlord and the buildings behind your cloud, is bigger really better?» | **Фінальне ПИТАННЯ ГЛЯДАЧУ (комент-тригер)**; візуальний «стрілок»: скеля = Blackstone присутня в кожному дому |
| 15:50–16:07 | Бежевий фон, «SUBSCRIBE!» (рукописний червоний шрифт, ~17 с) | — | **End-card (CTA)** — окремо від емоційного фіналу |

---

## 2. Hooks (Етап 2)

### 2.1 Перший hook (0:00–0:18)
Не «блискавка», а **трикрокова «драбина»**:
1. **0:00–0:06 — Персона + упередження.** «Meet Timmy… doesn't trust Wall Street» — глядач одразу приєднується до героя-скептика. Візуальний шум = мінімальний (клас, дошка). *Слабке місце:* 6 с без зовнішнього конфлікту; утримується фразою «doesn't trust Wall Street» і яскравою палітрою.
2. **0:06–0:12 — Три миттєві «заякорення».** Оренда → пенсія → фото. Кожне — 2–3 с, нова локація (3 зміни кадру за 6 с).
3. **0:12–0:18 — «Except…» + редагована вивіска.** Слово «Except» = розворот очікувань (pattern interrupt у мові); чорна пляма на будівлі = візуальна «відсутня інформація»; ім’я «Blackstone» вимовляється на 18,2 с — **розв’язка за 6 с**. Далі на 18 с ще один шок («more than Switzerland»).

### 2.2 Visual hooks
| Hook | Таймкоди | Механізм |
|---|---|---|
| Бар-чарт «росте» синхронно із словами | 0:18–0:26; 3:48–3:51; 5:57–6:09; 10:48–10:51 | Рух стовпця = підказка очам; чисельне порівняння стає «подією» |
| Червона мітка-штамп із однією цифрою | 0:57, 1:12, 1:21, 1:24, 1:30, 1:39, 1:57, 3:39, 3:42, 3:51, 4:42, 4:51, 5:18, 5:33, 6:48, 7:06, 7:15, 8:03, 8:39, 9:12, 9:30, 9:48, 9:57, 10:21, 10:33, 11:06, 11:09, 11:33, 12:18, 12:33, 13:33, 13:48, 14:09, 14:18, 14:24, 14:30, 14:45 | **Одна цифра/слово на екрані = одна ідея; шрифт великий, нахил ≈−3°, червоний** |
| Стоси грошей як вимір | 1:27–1:33, 5:24–5:27, 7:30–7:33, 10:15–10:18, 12:30–13:12 | Розмір = величина; діти розуміють без цифр |
| Документ із коричневим столом (+ телефон, кава, клавіатура) | 4:54, 5:30, 8:15, 9:42, 11:39, 12:24, 14:12, 14:24 | «Показати докази» = довіра + мікро-пауза без зміни теми |
| Мапа-силует із червоними крапками | 1:21–1:24, 7:39, 8:18, 9:51 | Масштаб/поширення («всюди») |
| Чорна «скеля» (мотив) | 0:42, 0:57, 1:06–1:09 (під містом), 3:15, 11:54, 12:00, 15:00–15:48 | Візуальний символ Blackstone, **«присутній у кожному кадрі, що про нього»** |
| Зміна «кліматичного режиму» (день → захід → ніч) | 6:03 (захід), 10:42–11:00 (ніч — BREIT) | Емоційна температура: ніч = ризик/страх |
| Контрастні «чорні» акт-картки | 1:49, 4:10, 6:20, 8:35, 11:35, 13:20 | Hard-reset, 2–4,3 с темряви після щільних 2+ хв |

### 2.3 Verbal hooks (дослівні шаблони → див. `hooks-library.md`)
- «Except every one of those things…» (0:12) — розворот.
- «Wait, …? Isn't that …?» (0:33; також 10:54, 12:00) — питання глядача.
- «And just for minding all of it … $24 million in fees. Every single day. That's more than you'll probably earn in your whole life.» (1:23–1:36).
- «So how did a firm whose first 400 letters brought in nothing end up this big?» (1:36).
- «Pay close attention for the next three minutes, because this is where the real money is made.» (8:35).
- «Now, here's the catch. And it matters if you're an everyday saver.» (10:21).
- «Which raises a strange question…» (11:25).
- «Before you put on a tinfoil hat…» (12:21).
- «And that's the part almost everyone gets wrong.» (13:13).
- «So here's my question for you.» (15:41).

### 2.4 Psychological hooks
| Механізм | Де | Чому працює |
|---|---|---|
| **Identification (проксі-герой)** | 0:00–0:12, 7:09, 8:00–8:03 | «Усе саме про мене»: орендар, пенсіонер, користувач хмари |
| **Self-relevance / personal stakes** | 1:03, 1:33, 10:03, 13:25, 15:41 | «for you», «maybe even you» |
| **Scale shock** | 0:21–0:26, 1:30–1:36, 3:48 | Порівняння з Швейцарією / твоїм життям |
| **Underdog → giant** | 1:36, 1:51–2:03, 2:30–2:42 | Парадокс «нуль листів → $1.4 T» |
| **Irony / regret** | 3:30–4:06 | «The man who pushed for the rock let it go» |
| **Fairness / injustice** | 9:48, 10:33, 11:15–11:36 | Підлога для гіганта vs. ліміт для звичайних |
| **Fear of loss** | 10:42–11:00 | Ніч + юрба + «can't take their money back» |
| **Conspiracy-curiosity + defusal** | 12:21–12:30 | Дає відчуття «таємниці», але розвінчує її — повага до глядача |
| **Insider knowledge** | 13:13 | «Те, що майже всі розуміють неправильно» |
| **Forward-looking anticipation** | 14:36–14:57 | «Стеж за 31 грудня» |
| **Anchoring** | $100 → $30 + $70 | Легкі числа, на яких тримається складне |

### 2.5 Curiosity gaps / open loops (відкрито → закрито)
| # | Питання | Відкрито | Закрито | Утримання |
|---|---|---|---|---|
| 1 | Яка компанія? | 0:12 | 0:18 | мікро (6 с) |
| 2 | Blackstone ≠ BlackRock? | 0:33 | частково 3:15; драма 3:30–4:06; **«сюрприз» 11:51–12:00** | **11 хв, 3 «віддачі»** |
| 3 | Як 400 листів → гігант? | 1:36 | поступово до 8:30 (формула) і 13:07 (механізм) | весь ролик |
| 4 | Чи «все легально»? | 1:44 | 12:30–12:51 («не лиходій — машина») | 11 хв |
| 5 | Salary $350 000 («So remember that») | 5:36 | 10:06–10:18 ($126 млн) | **4 хв 30 с** |
| 6 | «Почекай — реальний виграш» | 5:07 | Hilton 5:36–6:09 | 1 хв |
| 7 | Кому належить Blackstone? | 11:25 | 11:39–12:30 | 1 хв |
| 8 | Що Blackstone хоче наступним? | 13:19 | 13:21–14:30 | 1 хв |
| 9 | Чи закриється угода 31 грудня? | 14:36 | **за межами відео** | вихід |
| 10 | «Чи більше = краще?» | 15:41 | **комент-дискусія** | вихід |

### 2.6 Pattern interrupts
1. Чорні акт-картки (6) — 109, 250, 380, 515, 695, 800 с.
2. Q-бульбашки Timmy (0:33, 3:18, 7:09, 10:54, 12:00).
3. Перемикання «фабрика → доросла дошка → метафора» кожні ≈20–40 с.
4. Нові «ролі» мовця: Kid-ведучий (1:12, 4:06) vs Timmy vs відповіді-цитати.
5. Смішний образ: tinfoil-hat (12:21); Peterson «Lehman Brothers» табличка (2:03); «жертва» — порожні крісла (3:42).
6. Емоційна температура: ніч (10:42), червоний фон книги (3:57).

### 2.7 Emotional hooks
Подив (0:21, 1:30) → емпатія до невдахи (2:00, 2:27) → вдячність (2:42) → іронія (3:36–4:06) → цікавість-гумор (4:24–4:48) → тривога (10:21–11:00) → обурення (11:15–11:36) → полегшення/гумор (12:21) → «усвідомлення» (12:51–13:13) → очікування (14:36) → роздум (15:41).

### 2.8 Re-hooks (за 2–3 хв)
Кожен акт відкривається: (а) чорною карткою; (б) **новою обіцянкою** в останній фразі попереднього акту: «that game runs on borrowed money» (4:05), «America's housing market crashed» (6:14), «getting your own money back… not so easy» (8:28), «who takes a slice of Blackstone?» (11:28), «what does Blackstone want to own next?» (13:19).

---

## 3. Взаємодія з глядачем (Етап 3)
- **Три шари голосу:** (1) **Оповідач/учитель** (безпосередньо, «you», «ask yourself», «watch December 31st»); (2) **Timmy** — учень, ставить питання у бульбашках і мімікою; (3) **історичні цитати** у білих бульбашках з серифом (реальні слова людей, 2:00, 2:42, 3:06–3:12, 5:21, 5:54, 15:39). **Не перевірено:** чи озвучені Timmy-питання іншим голосом — у транскрипті вони злиті з основним потоком.
- **Пряме звернення «you»:** 1:03, 1:33, 10:03, 13:25, 15:41; формула «If you X, Y, or Z — …» (1:03).
- **Питання:** 0:33, 3:18, 7:09, 10:54, 12:00 (Timmy); 8:35 «ask yourself a simple question» (оповідач); 11:25 «strange question»; 15:41 (глядачу).
- **Гумор:** tinfoil hat (12:21), Peterson-коробки-«офіс» (2:03), порожні крісла (3:42), «Not all at once, Timmy» (10:57 — поблажлива вчительська інтонація), «Black Pebble» (3:03) → Rock.
- **Провокація/сарказм:** «more than you'll probably earn in your whole life» (1:33); «Not by the math. It's a machine.» (12:51); «Wall Street bought his landlord» (8:03).
- **Погодження/сперечання:** «Isn't that BlackRock?» змушує глядача погодитись («я теж так думав»); «Is bigger really better?» (15:41) — відкрита дискусія без правильної відповіді.
- **Баланс/чесність** (знімає захисну реакцію): «Every step was legal» (1:44), «To be fair…» (8:06, 12:30), «The filings can't settle that» (8:11), «none of this is a secret» (12:30), «nobody forces a pension to sign up» (12:30).
- **Паузи/реакції:** міміка Timmy замінює репліки — підозра (0:03, 3:39, 12:48), подив (1:09, 8:03, 10:45, 15:27), радість (0:09, 10:30); порожні «паузи» на білій дошці (8:21, 6:36) = «дихання».
- **Живий зв’язок між «піками»:** дрібні образи (піктограма, нова цифра) кожні 3–4 с; нові «імена» (lower-third) на кожному новому персонажі (0:27, 2:03, 2:48, 5:24, 5:51, 8:45, 12:06).

---

## 4. Storytelling і retention (Етап 4)

**Каркас:** *Hook (персона + конфлікт) → Теза з масштабом → Формула → Обіцянка формату → 6 актів (кожен: хук-міст → метафора/приклад → «число-штамп» → документ-доказ → емоційний поворот → міст) → Thesis reveal (12:51–13:13) → Нова територія (AI) → Календар (open loop) → Recap-коло → Питання до глядача → CTA.*

**Темп:** 158 слів/хв, зміна кадру кожні ≈3,5–4 с; нічого не «стоїть» довше ≈6–7 с (виняток — статичні шоти 0:00–0:06, 8:21 порожній аркуш, 15:50–16:07 end-card). Швидше в Act VI (25 склейок/хв на 12–13-й хв — кульмінація «машини»), повільніше в Act II (середина, 14–15 склейок/хв), де міститься головна метафора.

**Карта утримання (якісна оцінка)** — ▲ повертає увагу, ▼ ризик відтоку, ● нейтрально.

```
Час     0   1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16
Рівень  ▲▲▲ ▲▲  ●▲  ▲▲  ▲▲▲ ▲▲  ▲   ●   ▲   ▲▲  ▲▲▲ ▲▲  ▲▲▲ ▲▲  ▲▲  ▲▲▲ ▼
        │hook│2.0│    │IPO│Hilton│Houses│4×3хв│BREIT│Mach.│AI│Cal.│Q   │CTA
```
| Зона | Таймкод | Оцінка / причина |
|---|---|---|
| ▲ Сильний вхід | 0:12–0:26 | «Except…» + Швейцарія |
| ▼ Ризик №1 | 0:00–0:11 | Спокійне представлення героя; немає цифри/конфлікту, поки не 0:12 |
| ▼ Ризик №2 | 0:41–0:57 | 16 с «факти про Tricon/pension/data-center» — кілька назв поспіль (щільність імен) |
| ▼ Ризик №3 | 1:12–1:36 (чимало цифр) | Компенсується: бульбашка питання + «$24 млн / день» |
| ● Ризик №4 | 2:24–2:42 | Фінансування «buyout fund» (абстрактно, шоу-цифри). Врятовано: Японія + цитата «No Japan, no Blackstone» |
| ▲ Пік 1 | 3:30–4:06 | Розлучення BlackRock + «colossal mistake» |
| ● Ризик №5 | 5:24–5:36 | Гроші засновників (сума, сейф) — рятує **«So remember that»** (plant) |
| ▼ Ризик №6 | 7:24–7:57 | Серія цифр про Invitation Homes (1,73 млрд, 86 тис., 38 тис., 3,5 млрд) — 33 с без Q-бульбашки; рятують штампи + пейзаж «місто» |
| ▲ Пік 2 | 8:35–8:45 | Контракт уваги «3 minutes… real money» |
| ● Ризик №7 | 9:03–9:24 | Покрокова дошка («Step 1–4») — **ризик «технічної нудьги»**, зменшений числами ($100/$1,75/20%) та мімікою Sarah |
| ▲ Пік 3 | 10:21–11:36 | «The catch» + ніч + підлога для гіганта + переворот-питання |
| ▲ Пік 4 | 11:51–12:30 | BlackRock = власник Blackstone + tinfoil gag |
| ▲ Пік 5 | 12:51–13:12 | Тезис («Not the deals, but the pile») — «Машина» |
| ● Ризик №8 | 13:42–14:30 | Дата-центри + BXDC: ще одна серія назв/цифр/мітки; рятує календар (14:36) |
| ▲ Фінал | 15:41–15:48 | Питання глядачу + візуальна «скеля» на будинок |
| ▼ Drop-off | 15:50–16:07 | End-card без мови 17 с — природний вихід |

**Жарти/емоційні моменти по тривалості:** гумор кожні ≈2–3 хв (2:03 Lehman, 3:03 Black Pebble, 3:42 порожні крісла, 12:21 tinfoil); емоційні піки кожні 2–3 хв — Act-пропорційно.

**Фінал:** (1) формула вдруге на конвеєрі (13:15); (2) закрите коло (15:00–15:33); (3) bookend-цитата (3:06 → 15:39); (4) питання глядачу (15:41); (5) End-card.

---

## 5. Візуальний стиль і монтаж (Етап 5)

| Елемент | Спостереження |
|---|---|
| **Стиль** | Плоска 2D-векторна «мультяшка» з товстими нерівними контурами; круглі голови, мінімальні обличчя (точка-око, дуга-брова, проста усмішка); паличні руки + вказівка-указка |
| **Палітра** | Кремово-бежеві інтер’єри; небесно-блакитні екстер’єри; теплі коричневі офіси/«документні» столи; навколо — **три акцентні кольори:** глибокий червоний (мітки/штампи/«ризик»), темно-синій (бренд Blackstone, вивіски), золотий (Pension/«pile», стопки); зелений = гроші/профіт; чорний = Blackstone («скеля», пляма-цензор) |
| **Освітлення** | Прожектор-вінь (радіальна «плями») на «доказових» сценах (коричневий фон) — 3:54, 5:30, 7:24–7:33; м’який день у «метафорі»; **ніч** для ризику (10:42–11:00) |
| **Композиція** | Фронтальна «театральна сцена», персонаж ліворуч/праворуч, **порожній простір під цифру** (мітка/діаграма); правило «один об’єкт — одна ідея»; дошка займає 60–80% кадру для даних |
| **Дизайн персонажів** | **Тримається силует+колір:** Timmy (чубчик + помаранчева толстовка), Schwarzman (сиве волосся, темний костюм), Peterson (лисий, окуляри, сірий костюм), Fink (окуляри, червона краватка), Jon Gray (світлий коричневий пробір, жовта краватка), Sarah (рудувате волосся, голубий халат, стетоскоп), Mike (коричневий пальто, вуса), Dave (каска, борода), Kid-ведучий (руда голова, червоний светр, рюкзак → у майданчикових сценах чорна футболка зі смугою), позичальник (зелений плащ, капелюх) |
| **Фони** | Повторювані «сети» (клас, майданчик, офіс, пекарня, аукціон, зал ради, кабінет, сервер-коридор) → **повторне використання активів = швидкий продакшн + впізнаваність** |
| **Анімація** | Мінімальна: «ріст» стовпців/сегментів, drift камери (наїзд/виїзд), перехід «слайд-панель» (14:15–15:45), падіння купюр (13:30), друк тексту (картки), маятники/годинник |
| **Монтаж** | ≈242–279 різких змін = ≈15–18/хв; **плавні переходи** ≈14 за відео; кожні ≈2,3 хв чорна картка 2–4,3 с |
| **Звук/музика** | Безперервне аудіо, тиш ≥0,8 с — немає; **музику й SFX не розділено — не оцінюю** |
| **Синхронізація** | Стовпець росте (0:18–0:21) = «manages $1.4 trillion» (18,8–23); мітка «BUY IT» (0:30) = слово «Buy it» (30,3–32); QTS піднімається (13:42–13:48) = «fifth… largest in the world»; календар «December 31» = «watch December 31st» (885–891) |
| **Текст/субтитри** | Жодних постійних сабів; текст = (a) червоні **мітки-ключові цифри** (великий напівжирний гротеск), (b) серифні бульбашки-цитати, (c) lower-third імена (рукописний/гротеск білий з тінню), (d) дрібні рядки джерел під графіками («Sources: …») для довіри, (e) курсивні штампи років |
| **Ключові елементи впізнаваності** | Timmy + помаранчева толстовка; whiteboard-графіки з джерелом; червоні мітки; чорні акт-картки; «скеля»; метафора кіоску; документи на коричневому столі; Q-бульбашки |

> **Обмеження:** джерела дрібного тексту на графіках (напр. «IMF World Economic Outlook», «Private Equity International») прочитані з кадрів 512×288 — розбірливі лише частково; точні назви джерел у Skill не використовуються.
