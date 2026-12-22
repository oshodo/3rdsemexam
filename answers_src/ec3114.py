# Model answers for EC3114 Software Modelling and Analysis.
# AI-generated study answers; not official marking schemes.
ANS = {}
STATUS = {}

ANS["ec3114-2019-12-15#A1"] = r'''Five fact-finding methods used in requirements engineering:

1. **Interviews** – structured or unstructured one-to-one/group discussions with users and stakeholders.
2. **Questionnaires (surveys)** – standard questions sent to many users to collect facts and opinions quickly.
3. **Observation** – watching users perform their work in the real environment.
4. **Document review / document sampling** – studying existing forms, reports, manuals and records.
5. **Joint Application Development (JAD) workshops / brainstorming** – facilitated sessions in which users and developers define requirements together.

*(Prototyping and research of similar systems are also acceptable answers.)*'''

ANS["ec3114-2019-12-15#A2"] = r'''**1. Investigating and understanding the current system (project initiation / preliminary investigation).**
The analyst identifies the business problem or opportunity, defines the scope and objectives of the project, and carries out a feasibility study (technical, economic, operational, schedule) so that management can decide whether to proceed.

**2. Gathering, analysing and documenting requirements (analysis stage).**
The analyst uses fact-finding techniques (interviews, questionnaires, observation, document review) to collect user requirements, then models them (e.g. use case diagrams, DFDs, data dictionary) and records them in a requirements specification that users review and sign off.'''

ANS["ec3114-2019-12-15#A3"] = r'''**1. Users (operational stakeholders)** – the people who will use the system day to day (e.g. clerks, customers, sales staff). They provide detailed functional requirements about tasks, data and screens because they know the current work processes.

**2. Clients / sponsors (management stakeholders)** – the managers or owners who pay for and approve the system. They supply business goals, budget, priorities and high-level requirements, and they make the final decisions about scope.

**3. Technical stakeholders** – developers, database administrators, network/IT support staff and system architects. They provide technical and non-functional requirements such as platform constraints, integration with existing systems, security and performance requirements.

*(External stakeholders such as regulators, suppliers or partner organisations may also be discussed.)*'''

ANS["ec3114-2019-12-15#A4"] = r'''| Category | Example 1 | Example 2 |
|---|---|---|
| **Performance** | The system shall return search results within 2 seconds for 95% of queries. | The system shall support 500 concurrent users without degradation. |
| **Design** | The user interface shall follow the company's corporate colour scheme and style guide. | The system shall be developed using a three-tier (client–application server–database) architecture. |
| **Commercial / legal** | The system shall comply with the national Personal Data Protection Act when storing customer data. | All third-party software components used must be properly licensed for commercial use. |'''

ANS["ec3114-2019-12-15#A5"] = r'''A **functional** requirement describes something the system must *do*; a **non-functional** requirement describes a quality, constraint or standard the system must meet.

| Statement | Type | Reason |
|---|---|---|
| a) Automatically validates customers against ABC Contact Management System | Functional | A system function (validation/integration behaviour) |
| b) Users must change initial password after first login; never reused | Non-functional | Security requirement |
| c) Sales system should allow users to record customer sales | Functional | A business task the system performs |
| d) Employees never allowed to update salary; attempt reported to security administrator | Non-functional | Security / access-control requirement |
| e) Background colour blue, RGB 0x0000FF | Non-functional | Design / look-and-feel requirement |
| f) Every unsuccessful access attempt recorded on an audit trail | Non-functional | Security (auditing) requirement |
| g) Integrated with banking API | Functional | Required interface/function of the system |
| h) Only managerial employees can view revenue data | Non-functional | Security / authorisation requirement |
| i) Software should be portable across operating systems | Non-functional | Portability requirement |
| j) Privacy, export of restricted technologies, IP rights audited | Non-functional | Legal / regulatory requirement |

*Note: some textbooks classify (d), (f) and (h) as functional "security functions"; the classification above follows the common convention that security constraints are non-functional. State your reasoning in the exam.*'''

ANS["ec3114-2019-12-15#A6"] = r'''Data dictionary notation: `=` is composed of, `+` and, `{ }` repetition (iteration), `[ | ]` selection (either/or), `( )` optional, `* *` comment, `@` key.

```
Order Form        = Customer Name + Address + (Delivery Address) + Date Required
                    + Telephone + {Order Line} + Total Cost + Delivery Charge
                    + Amount Owing
Customer Name     = Title + Name
Title             = [ "Mr" | "Mrs" | "Miss" | "Ms" ]
Address           = Street + Town + Postcode
Delivery Address  = Street + Town + Postcode        *only if different from Address*
Date Required     = Day + Month + Year
Telephone         = *telephone number*
Order Line        = Description + Packet Size + No. Packets + Price
Price             = Pounds + Pence
Total Cost        = Pounds + Pence                  *sum of order line prices*
Delivery Charge   = Pounds + Pence
Amount Owing      = Pounds + Pence                  *Total Cost + Delivery Charge*
```

Key points the marker looks for: the repeating group `{Order Line}`, the selection for title, the optional delivery address, and money values split into £ and p as on the form.'''

ANS["ec3114-2019-12-15#A7"] = r'''A **data element** (data item / field) is the smallest unit of data that has meaning to users and cannot be meaningfully decomposed further (e.g. *Customer ID*, *Date of Birth*). In a data dictionary each data element is described with these attributes:

1. **Name / label** – the standard name used in the system (e.g. `customer_id`) and any **aliases** used by different users.
2. **Description** – what the element means and its purpose.
3. **Type and length (format)** – e.g. numeric, character, date; field size such as `CHAR(10)`.
4. **Allowable values / validation rules (domain)** – the range or list of valid values, e.g. *1–100* or *M/F*.
5. **Default value** – value used when none is entered.
6. **Source** – where the element comes from (form, user input, calculation).
7. **Security / ownership** – who may create, read or update the element.
8. **Where used** – the processes, data flows and data stores that use it.

Example entry:
| Attribute | Value |
|---|---|
| Name | Customer_ID |
| Alias | Cust No. |
| Type/length | Numeric, 6 digits |
| Range | 100000–999999 |
| Source | System-generated on registration |
| Used in | Customer file, Order process |'''

ANS["ec3114-2019-12-15#B1"] = r'''**Actors:** Customer (primary), Payment Gateway/Bank (secondary). *(Business Owner/Admin may be added to manage the catalogue.)*

```mermaid
flowchart LR
  C([Customer])
  P([Payment Gateway])
  subgraph S[Beautiful Bags e-commerce website]
    UC1((View catalogue))
    UC2((Search brand / design / pattern))
    UC3((View item))
    UC4((Make order - Buy))
    UC5((Check stock))
    UC6((Reserve item))
    UC7((Display not-available notification))
    UC8((View shopping cart))
    UC9((Modify order))
    UC10((Make payment))
    UC11((Apply free delivery))
  end
  C --- UC1
  C --- UC8
  C --- UC4
  C --- UC10
  UC2 -. extend .-> UC1
  UC3 -. extend .-> UC1
  UC4 -. include .-> UC5
  UC6 -. extend .-> UC4
  UC7 -. extend .-> UC4
  UC9 -. extend .-> UC8
  UC11 -. extend .-> UC10
  UC10 --- P
```

Explanation of the relationships:
- **Make order «include» Check stock** – stock is always checked before the order is added to the cart.
- **Reserve item** and **Display notification** «extend» *Make order* – each happens only under a condition (item available / not available).
- **Search** and **View item** «extend» *View catalogue* – optional behaviour.
- **Modify order** «extend» *View shopping cart*.
- **Apply free delivery** «extend» *Make payment* – condition: purchase ≥ RM300.00.
- The reservation lasting 24 hours or until payment can be written as a note on *Reserve item*.'''

ANS["ec3114-2019-12-15#B2"] = r'''```mermaid
sequenceDiagram
  actor Customer
  participant UI as Catalogue Page
  participant Cart as Shopping Cart
  participant Stock as Stock/Inventory
  Customer->>UI: viewItem(itemId)
  UI-->>Customer: item details
  Customer->>UI: clickBuy(itemId, qty)
  UI->>Stock: checkAvailability(itemId, qty)
  Stock-->>UI: available?
  alt item available
    UI->>Stock: reserveItem(itemId, qty, 24h)
    Stock-->>UI: reservation confirmed
    UI->>Cart: addOrder(itemId, qty)
    Cart-->>UI: order added
    UI-->>Customer: show updated cart
  else not available
    UI-->>Customer: display "item not available" notification
  end
```

Notes:
- Lifelines are shown for the customer (actor) and the main objects.
- The `alt` combined fragment models the condition "item available / not available" from the case study.
- Solid arrows are synchronous messages; dashed arrows are return messages.'''

ANS["ec3114-2019-12-15#B3"] = r'''Activity diagram with three swimlanes (User, System, Database) for making an order and making a payment:

```mermaid
flowchart TB
  subgraph User
    A0((●)) --> A1[Browse / search catalogue]
    A1 --> A2[Select item and click Buy]
    A5[View notification]
    A7[View shopping cart]
    A7 --> A8{Modify order?}
    A8 -- yes --> A9[Modify order] --> A7
    A8 -- no --> A10[Make payment / enter payment details]
    A14[Receive confirmation] --> AE((◉))
  end
  subgraph System
    B1[Request stock check]
    B2{Item available?}
    B3[Reserve item for 24 h]
    B4[Add order to cart]
    B5[Calculate total]
    B6{Total ≥ RM300?}
    B7[Apply free delivery]
    B8[Add delivery charge]
    B9[Process payment]
  end
  subgraph Database
    D1[(Check stock record)]
    D2[(Update reservation)]
    D3[(Save order & payment, update stock)]
  end
  A2 --> B1 --> D1 --> B2
  B2 -- no --> A5 --> A1
  B2 -- yes --> B3 --> D2 --> B4 --> A7
  A10 --> B5 --> B6
  B6 -- yes --> B7 --> B9
  B6 -- no --> B8 --> B9
  B9 --> D3 --> A14
```

Key notation: initial node (●), final node (◉), action nodes, decision diamonds with guard conditions, and partitions (swimlanes) showing who is responsible for each action.'''

