# Examples: what you ask and what you get

Real answers from December 2026, unedited. The commands are for Claude Code; in other agents, see [how to ask](README.md#use).

The facts were checked against the linked pages where those could be opened. Some sites block automated checks, and prices and facts may have changed since.

- [1. A clear no, then the full report](#1-a-clear-no-then-the-full-report)
- [2. Not enough evidence](#2-not-enough-evidence)
- [3. An idea in a Markdown file](#3-an-idea-in-a-markdown-file)
- [4. An idea in another language](#4-an-idea-in-another-language)
- [5. An idea that is too vague](#5-an-idea-that-is-too-vague)
- [6. A file with several ideas](#6-a-file-with-several-ideas)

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
