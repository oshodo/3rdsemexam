# Model answers for EC3103 (Introduction to Information Systems).
# AI-generated study answers; not official marking schemes.
ANS = {}
STATUS = {}
ALIAS = {}

# ======================= Sep 2023 =======================
P = "ec3103-2023-09-29#"
ANS[P+"1(a)"] = r'''| Type | Meaning | Example |
|---|---|---|
| **Open system** | Interacts with its environment: it receives inputs from, and sends outputs to, the outside. | A business – takes raw materials, money and information from customers and suppliers and returns products and reports. |
| **Closed system** | Has no (or very limited) interaction with its environment; it is self-contained. | A sealed chemical reaction in a lab, or a stand-alone computer program that only processes its own fixed data. |
| **Adaptive system** | An open system that can **change itself** (adapt) in response to changes in its environment, using feedback, so it can survive. | A company changing its products when customer demand changes; a smart thermostat that learns user preferences. |'''

ANS[P+"1(b)"] = r'''A **system** is a **group of interrelated components working together toward a common goal by accepting inputs and producing outputs in an organised transformation process**. A system also has feedback and control so it can check and adjust its performance, and it operates within an environment and a boundary.

**Example – a university registration system:**
- Inputs: student details, chosen courses, fees.
- Processing: checking prerequisites, recording enrolment, calculating fees.
- Output: course timetable and enrolment confirmation.
- Feedback/control: reports on full classes are used to open new sections.'''

ANS[P+"1(c)"] = r'''1. **Input** – capturing and assembling the elements that enter the system to be processed, e.g. raw materials, energy, data and human effort (e.g. entering sales data).
2. **Processing** – transformation processes that convert input into output, e.g. a manufacturing process, calculations, or sorting and summarising data.
3. **Output** – transferring the elements produced by the transformation process to their final destination, e.g. finished products, reports, invoices or information delivered to users.

*(A system with feedback and control – a cybernetic system – also monitors and adjusts these functions.)*'''

ANS[P+"2(a)(i)"] = r'''**Parallel conversion.** The money-flow system handles financial data, which is critical and must be accurate. Running the old and new systems **side by side** for a period lets XY Pictures compare results and keep using the old system if the new one produces errors. It is costly (double work) but it is the **safest** way, which suits a financial system.'''

ANS[P+"2(a)(ii)"] = r'''**Pilot conversion.** SN System will be used at **all branches** in Negeri Sembilan. The company can first install it at **one branch (the pilot site)**; when it works well there, it is rolled out to the other branches. Problems affect only one branch, the staff there can train others, and the risk to the whole company is low.'''

ANS[P+"2(a)(iii)"] = r'''**Phased conversion.** The system integrates several subsystems (crackers stock, account payable, account receivable). The company can introduce the new system **one module at a time** – e.g. stock first, then accounts payable, then accounts receivable. Each phase is tested and stabilised before the next, reducing risk and spreading training and cost over time.'''

ANS[P+"2(b)"] = r'''Prototyping has become popular because:

1. **Faster development** – a working model is built quickly (with tools such as 4GLs, CASE and app builders), so the system is delivered sooner than with the traditional life cycle.
2. **Better user involvement and requirements** – users see and try the prototype, so they can refine their requirements; misunderstandings are found early.
3. **Lower risk and cost of errors** – problems are corrected during iteration, before full implementation.
4. **Suits uncertain or changing requirements** – especially for end-user and web/e-business applications where needs are not clear at the start.
5. **Higher user satisfaction and acceptance** – users feel ownership of a system they helped to shape.
6. **Interactive, iterative process** – analysis, design and implementation are combined, making it easy for both IS specialists and end users to develop applications.'''

ANS[P+"2(c)"] = r'''Steps in the prototyping process:
1. **Identify the end user's basic information requirements** (initial investigation and analysis).
2. **Develop an initial working prototype** quickly, using prototyping tools.
3. **Use and evaluate the prototype** – the end user tries it and gives feedback.
4. **Revise and enhance the prototype** – modify it based on feedback; steps 3 and 4 are repeated until users are satisfied.
5. **Implement and maintain** the final system – the accepted prototype is used as the operational system (or as the specification for the final system).'''

ANS[P+"3(a)"] = r'''The purpose of **knowledge management** is to **create, capture, organise, store and share the knowledge and experience of an organisation's employees** (both explicit and tacit) so that it can be reused by others. This makes the organisation a **learning organisation**, improving decision-making, innovation, problem-solving and business processes, and preventing loss of knowledge when employees leave.'''