ANS["ec3114-2019-12-15#B4"] = r'''```mermaid
classDiagram
  class Customer {
    -customerId: String
    -name: String
    -email: String
    -address: String
    +viewCatalogue()
    +makeOrder()
  }
  class Catalogue {
    +searchItem(brand, design, pattern)
    +viewItem(itemId)
  }
  class Item {
    -itemId: String
    -brand: String
    -design: String
    -pattern: String
    -price: double
    -stockQty: int
    +checkAvailability(qty): boolean
    +reserve(qty)
  }
  class Bag
  class Wallet
  class ShoppingCart {
    -cartId: String
    +addOrder(order)
    +modifyOrder(order)
    +getTotal(): double
  }
  class OrderLine {
    -quantity: int
    -reservedUntil: DateTime
    +subtotal(): double
  }
  class Payment {
    -paymentId: String
    -amount: double
    -deliveryFee: double
    +pay()
  }
  Customer "1" -- "1" ShoppingCart : owns
  Catalogue "1" o-- "*" Item : aggregation
  ShoppingCart "1" *-- "*" OrderLine : composition
  OrderLine "*" --> "1" Item : association
  ShoppingCart "1" -- "0..1" Payment : paid by
  Item <|-- Bag : generalization
  Item <|-- Wallet : generalization
```

- **Association**: Customer–ShoppingCart, OrderLine→Item, ShoppingCart–Payment.
- **Aggregation** (hollow diamond): a Catalogue groups Items, but Items exist independently of the catalogue.
- **Composition** (filled diamond): OrderLines belong to one ShoppingCart and are destroyed with it.
- **Generalization** (hollow triangle): Bag and Wallet are kinds of Item (the business sells bags and wallets).'''

# ---------- Jan 2023 ----------
ANS["ec3114-2023-01-05#1(a)"] = r'''Four purposes of requirements engineering analysis:

1. To **identify and understand the real needs** of users and stakeholders (what the system must do).
2. To **detect and resolve conflicts, ambiguities and inconsistencies** among requirements from different stakeholders.
3. To **prioritise requirements** and agree on the scope of the system within time and budget.
4. To produce a **clear, complete and verifiable requirements specification** (models, SRS) that forms the basis for design, testing and acceptance.'''

ANS["ec3114-2023-01-05#1(b)"] = r'''Five common sections of a Software Requirements Specification (based on IEEE 830 / ISO 29148 structure):

1. **Introduction** – purpose, scope, definitions/acronyms, references, overview.
2. **Overall description** – product perspective, product functions, user characteristics, constraints, assumptions and dependencies.
3. **Functional requirements** – detailed system features / use cases the system must perform.
4. **Non-functional requirements** – performance, security, reliability, usability, portability requirements.
5. **External interface requirements** – user, hardware, software and communication interfaces.

*(Appendices, glossary and index are also acceptable.)*'''

ANS["ec3114-2023-01-05#1(c)"] = r'''**1. Requirements elicitation (discovery)** – gathering requirements from stakeholders, documents and existing systems using techniques such as interviews, questionnaires, observation, workshops and prototyping.

**2. Requirements analysis (and negotiation)** – examining the collected requirements to check for conflicts, gaps and ambiguity; classifying and prioritising them; modelling them (use cases, DFDs, class diagrams) and negotiating with stakeholders.

**3. Requirements specification and validation** – documenting the agreed requirements in a requirements specification (SRS) and checking with stakeholders (reviews, prototypes, walkthroughs) that they are correct, complete, consistent and testable.

*(Requirements management – controlling changes and traceability – is often listed as a further phase.)*'''

ANS["ec3114-2023-01-05#1(d)"] = r'''**Interview** is a fact-finding method in which the analyst talks directly with users, managers and other stakeholders, individually or in small groups, to collect information about the current system and requirements for the new one. Interviews can be **structured** (fixed, pre-planned questions), **unstructured** (open conversation) or **semi-structured**, using **open-ended** questions ("How do you process an order?") and **closed** questions ("How many orders per day?").

**Criteria / good practice during the interview**
- Prepare: set objectives, select the right interviewees, prepare questions, book time and place.
- Explain the purpose of the interview and how the information will be used.
- Start with general, open questions and move to specific ones; avoid leading questions.
- Listen actively, take notes or record (with permission), and avoid jargon.
- Keep to the agreed time; summarise the main points at the end.
- Document the results soon after and send a summary to the interviewee to confirm.

**Types of information uncovered**
- **Facts** about the current system: procedures, volumes, frequency, documents used.
- **Opinions and feelings** about what works and what does not.
- **Goals and objectives** of the business and of the users.
- **Problems** and bottlenecks in the current process.
- **Requirements** – functions and qualities wanted in the new system.
- **Informal procedures** not written in any manual.

**Advantages:** flexible, allows probing and clarification, builds user involvement. **Disadvantages:** time-consuming, costly for many users, results depend on the interviewer's skill.'''

ANS["ec3114-2023-01-05#2(a)"] = r'''A **data dictionary** is a central repository (a "data about data" catalogue) that contains precise definitions of all the data used in a system: data elements, data structures, data flows, data stores and the processes that use them. For each item it records its name, aliases, description, type/format, allowable values, source and where it is used.

It ensures every analyst, designer and programmer uses the **same, consistent meaning** for each data item and supports DFDs/ERDs by documenting their contents.'''

ANS["ec3114-2023-01-05#2(b)"] = r'''A **data structure** in a data dictionary is a group of related data elements (or other data structures) that are treated as a unit – for example a *Customer* record or an *Order*. Data structures are described with notation:

| Symbol | Meaning |
|---|---|
| `=` | is composed of |
| `+` | and |
| `{ }` | repeating group (iteration) |
| `[ \| ]` | selection – one of the alternatives |
| `( )` | optional |

Example:
```
Order       = Order No + Order Date + Customer Details + {Order Line} + (Discount Code)
Order Line  = Product Code + Quantity + Unit Price
Payment     = [Cash | Card | Bank Transfer]
```
Data structures describe the content of data flows and data stores on DFDs.'''

ANS["ec3114-2023-01-05#2(c)"] = r'''**i. Encapsulation and methods**
- *Encapsulation* means bundling an object's data (attributes) and the operations that work on that data into one unit (the class) and **hiding the internal details** from other objects. Other objects can only access the data through the object's public interface. This protects data integrity and reduces the effect of changes.
- *Methods* (operations) are the functions defined in a class that describe the behaviour of its objects; they are invoked by sending a message to the object. E.g. `account.deposit(100)` changes the private `balance` attribute only through the `deposit()` method.

**ii. Classes**
- A *class* is a template or blueprint that defines the common **attributes** and **methods** of a set of similar objects. An *object* is an instance of a class with its own attribute values.
- Example: class `Student` with attributes `studentId`, `name` and methods `register()`, `viewResult()`; the objects *Ali* and *Mina* are instances of `Student`.
- Classes can be related by association, aggregation/composition and inheritance (a subclass inherits attributes and methods of a superclass).'''

ANS["ec3114-2023-01-05#2(d)"] = r'''```mermaid
flowchart TB
  M[System models] --> F[Functional model<br/>WHAT the system does]
  M --> S[Structural model<br/>WHAT the system is made of - static data/objects]
  M --> B[Behavioural model<br/>HOW the system behaves over time]
  F --> F1[Use case diagram]
  F --> F2[Activity diagram]
  F --> F3[Data flow diagram]
  S --> S1[Class diagram]
  S --> S2[Object diagram]
  S --> S3[Entity relationship diagram]
  B --> B1[Sequence diagram]
  B --> B2[Communication/collaboration diagram]
  B --> B3[State machine diagram]
```

- **Functional models** describe the business processes and the interaction of the system with its environment (functions, use cases, process flows).
- **Structural models** describe the static organisation of data and objects and the relationships among them.
- **Behavioural models** describe the internal dynamic behaviour – how objects interact and how their state changes in response to events.'''

ANS["ec3114-2023-01-05#3(a)"] = r'''Eight stakeholders identified from the case study:

1. Festival organizers (XYZ management)
2. XYZ event manager
3. Program manager
4. The (traditional) event agency that sells tickets
5. Festival participants / ticket buyers (online customers)
6. SecurePayment Inc. (online payment service provider)
7. WristSolutions Inc. (bracelet / chip payment provider)
8. External audit company (audits payment transactions as required by cantonal law)

*Other acceptable stakeholders: snack and beverage vendors at the venue, the government/cantonal authorities, the system development team, website administrator.*'''

ANS["ec3114-2023-01-05#3(b)"] = r'''A context diagram shows the whole system as a single process with the external entities and the main data flows between them.

```mermaid
flowchart LR
  SYS((0<br/>XYZ Festival<br/>Tickets Selling<br/>System))
  P[Participant / Online customer]
  EA[Event Agency]
  SP[SecurePayment Inc.]
  WS[WristSolutions Inc.]
  EM[XYZ Event Manager]
  AU[External Audit Company]
  V[Snack & Beverage Vendors]
  P -- ticket order, payment details, language choice --> SYS
  SYS -- e-ticket with barcode, confirmation --> P
  P -- ticket barcode at self check-in --> SYS
  SYS -- chip bracelet issued --> P
  EA -- ticket sales request --> SYS
  SYS -- ticket availability, issued ticket --> EA
  SYS -- payment request --> SP
  SP -- payment authorisation --> SYS
  SYS -- bracelet/chip data, money loading --> WS
  WS -- chip transaction records --> SYS
  V -- bracelet purchase transactions --> SYS
  SYS -- sales reports --> EM
  EM -- ticket prices, event configuration --> SYS
  SYS -- payment transaction log --> AU
```

Marking points: single process for the system, all external entities labelled, and every flow labelled with its data and direction.'''

ANS["ec3114-2023-01-05#3(c)(i)"] = r'''**Goal:** To modernise the ticket-selling process by selling tickets both through the event agency and online on the festival website using one shared tickets database (avoiding double selling).

*(Alternative goal: to reduce waiting times at the venue through cashless chip bracelets.)*'''

ANS["ec3114-2023-01-05#3(c)(ii)"] = r'''Two functional requirements from the case study:

1. The system shall allow customers to **buy tickets online** on the festival website and pay through the SecurePayment service.
2. The system shall allow participants to **self-check-in at a touch-screen terminal** that scans the ticket barcode and issues a bracelet with an electronic chip that can be loaded with money.

*(Others: the event agency can sell tickets from the same database; the system records payment transactions for the audit.)*'''

ANS["ec3114-2023-01-05#3(c)(iii)"] = r'''Two non-functional requirements from the case study:

1. **Usability / localisation:** the system shall support Arabic, English, French and Italian languages.
2. **Security:** online payments shall be processed securely through SecurePayment Inc., protecting customer card data.

*(Others: data consistency – a single shared database to prevent double selling; legal/auditability – payment transactions must be auditable by an external company under cantonal law.)*'''

ANS["ec3114-2023-01-05#4(a)"] = r'''Six methods to gather further requirements:

1. Interviews (event manager, program manager, agency staff)
2. Questionnaires / online surveys (past festival participants)
3. Observation (of ticket selling at the agency and of check-in at the venue)
4. Document review / document sampling (existing ticket records, sales reports, audit rules)
5. Joint Application Development (JAD) workshops / brainstorming sessions
6. Prototyping (mock-ups of the website and the self-check-in terminal)'''

