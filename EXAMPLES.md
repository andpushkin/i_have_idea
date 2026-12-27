# Examples: what you ask and what you get

Real answers from December 2026, unedited. The commands are for Claude Code; in other agents, see [how to ask](README.md#other-agents).

The facts were checked against the linked pages where those could be opened. Some sites block automated checks, and prices and facts may have changed since.

- [1. A clear no, then the full report](#1-a-clear-no-then-the-full-report)
- [2. Not enough evidence](#2-not-enough-evidence)
- [3. An idea in a Markdown file](#3-an-idea-in-a-markdown-file)
- [4. An idea in another language](#4-an-idea-in-another-language)
- [5. An idea that is too vague](#5-an-idea-that-is-too-vague)
- [6. A file with several ideas](#6-a-file-with-several-ideas)
- [7. Finding an idea, then checking it](#7-finding-an-idea-then-checking-it)
- [8. Finding nothing](#8-finding-nothing)

## 1. A clear no, then the full report

**You ask**

```
/i_have_idea:idea a childcare centre for parents who work night shifts
```

**You get**

> **VERDICT: NO** (confidence: medium)  
> Parents need this, but few children stay overnight, and parent fees don't seem to cover the staffing.
>
> 1. **Problem:** Real for parents without family help. [Only 6% of Michigan providers offered overnight care](https://www.yahoo.com/news/inside-detroits-24-hour-child-100434970.html) (2022).
> 2. **Money:** A 10-hour overnight block costs [about $75-$200](https://latestcost.com/24-hour-daycare-prices-what-families-pay/) (one weak source).
> 3. **Gap:** Few centres open overnight, but UK research found [demand strongest just outside normal hours, not overnight](https://www.jrf.org.uk/report/childcare-services-atypical-times).
> 4. **Biggest risk:** A 24-hour Detroit centre [runs at a loss in a normal year](https://www.yahoo.com/news/inside-detroits-24-hour-child-100434970.html). Early in a Nova Scotia pilot, [two children stayed overnight, from 22 extended-hours families](https://www.cbc.ca/lite/story/1.7080805); it wasn't advertised.
> 5. **Not checked:** Your country's licensing rules, and whether those two centres are typical. I assumed parents pay.
>
> Say "details" for the full report.
>
> **Next:** Test a version where the employer pays. Message one local hospital's HR team today, asking how many night staff lack childcare and whether they would fund reserved places (about 15 minutes).

**You ask**

```
details
```

**You get**

<details>
<summary>The full report, from the same evidence, with no new searches</summary>

> **The idea as I understood it:** A licensed centre where parents working nights leave children to sleep. I assumed parents pay, the centre is independent, and no particular country. Most evidence is from the US.
>
> **Is the problem real?** Yes, though the overnight part looks small.
> - In Michigan, [14% of providers offered care after 6 p.m. and 6% overnight](https://www.yahoo.com/news/inside-detroits-24-hour-child-100434970.html) (2022). One mother with a 4 p.m.-4 a.m. job couldn't find anyone.
> - Shift workers' children are often [looked after by relatives or friends](https://www.pbs.org/newshour/nation/child-care-choices-limited-working-outside-9-5). Parents without that network have few options.
> - UK research found [demand greatest for an hour or so either side of the normal day](https://www.jrf.org.uk/report/childcare-services-atypical-times), rather than overnight.
>
> **Do people pay for this?** Some do, but the price evidence is thin.
> - Centres: [about $75-$200 for a 10-hour overnight block](https://latestcost.com/24-hour-daycare-prices-what-families-pay/), from one guide whose method I couldn't verify.
> - Sitters: [$75-$150 for 10-12 hours](https://trustedcare.com/costs/overnight-babysitting-rates).
> - Care.com, a seller, lists [an average starting rate of $21.67 an hour in Buffalo](https://www.care.com/cost/overnight-child-care/buffalo-ny).
>
> **Is there room?** Yes on supply. A Boston Fed brief found [under 2% of the providers it examined open evenings, overnight or weekends](https://www.bostonfed.org/-/media/Documents/Community-Development-Issue-Briefs/cdbrief42026.pdf). I read that in a search summary, not the brief itself. Scarcity may reflect poor economics as much as an opening (my inference).
>
> **What it takes to enter:**
> - Extra staff: 24-hour centres typically run [two or three shifts](https://winnie.com/resources/what-is-24-hour-daycare).
> - UK providers cited [overnight registration, unsuitable premises and unpredictable attendance](https://www.jrf.org.uk/report/childcare-services-atypical-times) as barriers.
> - Childcare expertise and a licence (assumption). I found no start-up cost.
>
> **Strongest reason against:** Night staff must be paid even when few children come (assumption), and the examples show both low use and losses.
> - The Detroit centre [ran at a loss in a normal year](https://www.yahoo.com/news/inside-detroits-24-hour-child-100434970.html), despite frequent calls from parents. Its overnight numbers fell from 17 to zero during the pandemic, which may not reflect normal demand.
> - In Nova Scotia, [two children stayed overnight, from 22 families using extended hours](https://www.cbc.ca/lite/story/1.7080805). That was early on, and it wasn't advertised.
>
> **What I couldn't check:**
> - Whether these two centres are typical. This is why confidence is only medium.
> - What happened after the Nova Scotia pilot's review.
> - Two studies: a Georgia evaluation was missing, and a scoping review came back unreadable.
> - Licensing rules where you are. For markets outside the US, my search may cover them less well.
>
> **Cheapest next test:** Before renting anything, ask one hospital, warehouse or factory to survey its night staff: how many nights they need, children's ages, current care, and what they would pay. Then ask the employer to commit in writing to funding a minimum number of places. If none will, drop the overnight version. Early-morning and late-evening care could be the better thing to test next.

</details>

## 2. Not enough evidence

**You ask**

```
/i_have_idea:idea a fixed-price service that moves small companies off VMware after the Broadcom price increases
```

**You get**

> **VERDICT: NOT ENOUGH EVIDENCE** (confidence: medium)  
> The pain is real, but fixed-price migration already exists and I found no proven gap for a newcomer.
>
> 1. **Problem:** Real, at least for small setups. A [two-host client](https://forum.proxmox.com/threads/vmware-migration-scenario-seeking-advice.183342/) is leaving over a "massive" support price hike, and its IT provider has never done a VMware migration.
> 2. **Money:** Gartner puts migration services at [$300–$3,000 per VM](https://www.gartner.com/en/documents/7511153), not specific to small companies.
> 3. **Gap:** None found. [RDEM](https://proxmox.rdem-systems.com/en/vmware-to-proxmox-migration/) (seller) offers a free audit, then a fixed price, from 1 VM up. [Fiverr gigs](https://fiverr.com/gary_kwok/migrate-your-vmware-infrastructure-to-proxmox-ve) compete too.
> 4. **Biggest risk:** Each customer buys once, and surprises eat your margin (assumption).
> 5. **Not checked:** How many small companies still need to move. The [main survey](https://www.ciodive.com/news/broadcom-vmware-migrations-costs-cloudbolt-report/812869/) covered firms with 1,000+ employees.
>
> Say "details" for the full report.
>
> **Next:** Message five local IT providers: "Would you resell a fixed-price VMware exit, and for how many clients?" About 30 minutes.

## 3. An idea in a Markdown file

**You ask**

```
/i_have_idea:idea files/repair.md
```

The file (the private notes are made up for this example):

```markdown
# Tractor repair

An independent repair service for modern farm tractors. We drive to the farm,
read the fault codes and fix the machine there.

**Customers:** crop farmers whose tractors are out of warranty and whose dealer
is far away or fully booked.

## Private notes

- Partner: Dana Kowalska, who has worked for the Hutchinson dealership
- Starting budget: $40,000
```

**You get**

> **VERDICT: YES** (confidence: medium)  
> Farmers face long repair waits, already pay independents, and there aren't enough technicians.
>
> 1. **Problem:** Real for US farmers (country assumed). [MPR](https://www.mprnews.org/story/2026/12/02/lack-of-workers-to-fix-complex-farm-machines-causes-shortage-backlog) reports a technician shortage and backlog.
> 2. **Money:** Farmers pay both dealers and independents. One [cost guide](https://swivl.tech/cost-guide/farm-equipment-repair/conroe-tx) estimates $110-$160 per hour for field work in Conroe, Texas.
> 3. **Gap:** Capacity. [Reuters](https://sg.finance.yahoo.com/news/fewer-u-tractor-dealerships-raise-101314105.html) describes a farmer whose only nearby independent shop quoted a three-week wait.
> 4. **Biggest risk:** Locked software. An [FTC settlement](https://www.dtnpf.com/agriculture/web/AG/equipment/article/2026/07/08/ftc-orders-deere-open-repair-tools) opens Deere's tools to independents, but some engine-computer functions await third-party approval. Deere's shop licence reportedly costs $5,995 a year (page unknown).
> 5. **Not checked:** Local demand, other brands' tool costs, and whether the court approved the settlement.
>
> Say "details" for the full report.
>
> **Next:** Call one crop farmer with an out-of-warranty tractor and ask what their last breakdown cost in days and dollars (about 15 minutes).

The partner's name, the dealership and the budget did not appear in any search. This idea is a close call: of four runs on this file, three said YES. One said NOT ENOUGH EVIDENCE, after all three pages it tried to open refused access.

## 4. An idea in another language

**You ask** (a service that helps freelancers in Poland recover money for unpaid invoices)

```
/i_have_idea:idea serwis, który pomaga freelancerom w Polsce odzyskiwać pieniądze za niezapłacone faktury
```

**You get**

> **VERDICT: NOT ENOUGH EVIDENCE** (confidence: medium)  
> Freelancerzy dostają przelewy po terminie, ale nie znalazłem potwierdzonej luki w istniejących usługach.
>
> 1. **Problem:** Realny: [37,7% badanych freelancerów](https://www.eska.pl/news/biznes/trudny-rynek-dla-freelancerow-ponad-82-procent-badanych-ma-problem-o-zlecenia-aa-9z3H-Hpy3-jiJZ.html) w ciągu roku dostało przelew po terminie. To spóźnienia; danych o całkowitym braku zapłaty nie ma.
> 2. **Pieniądze:** [inFakt](https://www.infakt.pl/windykacja-online/) (sprzedawca) bierze prowizję za sukces, np. 800 zł netto od 10 000 zł.
> 3. **Luka:** Niepotwierdzona. Może nią być obsługa osób bez działalności lub małych kwot (założenie).
> 4. **Największe ryzyko:** Windykację oferują już programy do faktur, np. inFakt i [FakturaXL](https://www.fakturaxl.pl/darmowa-windykacja-faktur). [Projekt ustawy](https://www.infor.pl/prawo/prawa-konsumenta/nowosci/5602737,cofniecie-zezwolenia-na-prowadzenie-dzialalnosci-windykacyjnej.html) przewidywał też zezwolenia; nie znalazłem dowodu, że go uchwalono.
> 5. **Niesprawdzone:** Minimalne kwoty, wykluczenia i zadowolenie klientów. Strony inFaktu i FakturyXL odmówiły dostępu.
>
> Napisz „szczegóły”, a dostaniesz pełny raport.
>
> **Następny krok:** Zapytaj na jednej grupie freelancerów: „Kto ma niezapłaconą fakturę? Na ile i czego już próbowałeś/-aś?” (ok. 10 minut).

## 5. An idea that is too vague

**You ask**

```
/i_have_idea:idea an AI platform for businesses
```

**You get** one question, with no searches used:

> Which kind of business is this for, and what specific task or problem would the platform take off their hands?
>
> For example: "dental clinics that lose bookings because nobody answers the phone after hours." One sentence like that is enough for me to run the check.

## 6. A file with several ideas

**You ask**

```
/i_have_idea:idea "files/several ideas.md"
```

**You get**

> The file holds three separate ideas:
>
> 1. A subscription box for home coffee roasters
> 2. Software that schedules volunteers for food banks
> 3. A rental service for baby car seats at airports
>
> Which one should I check? Reply with 1, 2 or 3.

## 7. Finding an idea, then checking it

**You ask**, in plain words:

```
I want to start a small business but have no idea what to build. Can you find me something small wineries struggle with? I have about 5000 dollars.
```

**You get**

> I've finished searching and am writing up what held up.
>
> **LEADS: 1** (small wineries, mostly US, about $5,000)  
> Tiny wineries that use Square at the till struggle to run a wine club without hours of manual work or another monthly bill.
>
> 1. **A pay-per-shipment wine club tool for very small wineries on Square**
>    - **Problem:** One winery said its club run took [an entire day](https://community.squareup.com/t5/Square-for-Restaurants/I-am-thinking-about-trying-to-use-Square-to-run-a-Wine-Club/m-p/152323) (2020). In the same thread, others wanted subscriptions and member discounts.
>    - **Money:** Club software is already sold: VineSpring lists a starter plan at [$99 per user per month](https://www.capterra.com/p/131533/VineSpring/).
>    - **Gap:** An "extremely small" winery with two shipments a year refused to [pay $59 a month](https://community.squareup.com/t5/Square-for-Restaurants/I-am-thinking-about-trying-to-use-Square-to-run-a-Wine-Club/m-p/152323) (2020).
>    - **First version:** A member list, a different charge per shipment, a batch run and a pickup checklist, built on Square's [saved-card payments](https://developer.squareup.com/docs/transactions-api/cookbook/charge-cards-on-file). Assumption: under $1,000 if you code it yourself; hiring a developer could use the whole budget.
>
> **Dropped:** Federal wine production reports. I found no clear complaints from several wineries, and the regulator offers a free ["smart" form](https://www.ttb.gov/ttb-form-512017).  
> **Not checked:** Whether this gap is still open. The winery complaints date from 2016–2020, and sellers such as [Vincipia](https://community.squareup.com/t5/Questions-How-To/How-do-I-do-bulk-mass-charging-300-of-the-same-item-with/m-p/392716) now offer batch club processing on Square. I couldn't confirm their current prices. Ask ten small wineries before building anything.
>
> Say "details" for the full report.
>
> **Next:** check lead 1 with the idea skill: "A wine club tool for very small wineries on Square that charges per shipment instead of monthly"

**You ask**

```
details
```

**You get**

> **1. Pay-per-shipment wine club tool for very small wineries on Square**
>
> **Customers:** Wineries with small clubs and few shipments. One ran its club [through QuickBooks, separately from Square](https://community.squareup.com/t5/Square-for-Restaurants/I-am-thinking-about-trying-to-use-Square-to-run-a-Wine-Club/m-p/152323). Outside wine, a spirits company reported [6-8 hours](https://community.squareup.com/t5/Questions-How-To/How-do-I-do-bulk-mass-charging-300-of-the-same-item-with/m-p/392716) to charge its members (2022).
>
> **Competitors:**
> - **VineSpring:** starter plan at [$99 per user per month](https://www.capterra.com/p/131533/VineSpring/).
> - **theWineClubSite:** a winery reported being quoted [$59 a month](https://community.squareup.com/t5/Square-for-Restaurants/I-am-thinking-about-trying-to-use-Square-to-run-a-Wine-Club/m-p/152323) in 2020 and found it too much for two shipments a year.
> - **Vincipia and Submatic:** both sellers [pitch Square club tools](https://community.squareup.com/t5/Questions-How-To/How-do-I-do-bulk-mass-charging-300-of-the-same-item-with/m-p/392716). I couldn't confirm their prices.
>
> **Building blocks:** Square's APIs can [store cards](https://developer.squareup.com/docs/cards-api) and [charge them](https://developer.squareup.com/docs/transactions-api/cookbook/charge-cards-on-file). Assumptions: failed cards, refunds and duplicate charges are the hard parts, and costs stay under $1,000 if you code it yourself. Leave delivery out at first and serve pickup clubs only.
>
> **Ways to charge:** Test $75 per shipment run, or $1 per member charged. Both are my guesses.
>
> **Market size:** I found no source.
>
> **Biggest risk:** Too little revenue. At $75 a run and two runs a year, 40 wineries bring in only $6,000 a year. Vincipia may also already serve them.
>
> **Cheapest test:** Contact 20 small wineries that use Square. Ask how long their last club run took, then offer to help with the next one for $75. Go ahead only if at least three pay.
>
> **Dropped**
> - **Federal production reports:** no clear complaints from several wineries, and a free ["smart" form](https://www.ttb.gov/ttb-form-512017) exists.
> - **Shipping compliance:** the results came almost entirely from sellers, not wineries.
> - **Cellar software:** the complaints about [vintrace](https://www.capterra.com/p/130918/vintrace/reviews/) were scattered, and I judged a replacement too big for $5,000.
>
> **Couldn't check**
> - Whether Square has since added bulk charging.
> - Vinoshipper's club fees. A low-cost option there could close the gap.
> - One winery software forum thread, which refused access.

**You paste lead 1 into the idea check**

```
/i_have_idea:idea A wine club tool for very small wineries on Square that charges per shipment instead of monthly
```

**You get**

> **VERDICT: NOT ENOUGH EVIDENCE** (confidence: medium)  
> The pain is real, but only one winery I found objected to monthly fees, and usage-based options already exist.
>
> 1. **Problem:** Real for tiny wineries on Square. [One spends "an entire day" per club run; another rejected $59/month for two yearly shipments](https://community.squareup.com/t5/Square-for-Restaurants/I-am-thinking-about-trying-to-use-Square-to-run-a-Wine-Club/m-p/152323) (both 2020).
> 2. **Money:** Commerce7 (seller) has a [$59/month Lite plan](https://commerce7.com/blog/commerce7-launches-59month-lite-plan).
> 3. **Gap:** Unproven. Vinoshipper (seller) charges [1.85% + $0.75 per shipped item, no monthly fee](https://www.vinoshipper.com/pricing). Vincipia, which [works with Square](https://squareup.com/help/us/en/article/7529), reportedly takes [up to 2% per transaction](https://fitsmallbusiness.com/best-winery-pos-systems/).
> 4. **Biggest risk:** Little revenue per customer in a shrinking market: [US wineries fell 3% in 2025](https://www.vinetur.com/en/amp/2026031197407/us-winery-count-drops-by-3-in-2025-as-closures-hit-nearly-every-state.html).
> 5. **Not checked:** Whether Vincipia also charges monthly, and how many tiny wineries use Square.
>
> Say "details" for the full report.
>
> **Next:** Message five tiny wineries on Square, asking what their last club run cost in hours and fees (about 30 minutes).

The check found what discovery had missed: a rival with no monthly fee. That is why a lead is only a lead.

## 8. Finding nothing

**You ask**

```
/i_have_idea:discover lighthouse keepers in Austria, low budget
```

**You get**

> **LEADS: 0** (lighthouse keepers, Austria, low budget)  
> I found no complaints from Austrian lighthouse keepers, and there are hardly any lighthouses to keep: [Wikipedia lists three](https://en.wikipedia.org/wiki/List_of_lighthouses_in_Austria), two in Bregenz and one in Podersdorf.
>
> **Dropped:** Berth waiting-list software for Austrian lake harbours, the closest neighbouring market.
> - **Problem:** Bregenz charges applicants €30 a year, citing admin work, but the local sailing club's president [says he can't judge whether there is that much](https://www.boote-magazin.de/en/travel-and-charter/marina/new-fees-on-lake-constance-bregenz-charges-for-the-waiting-list-of-berths/). Hard [manages 1,400 berths and also keeps a waiting list](https://www.vienna.at/das-geriss-um-bootsliegeplaetze-am-see/6691111), but the results showed it complaining of too few berths, not of admin.
> - **Gap:** I found none. Berth software already exists, such as [Pier Standard, listed at €49 a month](https://omr.com/de/reviews/product/pier-standard/alternatives).
>
> **Not checked:** Whether anyone still works as a keeper. The Podersdorf tower's [listed operator is a leisure park](https://wikiwand.com/de/Leuchtturm_Podersdorf), and its history PDF was unreadable. I also found no harbour masters' reviews of the cheaper berth tools. I stopped after seven of ten searches, because no problem was strong enough to justify the rest.
>
> Say "details" for the full report.
>
> **Next:** try a narrower search with real customers behind it: "/i_have_idea:discover municipal harbour offices and sailing clubs on Austrian lakes, low budget". Before that, call the harbour offices in Bregenz and Hard and ask what takes up most of their time.