ANS[P+"3(b)"] = r'''1. **Better decision-making and problem solving** – employees can quickly find best practices, past solutions and expert knowledge (e.g. through knowledge bases, intranets and FAQs), so they make faster and better-informed decisions.
2. **Retains organisational knowledge and improves productivity** – valuable know-how of experienced staff is captured and shared, so it is not lost when they leave; new employees learn faster, work is not duplicated, and innovation and customer service improve.'''

ANS[P+"3(c)"] = r'''Any three of Porter-based competitive strategies:

1. **Cost leadership** – use IT to become a low-cost producer or to lower costs for customers and suppliers. *Example:* Walmart's IT-based supply chain and inventory systems cut costs so it offers low prices.
2. **Differentiation** – use IT to make products or services different from competitors' and add unique value. *Example:* Amazon's personalised recommendations and one-click ordering.
3. **Innovation** – use IT to create new products, services or processes, or new markets. *Example:* banks introducing ATMs and mobile banking; Netflix's streaming service.
4. **Growth** – use IT to expand capacity, enter global markets or diversify. *Example:* an e-commerce website letting a small retailer sell to customers in other countries.
5. **Alliance** – use IT to build new business links and alliances with customers, suppliers and partners. *Example:* extranets and EDI linking a manufacturer with its suppliers.'''

ANS[P+"4(a)"] = r'''**Entities and attributes** (PK underlined as **bold**):

| Entity | Attributes |
|---|---|
| DRUG (supertype) | **DrugID**, DrugName, Dosage, Price, Type |
| OTC_DRUG (subtype) | **DrugID** (FK), Purpose |
| CONTROLLED_DRUG (subtype) | **DrugID** (FK), PrescriptionStatus, QtyReceived, QtyRemaining |
| SUPPLIER | **SupplierID**, SupplierName, Address, ContactNo, Email |
| CUSTOMER | **CustomerID**, Name, IdentificationNo, Address (Street, Postcode, Town, State – composite), ContactNo, Email |
| ORDER | **OrderID**, OrderDescription, Quantity, Date, Time, CustomerID (FK) |
| PAYMENT | **PaymentID**, Description, PaymentMethod, OrderID (FK) |

**Relationships**
- DRUG is a **supertype** of OTC_DRUG and CONTROLLED_DRUG – disjoint ("d"), total specialisation (each drug is either controlled or uncontrolled), discriminator = Type.
- SUPPLIER **supplies** DRUG – M:N; each drug has 1 to a **maximum of 2** suppliers; a supplier supplies one or many drugs (resolved by an associative entity SUPPLY(SupplierID, DrugID)).
- CUSTOMER **places** ORDER – 1:M (a customer places one or many orders; each order belongs to one customer).
- ORDER **contains** DRUG – M:N (an order can have several drugs, a drug appears in many orders), resolved by ORDER_LINE(OrderID, DrugID, Quantity).
- ORDER **has** PAYMENT – 1:1 (each order has one payment).

```
 ┌──────────┐  supplies (1..2)  ┌────────┐   contains   ┌───────┐  places  ┌──────────┐
 │ SUPPLIER │ >|──────────────<  │  DRUG  │ >───────────< │ ORDER │ >──────|│ CUSTOMER │
 └──────────┘   M : N (≤2)       └───┬────┘    M : N      └───┬───┘   M : 1  └──────────┘
                                     │ Type (d, total)        │ 1 : 1
                              ┌──────┴───────┐            ┌───┴─────┐
                              │              │            │ PAYMENT │
                        ┌─────┴────┐  ┌──────┴────────┐   └─────────┘
                        │ OTC_DRUG │  │CONTROLLED_DRUG│
                        │ Purpose  │  │PrescStatus,   │
                        └──────────┘  │QtyReceived,   │
                                      │QtyRemaining   │
                                      └───────────────┘
```
*(In the answer booklet draw entities as rectangles with attribute lists, crow's-foot cardinalities as above, and the supertype/subtype with a circle marked "d".)*'''