ANS["ec3114-2023-01-05#4(b)"] = r'''| Method | i. Reason | ii. Stakeholders | iii. Implementation at XYZ |
|---|---|---|---|
| **Interview** | Obtain detailed, in-depth requirements and business rules from key decision makers. | Event manager, program manager, event agency manager. | Schedule semi-structured interviews; prepare questions on ticket types, pricing, languages, payment and audit needs; record notes and confirm summaries with interviewees. |
| **Questionnaire** | Collect opinions quickly from a large, dispersed group. | Past and potential festival participants. | Send an online survey via the festival website/social media asking about preferred purchase channels, languages, payment methods and check-in expectations; analyse results statistically. |
| **Observation** | Understand how tickets are actually sold and where delays occur; reveals informal procedures. | Event agency staff, venue staff, participants. | Visit the agency during peak sales and observe the check-in/food queues at the festival; record time taken and problems. |
| **Prototyping** | Validate interface requirements early and get concrete feedback. | Participants, agency staff, event manager, SecurePayment/WristSolutions technical staff. | Build clickable mock-ups of the multilingual purchase website and the self-check-in screen; run feedback sessions and refine the requirements. |

*(Document review or JAD workshops are equally valid choices if explained in the same three parts.)*'''

ANS["ec3114-2023-01-05#4(c)"] = r'''**Use cases identified:** Buy ticket online, Sell ticket at agency, Check ticket availability, Make online payment, Select language, Self check-in (scan barcode), Issue chip bracelet, Load money onto bracelet, Pay for snacks/beverages with bracelet, Manage festival/ticket settings, Generate sales reports, Audit payment transactions.

```mermaid
flowchart LR
  P([Participant])
  A([Event Agency])
  EM([Event Manager])
  SP([SecurePayment Inc.])
  WS([WristSolutions Inc.])
  AU([External Auditor])
  subgraph SYS[XYZ Festival Tickets Selling System]
    U1((Buy ticket online))
    U2((Sell ticket at agency))
    U3((Check ticket availability))
    U4((Make online payment))
    U5((Select language))
    U6((Self check-in))
    U7((Issue chip bracelet))
    U8((Load money on bracelet))
    U9((Pay with bracelet))
    U10((Manage tickets & settings))
    U11((Generate sales report))
    U12((Audit payment transactions))
  end
  P --- U1
  P --- U6
  P --- U8
  P --- U9
  A --- U2
  EM --- U10
  EM --- U11
  AU --- U12
  U1 -. include .-> U3
  U2 -. include .-> U3
  U1 -. include .-> U4
  U5 -. extend .-> U1
  U6 -. include .-> U7
  U4 --- SP
  U8 --- WS
  U9 --- WS
```'''

# ---------- May 2023 ----------
ANS["ec3114-2023-05-18#1(a)"] = r'''**Requirements engineering (RE)** is the systematic process of discovering, analysing, documenting, validating and managing the requirements of a software system – i.e. the services the system must provide and the constraints under which it must operate.

It bridges the gap between stakeholders' needs and the technical design. Its main activities are feasibility study, elicitation, analysis/negotiation, specification and validation, plus ongoing requirements management. Good RE reduces the risk of building the wrong system, since errors found in requirements are far cheaper to fix than errors found after implementation.'''

ANS["ec3114-2023-05-18#1(b)"] = r'''1. Interviews
2. Questionnaires / surveys
3. Observation

*(Also acceptable: document review, JAD workshops, prototyping, brainstorming.)*'''

ANS["ec3114-2023-05-18#1(c)"] = r'''**Functional requirements** state the services or functions the system must provide – what it must *do*.
- *FR1 – Online registration:* "The system shall allow a student to register for courses online and display the list of registered courses." This is a specific behaviour the system performs.
- *FR2 – Report generation:* "The system shall generate a monthly sales report for the manager." It describes an output the system must produce.

**Non-functional requirements** state qualities or constraints on how the system performs its functions.
- *NFR1 – Performance:* "The system shall respond to any search request within 3 seconds." It constrains speed, not function.
- *NFR2 – Security:* "Users must log in with a username and a password of at least 8 characters; passwords are stored encrypted." It constrains how access is protected.

Other NFR categories: usability, reliability/availability, portability, maintainability, legal.'''

ANS["ec3114-2023-05-18#1(d)"] = r'''A **feasibility study** is a short, focused study carried out at the beginning of requirements engineering to decide whether the proposed system is **worth developing** and **can be developed** with the available resources. Its output is a feasibility report recommending whether to proceed, modify or cancel the project.

Typical dimensions examined:
- **Technical feasibility** – is the required technology and expertise available?
- **Economic feasibility** – do the benefits outweigh the costs (cost–benefit analysis, ROI, payback period)?
- **Operational feasibility** – will the system be accepted and used, and does it fit the organisation's processes?
- **Schedule feasibility** – can it be completed within the required time?
- **Legal feasibility** – does it comply with laws and regulations?

It also checks whether the system contributes to the organisation's objectives and whether it can integrate with existing systems.'''

ANS["ec3114-2023-05-18#1(e)"] = r'''**Risk analysis** in requirements engineering is the activity of identifying potential problems (risks) that could threaten the requirements or the project, estimating their probability and impact, and planning actions to avoid, reduce or monitor them. Risky requirements are given more attention (e.g. prototyping or early validation).

Examples of risk factors:
1. **Changing / unclear requirements** – stakeholders keep changing requirements (scope creep), causing rework and delays.
2. **Technology risk** – the system depends on new or unproven technology (e.g. an untested third-party API) that may not perform as expected.

*(Other examples: lack of user involvement, unrealistic schedule or budget, staff turnover, legal/regulatory changes.)*'''

ANS["ec3114-2023-05-18#2(a)"] = r'''In client–server architecture:

1. The **client** (e.g. a browser or app) creates a **request** for a service – e.g. data or a web page – and sends it across the network using an agreed protocol (e.g. HTTP over TCP/IP).
2. The **server** is continuously **listening** on a known address/port; it receives the request and authenticates/validates it.
3. The server **processes** the request – e.g. runs application logic and queries the database.
4. The server sends a **response** (data, page or status/error) back to the client.
5. The client **receives and presents** the result to the user. The server can serve many clients concurrently.

```mermaid
sequenceDiagram
  participant C as Client
  participant S as Server
  participant DB as Database
  C->>S: request (e.g. HTTP GET)
  S->>DB: query
  DB-->>S: result
  S-->>C: response
```'''

ANS["ec3114-2023-05-18#2(b)"] = r'''**1. Standard, common visual language for communication.**
UML is an industry standard (OMG). All stakeholders – analysts, designers, programmers and clients – understand the same notation, which reduces misunderstanding and helps documentation and teamwork, even across organisations.

**2. Multiple views of the system / better understanding of complexity.**
UML provides structural diagrams (class, component, deployment) and behavioural diagrams (use case, activity, sequence, state). A complex system can be visualised from different perspectives at different levels of abstraction, helping to discover missing requirements and design errors early before coding.

**3. Supports object-oriented design, tool support and code generation.**
UML maps directly onto OO concepts (classes, inheritance, interfaces). CASE tools can generate code skeletons from class diagrams and reverse-engineer diagrams from code, which improves productivity, consistency and maintainability. It is also language- and process-independent.'''

ANS["ec3114-2023-05-18#2(c)"] = r'''Collaboration (communication) diagram – objects are linked, and messages are numbered to show their order:

```mermaid
flowchart LR
  U([":User"])
  UI[":LoginScreen"]
  LC[":LoginController"]
  AU[":AuthorizationDB"]
  T[":Timer"]
  APP[":Application"]
  U -- "1: clickLogin()<br/>3: enter(name, password)<br/>6a.1 [invalid & attempts<2]: re-enter(name, password)<br/>8: clickApplication()<br/>10: clickLogout()" --> UI
  UI -- "2: promptCredentials()" --> U
  UI -- "4: validate(name, password)" --> LC
  LC -- "5: checkAuthorization(name, password)" --> AU
  AU -- "6: result" --> LC
  LC -- "6b [invalid twice]: startTimeout(5 min)" --> T
  T -- "6b.1: returnToIdle()" --> UI
  LC -- "7 [valid]: logIn(user)" --> UI
  UI -- "9: execute()" --> APP
  UI -- "11: terminateSession()" --> LC
```

Points to show for full marks:
- Objects in the form `:ClassName` connected by links.
- Sequence numbers (1, 2, 3 …) with nested/alternative numbers for conditions.
- Guard conditions `[valid]`, `[invalid & attempts < 2]`, `[invalid twice]`.
- Time-out of 5 minutes, then return to idle mode.
- Logout terminates the session.'''

ANS["ec3114-2023-05-18#3(a)"] = r'''```mermaid
sequenceDiagram
  actor I as Instructor
  actor S as Students
  participant C as Copy Centre
  actor TA as TAs
  I->>S: notifyExam(date, material)
  I->>I: prepareExamPaper(with sample solutions)
  I->>C: requestCopies(examPaper, classSize)
  C-->>I: copies
  I->>S: handOutExam(time, location)
  S->>S: writeAnswers()
  S->>I: handInPapers()
  I->>TA: giveForMarking(papers, sampleSolutions)
  TA->>TA: markPapers()
  TA-->>I: markedPapers
  I->>I: recordMarks()
  I->>S: returnPapers()
```'''

ANS["ec3114-2023-05-18#3(b)"] = r'''```mermaid
flowchart LR
  I([Instructor])
  S([Student])
  TA([TA])
  CC([Copy Centre])
  subgraph SYS[Exam process]
    U1((Notify exam date & material))
    U2((Prepare exam paper))
    U3((Copy exam paper))
    U4((Hand out exam))
    U5((Write & hand in exam))
    U6((Mark exam papers))
    U7((Record marks))
    U8((Return papers))
  end
  I --- U1
  I --- U2
  I --- U4
  I --- U7
  I --- U8
  U3 --- CC
  U2 -. include .-> U3
  S --- U1
  S --- U5
  S --- U8
  TA --- U6
  I --- U6
```'''

ANS["ec3114-2023-05-18#3(c)"] = r'''State machine for a student taking the course (with the nested presentation process):

```mermaid
stateDiagram-v2
  [*] --> Registered
  state Taking_Course {
    [*] --> Attending
    state Attending {
      [*] --> NoLecture
      NoLecture --> OneLecture : attend lecture
      OneLecture --> LecturesDone : attend lecture
    }
    --
    state Presentation {
      [*] --> AwaitingDate
      AwaitingDate --> Preparing : date given by instructor
      Preparing --> Presented : give presentation [on assigned day]
    }
    --
    state Project {
      [*] --> Working
      Working --> Submitted : submit project [by last day of term]
    }
  }
  Registered --> Taking_Course
  Taking_Course --> Passed : all three regions complete
  Taking_Course --> Dropped : drop course
  Passed --> [*]
  Dropped --> [*]
```

- The three requirements (attend two lectures, give a presentation, complete a project) are **concurrent regions** of the composite state *Taking_Course*.
- *Presentation* has the sequence: date assigned → preparing → presented.
- The transition **drop course** can fire from any sub-state ("at any time the student can drop the course").
- *Passed* is reached only when all regions reach their final states.'''

ANS["ec3114-2023-05-18#4(a)"] = r'''```mermaid
classDiagram
  class Library {
    -name: String
  }
  class LibraryItem {
    <<abstract>>
    -id: String
    -title: String
    -referenceOnly: boolean
  }
  class Book
  class Video
  class CD
  class Author { -name: String }
  class Producer { -name: String }
  class Actor { -name: String }
  class Entertainer { -name: String }
  class Copy {
    -copyNo: int
    +loanPeriod(): Duration
  }
  class Loan {
    -loanDateTime: DateTime
    -returnDateTime: DateTime
  }
  class User {
    -name: String
    -address: String
    -phone: String
  }
  LibraryItem <|-- Book
  LibraryItem <|-- Video
  LibraryItem <|-- CD
  Library "1" o-- "*" LibraryItem : holds
  Library "1" o-- "*" User : registers
  Book "*" -- "1..*" Author
  Video "*" -- "1" Producer
  Video "*" -- "1..*" Actor
  CD "*" -- "1..*" Entertainer
  LibraryItem "1" *-- "1..*" Copy : copies
  Copy "1" -- "*" Loan
  User "1" -- "*" Loan
```

Design notes:
- `LibraryItem` is an abstract superclass with the shared **id#** and **title**; Book, Video and CD inherit from it.
- **Composition**: copies cannot exist without their library item (1..* copies per item).
- **Aggregation**: the library holds items and registers users.
- `Loan` records user, loan date/time and return date/time; a copy can have many loans over time.
- Loan period depends on `referenceOnly`: 2 hours (cannot leave library) vs 2 weeks.'''

ANS["ec3114-2023-05-18#4(b)"] = r'''Five functional requirements:

1. The system shall **record library items** (books, videos, CDs) with an id# and title, plus authors (books), producer and actors (videos) and entertainers (CDs).
2. The system shall **maintain one or more copies** of each library item.
3. The system shall allow a **copy to be loaned to a registered user**, recording the user, loan date and time.
4. The system shall **record the return** of a copy with the return date and time.
5. The system shall **apply the correct loan period**: 2 hours for reference-only material (not removable from the library) and 2 weeks for other material.

*(Also: maintain user details – name, address, phone.)*'''

# ---------- Oct 2023 ----------
ANS["ec3114-2023-10-06#1(a)"] = r'''1. **Understand stakeholder needs** – analysis clarifies what users actually need, not just what they first ask for, so the system solves the real business problem.
2. **Resolve conflicts and ambiguities** – different stakeholders may have contradictory requirements; analysis identifies and negotiates them, and rewrites vague statements so they are precise.
3. **Prioritise and define scope** – requirements are ranked (e.g. MoSCoW: must/should/could/won't) so the most important features are delivered within budget and time.
4. **Provide a sound basis for design and testing** – analysed requirements are modelled and specified so that designers can build from them and testers can verify them (traceability and acceptance criteria).'''

ANS["ec3114-2023-10-06#1(d)"] = r'''*Note: the question asks for five "interview fact-finding methods"; this is answered as five types/approaches of interviewing.*

1. **Structured interview** – a fixed set of prepared questions asked in the same order to every interviewee; easy to compare and analyse.
2. **Unstructured interview** – an open conversation with broad questions; good for exploring new problem areas.
3. **Semi-structured interview** – prepared core questions plus freedom to follow up interesting answers.
4. **Group interview** – several users interviewed together; saves time and reveals differences of opinion.
5. **Follow-up / one-to-one in-depth interview** – detailed interview with a key user or manager to clarify issues found earlier.

**Criteria used during interviews:** clear objectives; choose the right interviewees; prepare questions (open and closed); explain the purpose; begin broad then focus; avoid leading questions and jargon; listen actively and take notes/record with permission; keep to time; summarise and confirm the findings afterwards.

**Types of information uncovered:** facts about current procedures and volumes; opinions and feelings; business goals; problems and bottlenecks; informal procedures; requirements for the new system.'''

ANS["ec3114-2023-10-06#2(a)"] = r'''**i. Interviews** – allow in-depth, detailed information; the analyst can probe, clarify and observe body language; flexible; build rapport and user commitment.

**ii. Questionnaires** – reach many people quickly and cheaply, including those in distant locations; responses can be anonymous (more honest) and are easy to analyse statistically.

**iii. Workshops (JAD)** – bring users, managers and developers together; conflicts are resolved and decisions made quickly; requirements are agreed jointly, reducing development time and increasing ownership.

**iv. Document sampling** – provides factual, objective data (actual forms, reports, volumes); reveals data items and business rules in use; does not disturb users' work; useful for estimating volumes and error rates.'''

ANS["ec3114-2023-10-06#2(b)"] = r'''**i. Primary stakeholders** – people or groups **directly affected** by the system, usually its direct users or those whose work it changes (e.g. clerks and customers using a booking system). They provide most of the detailed requirements.

**ii. Secondary stakeholders** – those **indirectly affected** or who have an intermediary role: they do not use the system daily but receive its outputs or support it (e.g. managers receiving reports, IT support staff, suppliers).

**iii. Tertiary stakeholders** – those **not directly involved** but who have an interest in or influence over its success or failure (e.g. regulators, government bodies, competitors, shareholders, the wider public).'''

ANS["ec3114-2023-10-06#2(c)"] = r'''- **Iterative** means the system is developed through **repeated cycles** (iterations). Each iteration goes through analysis, design, implementation and testing, and the results are reviewed and used to refine requirements and design in the next cycle.
- **Incremental** means the system is **delivered in parts (increments)**. Each increment adds new, working functionality to what was built before, until the full system is complete.

Together (e.g. RUP, Agile/Scrum), working software is produced early, feedback from users is used continuously, risks are tackled early, and changes in requirements can be accommodated more easily than in the sequential waterfall approach.'''

ANS["ec3114-2023-10-06#2(d)"] = r'''- **Structural diagrams** show the **static** structure of the system – the things that exist and their relationships, which do not depend on time (e.g. class, object, component, deployment, package diagrams).
- **Behavioural diagrams** show the **dynamic** behaviour – what happens over time and how the system and its objects respond to events and interact (e.g. use case, activity, sequence, communication, state machine diagrams).'''

ANS["ec3114-2023-10-06#3(a)"] = r'''**External entities**
- Customer
- Airline flights database (worldwide airline / flight system)
- Excursion providers *(optional)*

**Processes (top-level)**
1. Plan trip
2. Book trip (reserve seats and excursion places)
3. Take deposit / payment
4. Confirm or cancel booking (within one week)
5. Amend trip
6. Cancel trip

**Data stores**
- D1 Customers
- D2 Trips (trip details, constituent flights and excursions)
- D3 Bookings / Reservations
- D4 Payments (deposits)
- D5 Excursions *(optional)*'''

ANS["ec3114-2023-10-06#3(b)"] = r'''In structured systems development the two diagrams model **complementary views**:

**Data Flow Diagrams (DFDs) – process/functional view**
- Show **how data moves** through the system: external entities, processes that transform data, data stores and data flows.
- Model **what the system does** (functions) without showing control logic or timing.
- Are levelled (context diagram → level 0 → lower levels) to decompose processes.
- Used to understand the current system, identify inputs/outputs and define the processing required in the new system.

**Entity Relationship Diagrams (ERDs) – data view**
- Show the **structure of stored data**: entities, their attributes and relationships with cardinalities.
- Model **what data the system stores**, independent of how it is processed.
- Used to design the logical and physical database (normalised tables, keys).

**Relationship between them:** each data store on a DFD should correspond to one or more entities on the ERD, and the attributes of entities should match the data dictionary definitions of the data flows. Together they cross-check each other for completeness and consistency.'''

ANS["ec3114-2023-10-06#3(c)"] = r'''DFDs are not normally used in OO development because:

- OO development models a system as **objects that combine data and behaviour** (encapsulation). DFDs deliberately **separate processes from data stores**, which conflicts with the OO view.
- OO methods use **UML**, which already provides equivalent views: use case and activity diagrams for functions, class diagrams for data, sequence/state diagrams for behaviour.
- DFD processes do not map cleanly to classes and methods, so moving from DFDs to an OO design is awkward and loses traceability.
- DFDs do not show inheritance, polymorphism or message passing between objects.'''

ANS["ec3114-2023-10-06#4(a)"] = r'''**i. Association**
An association is a structural relationship showing that objects of one class are connected to objects of another and can communicate. It has a name and multiplicities at each end.
*Polo example:* a **Customer** *books* **Trip** – one customer can have many trips (1 to 0..*), and a **Trip** *includes* one or more **Flights** (1 to 1..*).

**ii. Generalisation / inheritance**
A generalisation is an "is-a" relationship between a general superclass and more specialised subclasses. A subclass inherits all attributes and operations of the superclass and adds its own.
*Polo example:* **Trip** is the superclass with attributes Trip No., Start date, End date and Total cost. **IndividualTrip** and **GroupTrip** are subclasses; GroupTrip adds No of people and Discount.

```mermaid
classDiagram
  class Customer { name; address }
  class Trip { tripNo; startDate; endDate; totalCost }
  class IndividualTrip
  class GroupTrip { noOfPeople; discount }
  class Flight { flightNo; date }
  Customer "1" -- "0..*" Trip : books
  Trip "1" -- "1..*" Flight : includes
  Trip <|-- IndividualTrip
  Trip <|-- GroupTrip
```'''

ANS["ec3114-2023-10-06#4(b)"] = r'''```mermaid
sequenceDiagram
  actor Agent
  participant UI as :CancelTripUI
  participant T as :Trip
  participant C as :Customer
  participant F as :Flight
  Agent->>UI: enterTripNo(tripNo)
  UI->>T: findTrip(tripNo)
  T-->>UI: tripDetails
  UI->>C: getCustomerDetails()
  C-->>UI: customerDetails
  UI-->>Agent: display trip & customer details
  loop for each constituent flight
    UI->>F: getFlightDetails()
    F-->>UI: flightDetails
  end
  UI-->>Agent: display flight details
  UI->>Agent: askConfirmation()
  Agent->>UI: confirm()
  alt confirmed
    UI->>T: cancel()
    T->>F: cancelReservation()
    T-->>UI: cancelled
    UI-->>Agent: show "trip cancelled"
  end
```

Elements for full marks: actor (Agent), boundary object, entity objects (Trip, Customer, Flight), lifelines with activations, a `loop` fragment for the constituent flights, an `alt`/`opt` fragment for confirmation, and return messages.'''