ANS[P+"4(b)"] = r'''**Step 0 – Unnormalised form (UNF)** – the index card as one record with a repeating group of transactions:

REPORT (DrugID, DrugName, Brand, SupplierID, SupplierName, { CustID, CustName, NRIC, TransactionID, Term, Date, Time, Qty, Total })

**Step 1 – First normal form (1NF)** – remove the repeating group; every attribute is atomic. Each transaction row is related to the drug through DrugID:

- DRUG (**DrugID**, DrugName, Brand, SupplierID, SupplierName)
- DRUG_TRANSACTION (**TransactionID**, **DrugID**, CustID, CustName, NRIC, Term, Date, Time, Qty, Total)

**Step 2 – Second normal form (2NF)** – remove partial dependencies on part of the composite key (TransactionID, DrugID). CustID, CustName, NRIC, Term, Date and Time depend on TransactionID only; Qty and Total depend on the whole key:

- DRUG (**DrugID**, DrugName, Brand, SupplierID, SupplierName)
- TRANSACTION (**TransactionID**, CustID, CustName, NRIC, Term, Date, Time)
- TRANSACTION_ITEM (**TransactionID**, **DrugID**, Qty, Total)

**Step 3 – Third normal form (3NF)** – remove transitive dependencies:
- In TRANSACTION: TransactionID → CustID → CustName, NRIC.
- In DRUG: DrugID → SupplierID → SupplierName.

**Final 3NF relations**
| Relation | Attributes |
|---|---|
| CUSTOMER | **CustID**, CustName, NRIC |
| TRANSACTION | **TransactionID**, CustID (FK), Term, Date, Time |
| TRANSACTION_ITEM | **TransactionID** (FK), **DrugID** (FK), Qty, Total |
| DRUG | **DrugID**, DrugName, Brand, SupplierID (FK) |
| SUPPLIER | **SupplierID**, SupplierName |

Notes:
- On the card, customer 1358 appears as both "Lina Bt. Abu" and "Lina Binti Bakar" with the same NRIC – an **update anomaly** that disappears once customer data is stored once in CUSTOMER.
- *Total* is derivable (Qty × unit price, RM10 on the card) and *Total Sales* (170.00) is a calculated summary, so they need not be stored.'''

ANS[P+"4(c)"] = r'''```
                                     ┌── Purchase ≥ RM400 ──► 10% discount
           ┌── Privileged member ────┤
           │                         └── Purchase < RM400 ──► 5% discount
 Customer ─┤
 category  │                         ┌── Purchase ≥ RM400 ──► 2.5% discount
           └── Non-member ───────────┤
                                     └── Purchase < RM400 ──► No discount
```
Conditions: (1) membership – privileged member / non-member; (2) purchase value – ≥ RM400 / < RM400. Actions: 10%, 5%, 2.5% or no discount; the total price = sales price − discount.'''

# ======================= May 2025 =======================
P = "ec3103-2025-05-23#"
ANS[P+"1(a)"] = r'''Foundation concepts of information systems (any four):

1. **Foundation (system) concepts** – fundamental behavioural, technical, business and managerial concepts about the components and roles of information systems, e.g. basic system concepts (input, processing, output, feedback, control) and the IS components: people, hardware, software, data and networks.
2. **Information technologies** – the major concepts, developments and management issues of hardware, software, data resource management and telecommunications networks.
3. **Business applications** – the major uses of IS for business operations, managerial decision-making and strategic advantage (e.g. e-commerce, enterprise systems).
4. **Development processes** – how business professionals and IS specialists plan, develop and implement information systems to meet business opportunities (e.g. SDLC, prototyping).
5. **Management challenges** – the challenges of managing IT effectively and ethically at the end-user, enterprise and global levels (security, ethics, global IT management).'''

ANS[P+"1(b)"] = r'''1. **Batch processing** – transaction data are **accumulated over a period of time and processed periodically** as a group (e.g. payroll processed at the end of the month, cheque clearing overnight). Efficient for large volumes, but records are not up to date between runs.
2. **Real-time (online) processing** – each transaction is **processed immediately as it occurs**, and records are updated at once (e.g. ATM withdrawals, airline reservations, POS sales). Gives up-to-date information but requires more resources.'''

ANS[P+"1(c)"] = r'''| Type of operations support system | Main function | Example |
|---|---|---|
| **Transaction processing systems (TPS)** | Record and process data resulting from business transactions, update operational databases and produce business documents. | Sales and inventory processing, POS systems, accounting systems |
| **Process control systems** | Monitor and control physical/industrial processes, making routine decisions automatically. | Petroleum refining, power generation, steel production control systems |
| **Enterprise collaboration systems** | Support team, workgroup and enterprise communication and collaboration. | E-mail, chat, video conferencing, shared workspaces (e.g. Microsoft Teams) |'''