# ---------- May 2024 ----------
ANS["ec3114-2024-05-24#1(a)"] = r'''```mermaid
stateDiagram-v2
  [*] --> Purchased : buy DVD
  Purchased --> Packaged : package / put in plastic case with ID label
  Packaged --> InDatabase : register / add to store database
  InDatabase --> Available : put up for rental
  Available --> Rented : check out / record due date (3 days)
  Rented --> Available : return [not damaged]
  Rented --> Removed : return [damaged] / delete from database
  Rented --> Overdue1 : after(3 days) [not returned] / call customer next day
  Overdue1 --> Available : return [not damaged]
  Overdue1 --> Overdue2 : after(2 days) [not returned] / call customer again
  Overdue2 --> Available : return [not damaged]
  Overdue2 --> WithCollectionAgency : after(2 days) [not returned] / delegate to collection agency
  WithCollectionAgency --> Removed : / remove from collection
  Available --> Removed : annual inventory [missing] / remove from database
  Removed --> [*]
```

Transition label format: **event [guard] / action**.
- Events: *check out*, *return*, *after(3 days)*, *after(2 days)*, *annual inventory*.
- Guards: `[not returned]`, `[damaged]`, `[not damaged]`, `[missing]`.
- Actions: *call customer*, *delegate to collection agency*, *remove from database*.
- Overdue1/Overdue2 can also return damaged → Removed (same rule as Rented).'''

ANS["ec3114-2024-05-24#1(b)"] = r'''```mermaid
sequenceDiagram
  actor Customer
  participant Sys as Chapters e-commerce system
  participant Bank
  participant Orders as Orders Department
  Customer->>+Sys: browse book list
  Sys-->>Customer: list of books
  Customer->>Sys: selectBook(bookId)
  Customer->>Sys: provideCreditCardInfo(card)
  Sys->>+Bank: requestAuthorization(card, amount)
  Bank-->>-Sys: authorization result
  alt authorization positive
    Sys-->>Customer: confirm sale
    Sys->>+Orders: sendOrder(order)
    Note over Orders: wait until book is available
    Orders->>Customer: shipBook()
    Orders->>+Bank: chargeCard(card, amount)
    Bank-->>-Orders: charge confirmed
    deactivate Orders
  else authorization refused
    Sys-->>Customer: payment rejected
  end
  deactivate Sys
```

The activation bars (`+`/`-`) show the time intervals in which each participant is active, as the question requires. Actors: Customer, Bank, Orders Department; system: Chapters e-commerce system.'''

ANS["ec3114-2024-05-24#2(a)"] = r'''| Technique | Scenario where it may not be suitable or effective |
|---|---|
| **I. Document review** | Documents are out of date or do not reflect actual practice – e.g. a procedures manual written five years ago that staff no longer follow; informal workarounds are not documented. |
| **II. Interview** | Users are many and geographically dispersed (e.g. 2,000 branch staff in many countries), so interviewing enough of them is too slow and costly; or the interviewee is defensive about the new system and gives biased answers. |
| **III. Observation** | Workers change their behaviour when watched (Hawthorne effect), or the task is infrequent or confidential – e.g. year-end closing that happens once a year, or confidential HR counselling sessions. |
| **IV. Document sampling** | The population of documents is small or highly varied, so a sample is not representative; or the documents contain sensitive personal data that cannot be accessed for privacy reasons. |
| **V. Questionnaire** | The information needed is complex or exploratory and cannot be captured with fixed questions, or users have low literacy or response rates are low – e.g. asking senior managers about strategic goals. |'''

ANS["ec3114-2024-05-24#2(b)"] = r'''- **Structural modelling** describes the **static structure** – the data/objects in the system and their relationships (e.g. class diagrams, ERDs).
- **Functional modelling** describes **what the system does** – the business processes and the interaction between users and system (e.g. use case, activity diagrams, DFDs).
- **Behavioural modelling** describes the **dynamic behaviour over time** – how objects interact and change state in response to events (e.g. sequence, communication, state machine diagrams).'''

ANS["ec3114-2024-05-24#2(c)"] = r'''**Reasons for failure in product quality**
1. **Poor or incomplete requirements** – the product does not do what users need because requirements were misunderstood or not validated.
2. **Inadequate testing / quality assurance** – insufficient time or resources for testing leaves many defects in the delivered system.
3. **Poor design and technical decisions** – weak architecture or unsuitable technology causes poor performance, security problems and difficult maintenance.

**Reasons for failure in IT team productivity**
1. **Poor project management** – unrealistic schedules, weak planning and monitoring, unclear roles.
2. **Lack of skills / training and high staff turnover** – the team is unfamiliar with tools or domain; knowledge is lost when members leave.
3. **Poor communication and frequent requirement changes (scope creep)** – misunderstandings within the team and with users cause rework and wasted effort.

*(Other valid reasons: low motivation, inadequate tools/CASE support, lack of user involvement.)*'''

ANS["ec3114-2024-05-24#3(a)"] = r'''1. **End users (operational users)** – people who use the system daily, e.g. clerks or customers; provide detailed task and interface requirements.
2. **Managers / business owners (clients, sponsors)** – fund and approve the project; provide business goals, priorities and budget limits.
3. **Domain experts** – people with specialist knowledge of the business area (e.g. accountants, doctors) who explain business rules and regulations.
4. **IT staff / developers / system administrators** – provide technical requirements and constraints such as platform, integration, security and maintenance needs.
5. **External stakeholders – customers, suppliers and partners** – interact with the system from outside the organisation (e.g. online ordering, supplier portals) and provide interface requirements.
6. **Regulators / government bodies and auditors** – define legal, compliance and audit requirements the system must satisfy (e.g. data protection, tax rules).'''

ANS["ec3114-2024-05-24#3(b)"] = r'''| | Functional requirements | Non-functional requirements |
|---|---|---|
| Meaning | What the system must **do** – services, functions, behaviour | **How well** the system performs – qualities and constraints |
| Focus | Features, inputs, processing, outputs | Performance, security, usability, reliability, portability |
| Verification | Tested by functional/acceptance tests of each feature | Measured against quality metrics (response time, uptime) |
| If missing | System lacks a feature | System works but may be slow, insecure or unusable |

**Functional examples**
1. The system shall allow customers to place an order online.
2. The system shall generate a monthly sales report for the manager.

**Non-functional examples**
1. The system shall respond to user requests within 2 seconds.
2. The system shall be available 99.9% of the time.'''

ANS["ec3114-2024-05-24#3(c)"] = r'''Five object-oriented models / UML diagrams used in OO modelling:

1. Use case diagram
2. Class diagram
3. Object diagram
4. Sequence diagram
5. State machine (statechart) diagram

*(Also: activity, communication/collaboration, component, deployment and package diagrams.)*'''

ANS["ec3114-2024-05-24#4(a)"] = r'''1. **Project manager** – plans, schedules, assigns tasks, controls budget and risks, and reports progress to management.
2. **Systems analyst / business analyst** – gathers and analyses requirements, models the system and acts as the link between users and the technical team.
3. **System architect / designer** – designs the overall architecture, database and interfaces based on the requirements.
4. **Programmers / developers** – write, unit-test and document the program code according to the design.
5. **Testers / QA engineers** – plan and execute tests to verify that the system meets the requirements and quality standards.
6. **Database administrator** – designs and maintains the database, ensuring integrity, security, backup and performance.

*(Also acceptable: UI/UX designer, network/security specialist, technical writer, trainer, end-user representative.)*'''

ANS["ec3114-2024-05-24#4(b)"] = r'''1. **Main (basic / normal / "happy path") scenario** – the most common sequence of steps in which everything goes as expected and the actor achieves the goal. *E.g. a customer logs in, selects products, pays successfully and receives confirmation.*

2. **Alternative scenario** – a different but still valid path to the goal, caused by a choice or condition. *E.g. the customer chooses to pay by e-wallet instead of credit card, or uses a discount voucher.*

3. **Exception (error) scenario** – a path where something goes wrong and the goal may not be reached; the system must handle the error. *E.g. the card is declined or the item is out of stock, so the system shows an error and asks for another payment method.*'''

ANS["ec3114-2024-05-24#4(c)"] = r'''1. **Identify stakeholder needs** – discover what users and the business actually require from the system.
2. **Detect and resolve conflicts and inconsistencies** – among requirements from different stakeholders.
3. **Define the system scope and priorities** – agree what will and will not be built.
4. **Produce verifiable, well-documented requirements** – that can be used as a basis for design, development and testing.'''

# ---------- Oct 2024 ----------
ANS["ec3114-2024-10-01#1(a)"] = r'''**Elicitation techniques – analysis**

| Technique | Strengths | Weaknesses |
|---|---|---|
| Interviews | In-depth, can probe and clarify | Time-consuming; few users reached |
| Questionnaires/surveys | Reach many users cheaply; quantitative | No follow-up; low response; shallow answers |
| Observation | Reveals actual practice, informal procedures | Hawthorne effect; time-consuming |
| Workshops / JAD / focus groups | Fast consensus, resolve conflicts | Hard to schedule; dominant participants |
| Prototyping | Users react to something concrete; validates UI | Can raise expectations; cost of building |
| Document analysis | Objective data; no user time | Documents may be outdated |

**Most effective for a wide range of users:** a **combination led by questionnaires/online surveys, supported by prototyping**.
- Surveys are the only practical way to collect requirements from a large, diverse and dispersed population at low cost, and the results can be analysed statistically to find common needs.
- Because surveys lack depth, follow them with **prototype testing / focus groups** with representative user groups (e.g. different ages, skill levels, roles) to validate and refine the requirements.

*Any well-justified choice can earn marks; justification must link the technique to the large number and variety of users.*'''

ANS["ec3114-2024-10-01#1(b)"] = r'''- **Functional requirements** – what the system must do.
  *Hospital example:* "The system shall allow receptionists to register a new patient and schedule an appointment with a doctor."
- **Non-functional requirements** – qualities describing how well the system performs.
  *Hospital example:* "Patient records shall be accessible only to authorised staff, and the system shall be available 24/7 with 99.9% uptime."
- **Constraints** – restrictions imposed on the solution or the project that limit design choices (technology, budget, legal, schedule).
  *Hospital example:* "The system must comply with health-data privacy law and must run on the hospital's existing Oracle database; it must be delivered within 12 months."

Difference: functional requirements describe behaviour; non-functional requirements describe quality attributes of that behaviour; constraints are fixed conditions the developers have no choice about.'''