ANS[P+"1(d)(i)"] = r'''**Executive information systems (EIS)** – provide critical information from internal and external sources, in easy-to-use displays (dashboards), tailored to the information needs of executives and managers.'''

ANS[P+"1(d)(ii)"] = r'''**Decision support systems (DSS)** – provide interactive, ad-hoc support for the decision-making process of managers and other business professionals (e.g. what-if analysis, product pricing, risk analysis).'''

ANS[P+"2(a)"] = r'''1. **Enrich the customer** – offer customers individualised solutions to their problems instead of just products (customisation, personalised services), so they see the company as a source of value.
2. **Cooperate to enhance competitiveness** – collaborate with suppliers, customers and even competitors (internal and external partnerships, virtual companies) to bring products to market quickly and cost-effectively.
3. **Organise to master change and uncertainty** – use flexible organisational structures, empowered employees and decentralised decision-making so the company can respond quickly to change.
4. **Leverage the impact of people and information** – value and invest in employees' knowledge and skills and give them access to information, rewarding innovation and entrepreneurship.

*(Any three.)*'''

ANS[P+"2(b)"] = r'''Basic virtual company strategies (any three):

1. **Share infrastructure and risk** with alliance partners – costs and risks of new ventures are shared.
2. **Link complementary core competencies** – each partner contributes what it does best.
3. **Reduce concept-to-cash time through sharing** – partners work in parallel and share resources, so products reach the market faster.
4. **Increase facilities and market coverage** – partners' locations and channels extend the company's reach without large investment.
5. **Gain access to new markets and share market or customer loyalty.**
6. **Migrate from selling products to selling solutions** – combine partners' products and services into complete solutions for customers.'''

ANS[P+"2(c)"] = r'''From the paragraph, IT can implement the five basic competitive strategies (any three explained with examples):

1. **Lower costs** – use IT to reduce the cost of business processes and to lower costs for customers or suppliers. *E.g.* enterprise systems and cloud computing automate operations and reduce IT infrastructure costs; online self-service reduces customer service costs.
2. **Differentiate** – use IT to develop differentiated features and to reduce competitors' differentiation advantages. *E.g.* data analytics used to personalise products, offers and services for each customer.
3. **Innovate** – create new products and services that include IT components and develop new markets; improve business processes. *E.g.* mobile apps, online ordering, digital payment services.
4. **Promote growth** – use IT to manage regional and global business expansion and to diversify into new products and services. *E.g.* communication networks and e-commerce platforms let a firm serve customers in new regions.
5. **Develop alliances** – use IT to create virtual organisations of business partners and inter-enterprise systems. *E.g.* extranets and supply-chain systems linking the firm with suppliers and distributors for faster ordering and delivery.

Together these help the business improve efficiency, gain competitive advantage, respond quickly to market changes and deliver greater value to customers and partners.'''

ANS[P+"2(d)(i)"] = r'''**Explicit knowledge** – the knowledge is documented and stored (manuals, flowcharts, spreadsheets, policies) on a shared drive, so it can be easily codified, shared and followed step by step by anyone.'''

ANS[P+"2(d)(ii)"] = r'''**Tacit knowledge** – the technician's "know-how" comes from personal experience and intuition, is not written in manuals, and can only be passed on through mentoring, demonstration and practice.'''

ANS[P+"3(a)"] = r'''**Ethics in information systems** is concerned with the **moral principles and standards of right and wrong that guide the behaviour of people and organisations in using and developing information technology**.

- IT creates new ethical issues: **privacy** (collection and use of personal data), **accuracy** of information, **property** (intellectual property, software piracy), **accessibility** (digital divide), employment effects, computer crime and monitoring of employees.
- Business professionals have a responsibility to use IT ethically – following codes of professional conduct (e.g. ACM / AITP codes), laws and company policies.
- Ethical decisions can be guided by principles such as **proportionality** (benefits outweigh harm), **informed consent**, **justice** (fair distribution of benefits and burdens) and **minimised risk**.
- Ethical use of IS builds trust with customers and society and avoids legal and reputational damage.'''

ANS[P+"3(b)(i)"] = r'''**Deontological (duty-based) ethics** judges an action as right or wrong according to **whether it follows moral duties, rules and principles**, regardless of its consequences (e.g. Kant). In IS, it means respecting duties such as protecting user privacy, telling the truth and honouring intellectual property – for example, not accessing a customer's data without authorisation even if it would bring a benefit.'''

ANS[P+"3(b)(ii)"] = r'''**Utilitarian (outcome-based) ethics** judges an action by its **consequences**: the right action is the one that produces the **greatest good (benefit) for the greatest number of people**. In IS, a decision such as introducing employee monitoring or a new data-sharing policy is acceptable if its overall benefits to stakeholders outweigh its harms.'''

ANS[P+"3(c)"] = r'''Two possible shortcomings (any two):
1. **Lack of trained teachers and technical support** – the village already lacks trained teachers; without teachers who can integrate the laptops into lessons, and technicians to repair them, the laptops may be under-used or broken laptops left unrepaired.
2. **Limited internet and infrastructure** – the software runs offline and uses mesh networking, but without internet access the students cannot reach updated online content; electricity to charge laptops may also be unreliable.
3. **High cost and sustainability** – distributing, maintaining and replacing laptops for every student is expensive for the government in the long term; content may become outdated.
4. **Distraction / misuse and health concerns** – children may use laptops for games instead of learning, and excessive screen time may affect health.'''

ANS[P+"3(d)"] = r'''| | Data | Information | Knowledge |
|---|---|---|---|
| **Definition** | **Raw facts or observations** (numbers, text, images) about physical phenomena or business transactions, with no context. | **Data that have been processed** – organised, summarised and given context – so they are **meaningful and useful** to a specific user. | **Understanding, experience and insight** gained from information; knowing how to use information to make decisions and take action. |
| **Example** | "120", "Ali", "05/06/2025" | "Ali bought 120 units of product X on 5 June 2025"; monthly sales report | "Sales of product X rise every June, so stock should be increased in May." |
| **Use** | Input to processing | Supports decisions by informing | Guides judgement, prediction and action |

Data → (processing) → Information → (analysis, experience) → Knowledge.'''

ANS[P+"4(a)(i)"] = r'''**IoT threats** – billions of connected devices (cameras, smart home devices, sensors, medical devices) often have **weak security** (default passwords, no updates). Attackers can hijack them to spy on users, steal data, take control of physical systems, or form **botnets** (e.g. Mirai) to launch DDoS attacks.'''

ANS[P+"4(a)(ii)"] = r'''**AI threats** – attackers can use AI to create **deepfakes**, convincing **phishing** messages and automated malware that adapts to avoid detection; AI systems themselves can be attacked (data poisoning, adversarial inputs) and may leak private data or make biased decisions.'''

ANS[P+"4(b)"] = r'''1. **Protects information assets** – security safeguards confidential data (customer records, financial data, trade secrets) from theft, loss or unauthorised change.
2. **Ensures business continuity** – it prevents or reduces disruptions from cyberattacks, malware and system failures, so operations and revenue continue.
3. **Legal and regulatory compliance and trust** – firms must protect personal data under laws (e.g. data protection acts); good security avoids fines and lawsuits and builds customer trust and reputation.'''

ANS[P+"4(c)"] = r'''**System vulnerability** is a **weakness or flaw in an information system** – in hardware, software, network, procedures or people – that can be exploited by a threat to gain unauthorised access, cause damage or disrupt service. Examples: unpatched software, weak passwords, open network ports, poorly trained employees.'''

ANS[P+"4(d)"] = r'''Importance of investing in security for business value, from the paragraph:

1. **Safeguards sensitive data** – protects customer, employee and financial information from theft and misuse.
2. **Protects against cyberattacks** – firewalls, antivirus, encryption and monitoring reduce the chance of successful attacks (malware, ransomware, hacking).
3. **Minimises financial loss** – avoids costs of breaches such as stolen funds, recovery costs, ransom and lost sales.
4. **Protects reputation** – a breach damages the brand; strong security keeps a good image.
5. **Reduces legal liabilities** – avoids lawsuits and penalties for failing to protect data.
6. **Ensures business continuity** – prevents disruptions to operations from security incidents.
7. **Supports regulatory compliance** – meets industry standards and data-protection laws.
8. **Builds customer trust and confidence** – customers are more willing to transact with a secure firm.
9. **Long-term relationships and competitive advantage** – trust leads to loyalty and differentiates the firm in a digital marketplace.

Therefore security is not just a cost but an investment that protects and increases business value.'''