ANS["ec3114-2024-10-01#1(c)"] = r'''| SDLC phase | Main deliverables |
|---|---|
| **1. Planning / feasibility** | Project request, feasibility study report, project plan/schedule, budget, scope statement |
| **2. Requirements analysis** | Requirements specification (SRS), use case models, DFDs/process models, data dictionary |
| **3. Design** | System design specification: architecture, database design (ERD/schema), interface/UI designs, class and sequence diagrams |
| **4. Implementation (development)** | Source code, executable modules, unit test results, technical documentation |
| **5. Testing** | Test plan, test cases, test reports, defect logs, user acceptance sign-off |
| **6. Deployment** | Installed system, data conversion, user manuals, training materials, go-live report |
| **7. Maintenance** | Change requests, patches/updates, maintenance logs, performance reports |

**Most critical phase: requirements analysis.**
- Every later phase depends on correct requirements: if they are wrong or incomplete, the system will be built correctly but will solve the wrong problem.
- Studies consistently show that requirement errors are the most expensive to fix when discovered late (in testing or after delivery).
- Good requirements enable accurate estimates, proper design, meaningful test cases and user acceptance.

*(Arguing for design or testing can also earn marks if well justified.)*'''

ANS["ec3114-2024-10-01#2(a)"] = r'''Use case diagrams support functional requirement analysis by:

1. **Identifying actors and their goals** – they show who interacts with the system and what each actor wants to achieve, so no user group is missed.
2. **Defining system scope** – the system boundary separates what the system does from what is outside it.
3. **Capturing functional requirements as use cases** – each use case represents a function delivering value to an actor (e.g. *Place Order*); use case descriptions detail main, alternative and exception flows.
4. **Structuring and reusing requirements** – «include», «extend» and generalisation relationships show shared and optional behaviour.
5. **Communicating with stakeholders** – the simple notation is easy for non-technical users to understand and validate, and use cases later drive design and test cases (traceability).'''

ANS["ec3114-2024-10-01#2(b)"] = r'''A **data dictionary** is a centralised repository of definitions of all the data elements, data structures, data flows and data stores used in a system ("data about data"), recording name, aliases, description, type, length, allowed values, source and usage.

**Importance in system design**
- **Consistency** – everyone uses the same names and meanings for data, avoiding duplication and conflicts.
- **Database design** – provides field types, sizes and validation rules needed to create tables and constraints.
- **Validation and data quality** – defines allowable values and rules that the programs must enforce.
- **Documentation and communication** – supports DFDs/ERDs and helps programmers, testers and maintainers.
- **Maintenance and impact analysis** – shows where each data item is used, so the effect of changes can be assessed.'''

ANS["ec3114-2024-10-01#2(c)"] = r'''**Object-Oriented Analysis and Design (OOAD)** is an approach to developing software by modelling the system as a collection of interacting **objects** that combine data (attributes) and behaviour (methods).
- **OOA (analysis)** identifies the objects/classes in the problem domain, their relationships and responsibilities, mainly through use cases and domain (class) models.
- **OOD (design)** refines these into a software solution: detailed classes, interfaces, interactions (sequence diagrams), and the architecture, ready for implementation in an OO language. UML is the standard notation.

**Applying OOAD principles for a robust architecture**
1. **Encapsulation** – hide each class's internal data behind a public interface, so changes inside a class do not break other parts.
2. **Abstraction** – model only essential features; use interfaces/abstract classes to separate *what* from *how*.
3. **Inheritance** – place shared behaviour in superclasses to reuse code and keep consistency.
4. **Polymorphism** – write code against general types so new subclasses (e.g. new payment types) can be added without changing existing code (open–closed principle).
5. **High cohesion and low coupling** – each class has one clear responsibility; classes depend on few others, making modules independent, testable and replaceable.
6. **Modularity / layered architecture and design patterns** – organise classes into layers (presentation, business, data) and apply proven patterns (MVC, Factory, Observer) to improve maintainability, scalability and reuse.'''

ANS["ec3114-2024-10-01#2(d)"] = r'''**Screen prototypes** are mock-ups or working models of the user interface (sketches, wireframes, clickable prototypes) shown to stakeholders before full development.

Role in validating system design:
- **Make requirements concrete** – users can see and try the screens, which reveals missing, wrong or misunderstood requirements far better than written specifications.
- **Early feedback and iteration** – changes can be made cheaply before coding; designs are refined over several review cycles.
- **Validate usability and workflow** – stakeholders check that navigation, layout, data fields and task flow fit how they actually work.
- **Improve communication and agreement** – a shared visual reference reduces ambiguity between users and developers and helps obtain sign-off.
- **Reduce risk** – lowers the chance of rejection at acceptance testing and of costly rework.

Caution: users may think a prototype is the finished system, so expectations must be managed.'''

ANS["ec3114-2024-10-01#3"] = r'''**Class diagram – Online Shopping System**

```mermaid
classDiagram
  class User {
    <<abstract>>
    #userId: String
    #name: String
    #email: String
    #password: String
    +login(): boolean
    +logout()
  }
  class Customer {
    -shippingAddress: String
    -phone: String
    +register()
    +placeOrder(cart): Order
    +viewOrderHistory(): List~Order~
  }
  class Admin {
    +addProduct(p: Product)
    +updateProduct(p: Product)
    +removeProduct(id: String)
  }
  class Product {
    -productId: String
    -name: String
    -description: String
    -price: double
    -stockQty: int
    +updateStock(qty: int)
    +isAvailable(qty: int): boolean
  }
  class Category {
    -categoryId: String
    -name: String
  }
  class ShoppingCart {
    -cartId: String
    +addItem(p: Product, qty: int)
    +removeItem(p: Product)
    +calculateTotal(): double
    +clear()
  }
  class CartItem {
    -quantity: int
    +subtotal(): double
  }
  class Order {
    -orderId: String
    -orderDate: Date
    -status: String
    -totalAmount: double
    +confirm()
    +cancel()
    +calculateTotal(): double
  }
  class OrderItem {
    -quantity: int
    -unitPrice: double
    +subtotal(): double
  }
  class Payment {
    -paymentId: String
    -amount: double
    -method: String
    -status: String
    +process(): boolean
  }
  User <|-- Customer
  User <|-- Admin
  Category "1" o-- "*" Product : groups
  Customer "1" -- "1" ShoppingCart : has
  ShoppingCart "1" *-- "*" CartItem
  CartItem "*" --> "1" Product
  Customer "1" -- "0..*" Order : places
  Order "1" *-- "1..*" OrderItem
  OrderItem "*" --> "1" Product
  Order "1" -- "1" Payment : paid by
  Admin "1" -- "*" Product : manages
```

**Explanation of design choices**
- **Generalisation:** `Customer` and `Admin` inherit common login data/behaviour from an abstract `User` class, avoiding duplication.
- **Association:** a customer places zero or more orders; each order has exactly one payment; admins manage products.
- **Composition:** `OrderItem`s exist only as part of an `Order` (and `CartItem`s as part of a cart); deleting the order deletes its lines. Order lines store `unitPrice` so later price changes do not alter past orders.
- **Aggregation:** a `Category` groups products, but products can exist independently.
- **Encapsulation:** attributes are private (`-`); behaviour is exposed through public methods (`+`).

**Assumptions**
- Each customer has one active shopping cart.
- Each order is paid with one payment (no split payments).
- A product belongs to one category; stock is held as a single quantity (no warehouses).
- Delivery/shipping details are kept as an attribute of Customer for simplicity.'''

ANS["ec3114-2024-10-01#4"] = r'''**Activity diagram – online food ordering on a restaurant platform**

```mermaid
flowchart TB
  S((●)) --> A1[Open app / website]
  A1 --> A2[Browse menu]
  A2 --> A3[Select food item & options]
  A3 --> A4[Add item to cart]
  A4 --> D1{Add more items?}
  D1 -- yes --> A2
  D1 -- no --> A5[Review cart]
  A5 --> D2{Cart OK?}
  D2 -- edit --> A6[Modify quantities / remove items] --> A5
  D2 -- yes --> A7[Place order: enter delivery details]
  A7 --> D3{Logged in?}
  D3 -- no --> A8[Log in / register] --> A9
  D3 -- yes --> A9[Choose payment method]
  A9 --> A10[Process payment]
  A10 --> D4{Payment successful?}
  D4 -- no --> A11[Show error & retry] --> D5{Retry?}
  D5 -- yes --> A9
  D5 -- no --> E1((◉ order cancelled))
  D4 -- yes --> F1[[fork]]
  F1 --> A12[Send order confirmation to customer]
  F1 --> A13[Send order to restaurant kitchen]
  A12 --> J1[[join]]
  A13 --> J1
  J1 --> E2((◉ end))
```

**Notation used:** initial node (●), activity/action nodes, decision diamonds with guards (e.g. *[payment successful]*), merge back-flows for loops, fork/join bars for the parallel confirmation and kitchen notification, and final nodes (◉).

**How the diagram helps optimise efficiency and user satisfaction**
1. **Identifies bottlenecks and unnecessary steps** – e.g. the forced log-in decision before payment can be moved earlier or replaced by guest checkout to reduce abandoned carts.
2. **Exposes error handling** – the payment-failure loop shows where customers may get stuck; designers can add clear messages, saved cards or alternative payment methods.
3. **Reveals parallelism** – sending confirmation and kitchen notification concurrently shortens waiting time.
4. **Supports measurement** – each activity can be instrumented (time spent, drop-off rate) to target improvements.
5. **Shared understanding** – developers, restaurant owners and UX designers can agree on the workflow, and the diagram serves as a basis for test cases covering every path.'''

# ---------- May 2025 ----------
ANS["ec3114-2025-05-20#1(a)"] = r'''**Purpose of software modelling:** to create simplified, abstract representations (models/diagrams such as UML) of a system so that its requirements, structure and behaviour can be understood, communicated and analysed **before and during** construction.

**How it improves the development process**
- **Better communication** – a common visual language between users, analysts and developers reduces misunderstanding.
- **Early error detection** – missing or conflicting requirements and design flaws are found on paper, where they are cheap to fix.
- **Manages complexity** – large systems are viewed from different perspectives and levels of detail.
- **Guides implementation and testing** – models serve as blueprints for coding (even code generation) and as a basis for test cases and documentation, aiding maintenance.'''