ANS[P+"4(e)"] = r'''Goals of information security (the CIA triad – any two differentiated):
- **Confidentiality** – ensures information is accessible **only to authorised people**; protected by encryption, access controls and passwords. *E.g.* only HR staff can view salary records.
- **Integrity** – ensures information is **accurate, complete and not altered** without authorisation; protected by checksums, hashing, audit trails. *E.g.* a bank balance cannot be changed by an unauthorised user.
- **Availability** – ensures information and systems are **available to authorised users when needed**; protected by backups, redundancy and DDoS protection. *E.g.* an online store remains accessible 24/7.'''

# ======================= Feb 2026 =======================
P = "ec3103-2026-02-18#"
ANS[P+"1(a)"] = r'''1. **Batch processing** – transactions are **collected over a period and processed together** at scheduled times (e.g. monthly payroll, end-of-day bank cheque processing). It is economical for large volumes, but records are only up to date after each run.
2. **Real-time (online) processing** – each transaction is **processed immediately** when it occurs and the database is updated at once (e.g. ATM withdrawal, online booking, POS sales). Information is always current, but the system needs more resources and constant availability.'''

ANS[P+"1(b)"] = r'''Advantages of IT careers:
1. **High demand and job opportunities** – almost every industry needs IT professionals (software development, networking, cybersecurity, data analysis, cloud).
2. **Good salaries and benefits** – IT jobs are generally well paid, with growth as skills increase.
3. **Variety and career growth** – many specialisations and paths into management, consulting or entrepreneurship.
4. **Flexibility and global mobility** – remote work and international opportunities are common; continuous learning keeps work challenging and interesting.'''

ANS[P+"1(c)"] = r'''| Aspect | Old marketplace | New marketplace (IT-enabled) |
|---|---|---|
| Products | Mass-produced, standardised products | Customised, personalised products and solutions |
| Customers | Passive buyers with limited choice and information | Informed, demanding customers who compare online and expect personalisation |
| Speed | Long product life cycles; slow response to change | Short product life cycles; rapid, continuous change |
| Reach | Local or regional markets, physical stores | Global, 24/7 online markets (e-commerce) |
| Competition | Few, known competitors | Many global competitors; low entry barriers |
| Organisation | Hierarchical, rigid companies working alone | Agile companies, partnerships and virtual companies |
| Basis of value | Physical assets and production | Information, knowledge and customer relationships |'''

ANS[P+"1(d)"] = r'''NovaBridge is a **virtual company** – a distributed team linked by IT. The basic virtual company strategies it uses:

1. **Share infrastructure and risk** – NovaBridge uses shared cloud-based tools, real-time collaboration channels and automated deployment pipelines rather than costly physical offices, sharing risk and resources across the distributed team and partners.
2. **Link complementary core competencies** – its rapid-response squad combines specialists in DevOps optimisation and data privacy from different locations, each contributing their expertise.
3. **Reduce concept-to-cash time through sharing** – agile sprints and automated pipelines let the team roll out patches and mitigations within the same day, so solutions reach clients very quickly.
4. **Increase facilities and market coverage** – being remote-first lets NovaBridge serve clients worldwide and respond across time zones without building offices everywhere.
5. **Gain access to new markets and share customer loyalty** – rapid recovery deepens client confidence, and strong referrals bring new engagements.
6. **Migrate from selling products to selling solutions** – instead of selling software, NovaBridge sells complete solutions: patching, mitigation and monitoring enhancements that restore stability.

Combined with **agility** (adaptive execution, iterative delivery), these strategies let NovaBridge restore systems fast and grow its business.'''

ANS[P+"2(a)"] = r'''1. **Input** – capturing and assembling elements that enter the system to be processed (e.g. raw materials, data, human effort, such as sales transactions entered at a POS terminal).
2. **Processing** – transformation processes that convert inputs into outputs (e.g. calculating totals, sorting and summarising data, a manufacturing process).
3. **Output** – transferring the elements produced by processing to their final destination (e.g. finished products, receipts, management reports).'''

ANS[P+"2(b)"] = r'''- **Data** – **raw facts or observations** about physical phenomena or business transactions (e.g. numbers, names, dates such as "50", "Mary", "12/02/2026") that have little meaning on their own.
- **Information** – **data that have been processed** (organised, summarised, analysed) and placed in a **meaningful and useful context** for a specific user (e.g. "Mary sold 50 units this week, 20% above target"), supporting decision-making.'''