ANS["ec3114-2025-05-20#1(b)"] = r'''- **Functional requirements** define **what the system must do** – its services, functions and behaviour in response to inputs. *E.g. "The system shall allow users to reset their password by email."*
- **Non-functional requirements** define **how well** the system must perform – quality attributes and constraints such as performance, security, usability, reliability and portability. *E.g. "Pages shall load within 2 seconds."*

**Differences:** functional requirements describe features and can be tested by checking whether a function works; non-functional requirements describe properties of the whole system and are measured against metrics. Missing a functional requirement means a feature is absent; missing a non-functional requirement means the system may work but be slow, insecure or hard to use.'''

ANS["ec3114-2025-05-20#1(c)"] = r'''**Importance of a use case diagram**
- Captures **functional requirements** from the users' point of view: who uses the system (actors) and what goals they achieve (use cases).
- Defines the **system boundary/scope**.
- Is simple enough for **non-technical stakeholders to validate**.
- Drives later work: use case descriptions → sequence diagrams, design and **test cases**.

**Example – ATM system**

```mermaid
flowchart LR
  C([Customer])
  B([Bank system])
  subgraph ATM
    U1((Withdraw cash))
    U2((Check balance))
    U3((Deposit money))
    U4((Authenticate PIN))
  end
  C --- U1
  C --- U2
  C --- U3
  U1 -. include .-> U4
  U2 -. include .-> U4
  U3 -. include .-> U4
  U1 --- B
```
The diagram shows at a glance that a customer can withdraw, check balance and deposit, that each requires PIN authentication («include»), and that the external bank system takes part in withdrawals.'''

ANS["ec3114-2025-05-20#1(d)"] = r'''UML 2 diagrams fall into **structural** and **behavioural** groups.

| Diagram | Purpose | Real-world example |
|---|---|---|
| **Use case** (behavioural) | Shows actors and the functions (goals) the system provides | Online banking: customer can *transfer funds*, *pay bills*, *view statement* |
| **Activity** (behavioural) | Models workflow/business process with decisions and parallel flows | Loan application approval process in a bank |
| **Sequence** (interaction) | Shows time-ordered messages between objects for one scenario | Messages exchanged when a customer checks out in an e-shop |
| **Communication/collaboration** (interaction) | Shows object links and numbered messages | Login interaction between UI, controller and database |
| **State machine** (behavioural) | Shows states of one object and transitions triggered by events | Order lifecycle: *placed → paid → shipped → delivered / cancelled* |
| **Class** (structural) | Shows classes, attributes, methods and relationships | Library system with Book, Member, Loan classes |
| **Object** (structural) | Snapshot of object instances at a moment | Example: member *Ali* borrowing book *#123* |
| **Component** (structural) | Shows software components and their interfaces | Payment service, inventory service and web front-end in an e-commerce platform |
| **Deployment** (structural) | Shows physical hardware nodes and the software deployed on them | Web server, application server and database server for a hospital system |
| **Package** (structural) | Groups model elements into packages showing dependencies | Organising a large ERP into Sales, HR and Finance packages |

Structural diagrams describe the static architecture; behavioural diagrams describe dynamic behaviour. Together they give a complete view of the system.'''

ANS["ec3114-2026-02-18#2(c)"] = r'''**Steps in the requirements gathering process**
1. **Identify stakeholders** – list everyone affected by or influencing the system (users, managers, IT, regulators).
2. **Define goals and scope** – clarify business objectives and system boundaries.
3. **Elicit requirements** – use interviews, questionnaires, observation, workshops, document analysis and prototyping.
4. **Analyse and document** – organise, classify (functional/non-functional/constraints), remove conflicts and ambiguities, and model them (use cases, DFDs).
5. **Prioritise** – rank requirements (e.g. MoSCoW) according to business value, cost and risk.
6. **Validate and confirm** – review with stakeholders through walkthroughs and prototypes; obtain sign-off.
7. **Manage requirements** – baseline the specification and control changes with traceability.

**Why accurate early requirements are essential**
- **Cost of change** – defects in requirements found after implementation cost many times more to fix than during analysis.
- **Building the right system** – inaccurate requirements lead to a system users reject even if it is technically correct.
- **Reliable planning** – accurate scope allows realistic estimates of cost, time and resources, and avoids scope creep.
- **Basis for design and testing** – designers and testers depend on clear requirements; acceptance criteria come from them.
- **Stakeholder satisfaction and reduced risk** – early agreement builds trust and reduces project failure, which is commonly linked to poor requirements.'''

ANS["ec3114-2025-05-20#2(b)"] = r'''A **sequence diagram** is a UML interaction diagram that shows how objects interact in a particular scenario, emphasising the **time order of messages**. Objects are arranged horizontally with vertical **lifelines**; messages are arrows from top (earlier) to bottom (later); activation bars show when an object is active; fragments (`alt`, `loop`, `opt`) show conditions and repetition.

**Difference from a collaboration (communication) diagram**
| Sequence diagram | Collaboration diagram |
|---|---|
| Emphasises **time ordering** of messages | Emphasises **structural links/relationships** between objects |
| Time shown by vertical position | Time shown by **sequence numbers** (1, 1.1, 2 …) |
| Lifelines and activations shown | No lifelines; objects connected by links |
| Easier to read complex flows and fragments | Better for showing which objects collaborate |

**Example – ATM withdrawal**

```mermaid
sequenceDiagram
  actor Customer
  participant ATM
  participant Bank
  Customer->>ATM: insertCard, enterPIN
  ATM->>Bank: verify(PIN)
  Bank-->>ATM: ok
  Customer->>ATM: withdraw(amount)
  ATM->>Bank: debit(amount)
  Bank-->>ATM: approved
  ATM-->>Customer: dispense cash
```
The same scenario as a collaboration diagram would show *Customer — ATM — Bank* connected by links with messages labelled *1: insertCard, 2: verify(PIN), 3: withdraw(amount), 4: debit(amount), 5: dispense cash*.'''

ANS["ec3114-2025-05-20#2(c)"] = r'''**OOAD** is a software engineering approach that models a system as a set of interacting **objects**, each combining data (attributes) and behaviour (methods).
- **Object-Oriented Analysis** – studies the problem domain to identify objects/classes, their responsibilities and relationships (use cases, domain class model).
- **Object-Oriented Design** – turns the analysis model into a software design: detailed classes, interfaces, interactions and architecture, using UML, ready to implement in an OO language.

**Using OOAD principles to build a strong architecture**
1. **Encapsulation** – each class hides its data; others interact through methods → changes stay local; data is protected.
2. **Abstraction** – interfaces/abstract classes define *what* a component does, not *how* → parts can be replaced (e.g. swap payment providers).
3. **Inheritance** – common behaviour in superclasses → reuse and consistency.
4. **Polymorphism** – code works with general types; new subclasses can be added without changing callers → extensible system.
5. **High cohesion, low coupling** – classes with a single responsibility and few dependencies → easier testing, maintenance and parallel development.
6. **Modular layered architecture and design patterns** – separate presentation, business logic and data layers (e.g. MVC); use proven patterns (Factory, Observer, Singleton) → scalability and maintainability.'''

ANS["ec3114-2025-05-20#3"] = r'''**Class diagram – Online Food Ordering System**

```mermaid
classDiagram
  class User {
    <<abstract>>
    #userId: String
    #name: String
    #email: String
    #phone: String
    +login(): boolean
    +logout()
  }
  class Customer {
    -deliveryAddress: String
    +browseMenu(r: Restaurant)
    +placeOrder(): Order
    +trackOrder(id: String): String
  }
  class RestaurantStaff {
    -role: String
    +updateMenu(m: Menu)
    +updateOrderStatus(o: Order, s: String)
  }
  class Restaurant {
    -restaurantId: String
    -name: String
    -address: String
    +getMenu(): Menu
  }
  class Menu {
    -menuId: String
    -title: String
    +addItem(i: MenuItem)
    +removeItem(id: String)
  }
  class MenuItem {
    -itemId: String
    -name: String
    -price: double
    -available: boolean
    +setAvailability(b: boolean)
  }
  class Order {
    -orderId: String
    -orderDate: DateTime
    -status: String
    +addLine(i: MenuItem, qty: int)
    +calculateTotal(): double
    +cancel()
  }
  class OrderLine {
    -quantity: int
    -unitPrice: double
    +subtotal(): double
  }
  class Payment {
    <<abstract>>
    -amount: double
    -status: String
    +process(): boolean
  }
  class CardPayment { -cardNo: String }
  class CashOnDelivery
  User <|-- Customer
  User <|-- RestaurantStaff
  Restaurant "1" *-- "1..*" Menu
  Menu "1" o-- "*" MenuItem
  Restaurant "1" -- "*" RestaurantStaff : employs
  Customer "1" -- "0..*" Order : places
  Order "*" -- "1" Restaurant : sent to
  Order "1" *-- "1..*" OrderLine
  OrderLine "*" --> "1" MenuItem
  Order "1" -- "1" Payment
  Payment <|-- CardPayment
  Payment <|-- CashOnDelivery
```

**Design choices**
- **Generalisation:** `Customer` and `RestaurantStaff` specialise `User` (shared login data); `CardPayment` and `CashOnDelivery` specialise an abstract `Payment`, so new payment types can be added (polymorphic `process()`).
- **Composition:** a menu belongs to one restaurant; order lines cannot exist without their order.
- **Aggregation:** menu items are grouped in a menu but can be moved between menus.
- **Associations with multiplicities:** a customer places 0..* orders; each order goes to exactly one restaurant and has one payment.
- `OrderLine.unitPrice` is stored so later menu price changes do not alter past orders.

**Assumptions:** one order comes from a single restaurant; one payment per order; delivery is handled as an order status (no separate driver class); staff manage the menu of their own restaurant.'''

ANS["ec3114-2025-05-20#4"] = r'''**Activity diagram – ordering through a food delivery app**

```mermaid
flowchart TB
  subgraph Customer
    S((●)) --> C1[Open app & log in]
    C1 --> C2[Browse restaurants / menu]
    C2 --> C3[Select items & quantity]
    C3 --> D1{More items?}
    D1 -- yes --> C2
    D1 -- no --> C4[Review cart & place order]
    C4 --> C5[Choose payment method & pay]
    C9[Receive confirmation & ETA] --> E((◉))
    C10[See payment failed message] --> D3{Retry?}
    D3 -- yes --> C5
    D3 -- no --> X((◉ cancelled))
  end
  subgraph App_System[App system]
    A1[Validate cart & delivery address]
    A2[Process payment with gateway]
    D2{Payment approved?}
    A3[Create order record]
    A4[Send confirmation]
  end
  subgraph Restaurant
    R1[Receive & accept order]
    R2[Prepare food]
  end
  C4 --> A1 --> C5
  C5 --> A2 --> D2
  D2 -- no --> C10
  D2 -- yes --> A3 --> F[[fork]]
  F --> A4 --> C9
  F --> R1 --> R2
```

**Labels:** initial/final nodes, actions, decisions with guards (*more items?*, *payment approved?*), loops (adding items, retrying payment), fork for parallel flows, and swimlanes for Customer, App system and Restaurant.

**How the diagram helps evaluate and enhance the workflow**
- **Visualises the entire process end-to-end**, making redundant or slow steps visible (e.g. log-in before browsing could be delayed until checkout).
- **Highlights decision points and failure paths** (payment failure) so error handling and retry options can be improved.
- **Shows responsibilities** through swimlanes, clarifying hand-offs between app and restaurant and where delays occur.
- **Reveals opportunities for parallelism/automation** – e.g. notifying the restaurant while sending confirmation.
- **Provides a basis for metrics and testing** – each path becomes a test scenario; drop-off at each activity can be measured to guide UX improvements.'''

ALIAS = {
  "ec3114-2025-05-20#2(a)": "ec3114-2026-02-18#2(c)",
  "ec3114-2026-02-18#1(b)": "ec3114-2024-10-01#1(b)",
  "ec3114-2026-02-18#1(c)": "ec3114-2024-10-01#1(c)",
  "ec3114-2026-02-18#2(a)": "ec3114-2024-10-01#2(a)",
  "ec3114-2026-02-18#2(b)": "ec3114-2025-05-20#2(b)",
}

# ---------- Nov 2025 ----------
ANS["ec3114-2025-11-17#1(a)"] = r'''Benefits of software modelling in a project:

1. **Improves communication** – diagrams give developers, analysts and clients a shared, unambiguous understanding of the system.
2. **Finds errors early** – inconsistencies and missing requirements are detected during modelling, reducing costly rework.
3. **Manages complexity** – the system can be viewed at different abstraction levels and from different perspectives (structure, behaviour, functions).
4. **Guides development, testing and maintenance** – models act as blueprints for coding, sources for test cases and up-to-date documentation for future changes.'''

ANS["ec3114-2025-11-17#1(b)"] = r'''*(The question reads "functional and constraints"; this is answered as functional requirements vs constraints.)*

- **Functional requirements** define the services the system must provide – *what the system does*. *E.g. "The system shall allow a librarian to issue a book to a member."*
- **Constraints** are restrictions on the design or the project that limit how the solution may be built; developers cannot negotiate them freely. *E.g. "The system must be built in Java and use the existing MySQL database", "must comply with data-protection law", "must be delivered within six months".*

**Difference:** functional requirements describe required *behaviour*; constraints describe *limits* (technology, legal, budget, schedule, standards) on the solution, regardless of behaviour.'''

ANS["ec3114-2025-11-17#1(c)"] = r'''**Significance of class diagrams**
- Show the **static structure** of the system: classes, attributes, methods and the relationships between them (association, aggregation, composition, inheritance) with multiplicities.
- Act as the **blueprint for object-oriented code** and often for the database schema.
- Help identify responsibilities, reuse (inheritance) and dependencies, improving design quality.
- Provide documentation for communication and maintenance.

**Example**

```mermaid
classDiagram
  class Student {
    -studentId: String
    -name: String
    +enrol(c: Course)
  }
  class Course {
    -code: String
    -title: String
    -credits: int
  }
  class Enrolment {
    -semester: String
    -grade: String
  }
  Student "1" -- "*" Enrolment
  Course "1" -- "*" Enrolment
```
It shows that a student can have many enrolments, each enrolment refers to exactly one course, and grades are recorded per enrolment.'''

ANS["ec3114-2025-11-17#1(d)"] = r'''Structured (process-oriented) analysis uses these main models:

| Diagram | Purpose | Example of use |
|---|---|---|
| **Context diagram** | Top-level DFD showing the whole system as one process and its external entities and data flows; defines scope | Scope of a payroll system with Employee, HR and Bank entities |
| **Data Flow Diagram (DFD)** (levels 0, 1, 2…) | Shows processes, data stores, data flows and external entities – how data moves and is transformed | Order processing: *receive order → check stock → invoice → dispatch* |
| **Entity Relationship Diagram (ERD)** | Models stored data: entities, attributes and relationships with cardinality | Database design for a hospital: Patient, Doctor, Appointment |
| **Data dictionary** | Defines every data element, structure, flow and store used in the DFD/ERD | Defines *Invoice = Invoice No + Date + {Item} + Total* |
| **Process specifications** (structured English, decision tables/trees) | Describe the logic inside each lowest-level process | Discount rule: decision table for customer type and order value |
| **Structure chart** (design) | Shows the hierarchy of program modules and the data/control passed between them | Module design of a billing program |
| **State transition diagram** | Shows the states of the system and events causing transitions (real-time behaviour) | ATM states: *idle → card inserted → PIN verified → transaction* |

Together these separate the **process view** (DFD, process specs), the **data view** (ERD, data dictionary) and the **control/behaviour view** (state transition diagram).'''

ANS["ec3114-2025-11-17#2(a)"] = r'''**Steps**
1. Identify stakeholders.
2. Define the business goals and system scope.
3. Elicit requirements (interviews, surveys, observation, workshops, document analysis, prototyping).
4. Analyse, classify and document requirements; resolve conflicts.
5. Prioritise requirements.
6. Validate with stakeholders and obtain sign-off; then manage changes.

**Why accuracy early is crucial**
- Requirement errors are far **cheaper to fix early** than after coding or delivery.
- Ensures the **right system** is built and accepted by users.
- Gives **realistic estimates** of cost and schedule and prevents scope creep.
- Provides a firm **basis for design and testing** (acceptance criteria).'''

ANS["ec3114-2025-11-17#2(b)"] = r'''A **use case** describes a sequence of interactions between an **actor** and the system that achieves a goal of value to the actor (e.g. *Borrow Book*). It captures **functional behaviour** from the user's viewpoint, with a main flow and alternative/exception flows.

An **Entity Relationship Diagram (ERD)** models the **data** that must be stored: entities, their attributes and the relationships/cardinalities between them. It describes **structure**, not behaviour, and is used for database design.

| Use case | ERD |
|---|---|
| Functional/behavioural model | Data/structural model |
| Elements: actors, use cases, system boundary | Elements: entities, attributes, relationships |
| Answers "what can users do?" | Answers "what data is kept and how is it related?" |
| Basis for functions and test cases | Basis for database tables and keys |

**Scenario – library**
- Use case: *Member* → **Borrow Book**: member presents card, librarian scans book, system checks availability and records the loan.
- ERD for the same scenario: **Member** (memberId, name) 1 —— * **Loan** (loanDate, dueDate) * —— 1 **Book** (ISBN, title).
The use case tells us the *process*; the ERD tells us the *data* that the process reads and writes.'''

ANS["ec3114-2025-11-17#3"] = r'''**Class diagram – Library Management System**

```mermaid
classDiagram
  class Person {
    <<abstract>>
    #id: String
    #name: String
    #email: String
  }
  class Member {
    -joinDate: Date
    -maxLoans: int
    +borrow(c: BookCopy): Loan
    +returnBook(l: Loan)
    +viewLoans(): List~Loan~
  }
  class Librarian {
    -staffNo: String
    +addBook(b: Book)
    +issueBook(m: Member, c: BookCopy): Loan
    +receiveReturn(l: Loan)
  }
  class StudentMember
  class StaffMember
  class Book {
    -isbn: String
    -title: String
    -author: String
    -publisher: String
    +getAvailableCopies(): int
  }
  class BookCopy {
    -copyId: String
    -status: String
    +isAvailable(): boolean
  }
  class Loan {
    -loanId: String
    -issueDate: Date
    -dueDate: Date
    -returnDate: Date
    +isOverdue(): boolean
    +calculateFine(): double
  }
  class Fine {
    -amount: double
    -paid: boolean
    +pay()
  }
  Person <|-- Member
  Person <|-- Librarian
  Member <|-- StudentMember
  Member <|-- StaffMember
  Book "1" *-- "1..*" BookCopy : has copies
  Member "1" -- "0..*" Loan : borrows
  BookCopy "1" -- "0..*" Loan : loaned in
  Librarian "1" -- "*" Loan : processes
  Loan "1" -- "0..1" Fine : may incur
```

**Design choices**
- **Book vs BookCopy:** a title can have several physical copies; loans are made on copies, so availability is tracked per copy (composition – copies do not exist without their book record).
- **Loan** is the transaction class for borrowing and returning; `returnDate` is empty until the book is returned; `isOverdue()` and `calculateFine()` support late returns.
- **Generalisation:** Member and Librarian share personal data via `Person`; StudentMember and StaffMember can have different `maxLoans`.
- **Fine** is optional (0..1) and created only for overdue loans.

**Assumptions:** each loan covers one copy; members must be registered; fines are per loan; reservations are out of scope.'''

ANS["ec3114-2025-11-17#4"] = r'''**Activity diagram – online shopping on an e-commerce platform**

```mermaid
flowchart TB
  S((●)) --> A1[Search for products]
  A1 --> D0{Product found?}
  D0 -- no --> A1
  D0 -- yes --> A2[View product details]
  A2 --> A3[Add item to cart]
  A3 --> D1{Continue shopping?}
  D1 -- yes --> A1
  D1 -- no --> A4[View cart & proceed to checkout]
  A4 --> D2{Logged in?}
  D2 -- no --> A5[Log in / guest checkout] --> A6
  D2 -- yes --> A6[Enter shipping details]
  A6 --> A7[Select payment method]
  A7 --> A8[Process payment]
  A8 --> D3{Payment approved?}
  D3 -- no --> D4{Retry?}
  D4 -- yes --> A7
  D4 -- no --> X((◉ abandoned))
  D3 -- yes --> F[[fork]]
  F --> A9[Update inventory]
  F --> A10[Send order confirmation email]
  A9 --> J[[join]]
  A10 --> J
  J --> A11[Display order confirmation page] --> E((◉))
```

**Notation:** start/end nodes, actions, decisions with guard labels, loops for search and payment retries, fork/join for parallel actions.

**How it helps analyse and improve user experience**
1. **Shows the number of steps to purchase** – long checkout paths can be shortened (e.g. one-page checkout, guest checkout).
2. **Identifies drop-off points** – decisions such as *product found?* and *payment approved?* show where users may abandon; better search, filters and payment options can be added.
3. **Clarifies error handling** – the retry loop shows the user experience after a failed payment.
4. **Exposes parallel processing** – inventory update and confirmation run concurrently to speed up the response.
5. **Supports testing and analytics** – each path becomes a test case and a funnel step for measuring conversion.'''