ANS[P+"2(c)"] = r'''Ways to implement the basic competitive strategies using IT (any four, differentiated):

| Strategy | How IT is used | Example |
|---|---|---|
| **Lower costs** | Use IT to substantially reduce the cost of business processes and lower costs for customers or suppliers. | Automating processes with ERP; online self-service; cloud computing replaces on-site servers. |
| **Differentiate** | Develop new IT features to differentiate products and services and reduce competitors' differentiation. | Personalised recommendations; better customer service through CRM. |
| **Innovate** | Create new products and services with IT components; develop new markets; radically improve processes. | Mobile apps, digital payments, new online business models. |
| **Promote growth** | Use IT to manage regional and global expansion and diversify into new products and services. | E-commerce platforms selling to customers in other countries. |
| **Develop alliances** | Use IT to create virtual organisations of partners and inter-enterprise systems linking suppliers, customers and partners. | Extranets, supply-chain management systems, EDI. |

They differ in focus: cost leadership competes on price, differentiation on uniqueness, innovation on newness, growth on scale and reach, and alliances on partnerships.'''

ANS[P+"2(d)"] = r'''From the GlowFit scenario, best practices to enhance customer value:

1. **Track and personalise using customer data** – keep track of individual preferences, goals and behaviour (GlowFit's AI engine) and tailor products and services to each customer.
2. **Make it easy and convenient** – let customers easily find relevant products/services and use self-service via the web and mobile apps (GlowFit made it easier to find relevant programmes).
3. **Provide one-to-one relationships and customer-focused features** – use CRM and analytics to treat each customer individually, offer recommendations and timely support.
4. **Deliver measurable results and value** – focus on outcomes customers care about (better workouts and nutrition results), which improves engagement.
5. **Build loyalty and retention** – use rewards, membership tiers and personalised offers to retain customers and encourage upgrades (GlowFit lifted upgrade conversions and average revenue per user by 18%, as stated in the scenario).
6. **Use customer feedback and analytics continuously** to improve products and services.

Customer value increases when IT makes the company **customer-focused**, which in turn drives revenue, retention and growth.'''

ANS[P+"3(a)"] = r'''Understanding the ethics of the IS profession is important because:

1. **IS professionals have great power over data and systems** – they handle personal and confidential information; ethical understanding ensures they protect privacy and do not misuse access.
2. **Guides responsible decision-making** – ethical principles (proportionality, informed consent, justice, minimised risk) and professional codes (e.g. ACM/AITP) help professionals choose actions that benefit stakeholders and avoid harm.
3. **Legal compliance** – it helps professionals respect laws on privacy, intellectual property and computer crime, avoiding penalties for themselves and their employers.
4. **Builds trust and reputation** – customers, employers and society trust professionals and organisations that act ethically.
5. **Reduces negative impacts of IT** – e.g. job displacement, digital divide, biased algorithms, unhealthy working conditions.
6. **Promotes professionalism** – honesty, competence and accountability raise the standing of the IS profession.'''

ANS[P+"3(b)"] = r'''Common ethical issues (any two):
1. **Privacy** – collecting, monitoring, selling or sharing personal data without consent (e.g. tracking users online, e-mail monitoring of employees).
2. **Intellectual property / software piracy** – copying software, music or content without permission; plagiarism.
3. **Accuracy of information** – who is responsible for errors in data that harm people (e.g. wrong credit records).
4. **Accessibility / digital divide** – unequal access to IT among groups.
5. **Computer crime and misuse** – hacking, unauthorised use of company systems.'''

ANS[P+"3(c)"] = r'''Ethical dilemmas of the digital divide in the scenario:

1. **Equity and fairness vs efficiency** – online learning is efficient for the school, but it treats students unequally: rural students without broadband or laptops cannot attend live classes or submit work, so their grades fall through no fault of their own. Is it fair to assess everyone the same way?
2. **Right to education / equal opportunity** – education is a basic right, but making it depend on technology access excludes poorer students, widening the gap in skills and future opportunities.
3. **Responsibility** – who is responsible for closing the gap: the school (provide devices, offline materials, flexible deadlines), the government (infrastructure, subsidies) or telecommunication companies? Each has limited resources.
4. **Justice and social inequality** – the gap reinforces existing social and economic inequality between urban and rural communities, conflicting with the principle of justice (fair distribution of benefits and burdens).
5. **Privacy and dignity** – identifying disadvantaged students to give support may expose their economic situation.
6. **Resource allocation dilemma** – spending money on devices and connectivity for some students vs other school needs.

Possible ethical responses: provide loan laptops and data packages, offline/recorded lessons, flexible deadlines, community Wi-Fi centres and government broadband programmes.'''

ANS[P+"3(d)"] = r'''| Advantages of centralised data control | Disadvantages of centralised data control |
|---|---|
| **Consistent standards and data quality** – one set of rules, formats and definitions across the organisation. | **Single point of failure** – if the central system fails or is attacked, all users lose access. |
| **Easier administration and lower cost** – one team manages storage, backups and updates; less duplication. | **Security risk concentration** – a breach exposes all of the organisation's data at once. |
| **Uniform access control and security policies** – easier to enforce who can see what. | **Bottlenecks and slower response** – all requests go through one system/team; local departments wait for changes. |
| **Better accessibility, collaboration and oversight** – everyone works from the same up-to-date data (e.g. Google Drive, Salesforce, AWS). | **Less flexibility for departments** – local needs may not be met; dependence on the central team or vendor. |
| **Reduced data redundancy and inconsistency.** | **Network dependence** – users need reliable connectivity to reach the central system. |'''

ANS[P+"4(a)"] = r'''Types of system abuse / computer crime (any three):
1. **Hacking and cracking** – obsessive use of computers or illegal access to and use of networked computer systems (e.g. breaking into a company server).
2. **Cyber theft** – using computers to steal money or data, e.g. fraudulent fund transfers, stealing credit-card numbers, identity theft.
3. **Unauthorised use at work** – using company computers, networks and time for personal activities (e.g. personal browsing, downloading, running a private business).
4. **Software piracy** – unauthorised copying of software.
5. **Computer viruses and worms / malware** – programs that destroy data or disrupt systems.
6. **Theft of intellectual property** – copying music, videos or documents protected by copyright.'''

ANS[P+"4(b)"] = r'''Main approaches to minimise vulnerability:
1. **Technical controls** – firewalls, antivirus, encryption, intrusion detection, authentication (strong passwords, biometrics) and regular **patching** of software.
2. **Administrative / procedural controls** – security policies, access rights based on job roles, separation of duties, audit trails and security audits, risk assessment.
3. **People controls** – security awareness training for users so they can recognise phishing and social engineering.
4. **Backup, disaster recovery and business continuity planning** – fault-tolerant systems and backups to recover quickly from incidents.'''

ANS[P+"4(c)"] = r'''Business value for a company investing in security controls:

1. **Protects critical assets** – preventive controls (firewalls, access control, encryption) stop threats before they damage data and systems, protecting intellectual property, customer and financial data.
2. **Early detection reduces damage** – detective controls (monitoring, intrusion detection, audits) find threats and weaknesses quickly, limiting losses.
3. **Fast response and recovery** – corrective controls (incident response, backups, disaster recovery) restore operations quickly, ensuring **business continuity** and reducing downtime costs.
4. **Regulatory compliance** – meeting legal and industry requirements avoids fines, lawsuits and penalties.
5. **Reliable operations and productivity** – fewer disruptions mean employees and systems work efficiently.
6. **Customer trust and competitive advantage** – a secure firm keeps its reputation and customer confidence, supporting sales and long-term relationships.

Overall, security investment lowers risk and the expected cost of incidents, so it **protects and increases business value**.'''

ANS[P+"4(d)"] = r'''**Four methods for combatting cybercrime** (from the paragraph):

1. **Technical safeguards** – firewalls, intrusion detection/prevention systems and encryption block unauthorised access and protect data in storage and transit.
2. **Cooperation and law enforcement** – governments, businesses and law enforcement agencies share information and work together to investigate and prosecute cybercriminals.
3. **Training and awareness** – educating employees and users to recognise and handle phishing, malware and social engineering, reducing human error.
4. **Continuous monitoring, timely patching and incident response** – monitoring networks for suspicious activity, applying security updates quickly, and practising incident-response plans so the organisation can detect, contain and recover from attacks.

**One law/regulation for cybercrime prevention** (any one):
- **Computer Crimes Act 1997 (Malaysia)** – makes unauthorised access to computer material and unauthorised modification of computer contents offences.
- *Also acceptable:* Nepal's **Electronic Transactions Act, 2063 (2008)**, which covers computer-related offences; the **Budapest Convention on Cybercrime**; the **Computer Fraud and Abuse Act (USA)**.'''
