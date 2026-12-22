# Model answers for EC3122 (Web Programming / Multimedia).
# AI-generated study answers; not official marking schemes.
ANS = {}
STATUS = {}

# ---------- Jan 2023 ----------
ANS["ec3122-2023-01-03#1(a)"] = r'''1. Text
2. Images / graphics
3. Audio (sound)
4. Video
*(also Animation)*'''

ANS["ec3122-2023-01-03#1(b)"] = r'''**HTTPS (HyperText Transfer Protocol Secure)** is the secure version of HTTP in which communication between the browser and the web server is **encrypted using TLS/SSL**. It protects data confidentiality and integrity and authenticates the website through a digital certificate. It uses port 443 by default.'''

ANS["ec3122-2023-01-03#1(c)"] = r'''- **Entertainment websites** use video streaming (films, trailers, music videos), audio (music streaming, podcasts), animation and interactive games to engage visitors, plus rich graphics for promotion of events and artists.
- **Fine-arts websites** use high-resolution images and virtual galleries to display artworks, 360° virtual tours of museums, zoomable images, audio guides and video documentaries about artists; animation and interactive timelines present art history.
- Multimedia allows interactive experiences (e.g. online exhibitions, ticket booking with seat maps), which attract and retain users, and lets artists and entertainers reach a global audience.'''

ANS["ec3122-2023-01-03#1(d)"] = r'''1. **Improves user engagement and attention** – images, video, audio and animation make websites more attractive and interesting than text alone, so visitors stay longer.
2. **Better communication and understanding** – complex information (e.g. how a product works) is explained more clearly with video, diagrams and animation; it suits different learning styles.
3. **Interactivity** – users can control and interact with content (games, quizzes, 360° views, clickable demos), giving a richer experience.
4. **Effective marketing and branding** – promotional videos, product galleries and animated banners strengthen brand image and increase sales/conversion.

*(Other advantages: accessibility through captions/audio alternatives, reaching global audiences.)*'''

ANS["ec3122-2023-01-03#1(e)"] = r'''**Universal design** means designing websites so they can be used by **all people, to the greatest extent possible, regardless of ability, age, device or situation**, without needing special adaptation.

For web developers this means:
- Following accessibility standards such as **WCAG** (perceivable, operable, understandable, robust).
- Providing **text alternatives** (alt text, captions, transcripts) for images, audio and video.
- Supporting **keyboard navigation** and screen readers with semantic HTML.
- Using sufficient **colour contrast**, resizable text and clear, consistent layouts.
- Building **responsive designs** that work on any screen size and browser.
Universal design benefits everyone, not only users with disabilities.'''

ANS["ec3122-2023-01-03#2(a)"] = r'''Five common web design mistakes (several from Jakob Nielsen's lists):

1. Poor or missing **search** function.
2. **Bad navigation** – users cannot tell where they are or how to find information.
3. **Cluttered pages / too much text** – difficult to scan; important content hidden.
4. **Slow loading** pages caused by large images or unnecessary multimedia.
5. **Non-standard links** – links that do not look clickable or do not change colour when visited; opening new windows unexpectedly.

*(Also: not responsive on mobile, poor colour contrast, outdated content, pop-ups.)*'''

ANS["ec3122-2023-01-03#2(b)"] = r'''1. Web pages written in **HTML** are stored on **web servers** and each has a unique address (**URL**).
2. The user types a URL or clicks a **hyperlink** in a **web browser** (client).
3. The browser uses **DNS** to translate the domain name into the server's IP address.
4. The browser sends an **HTTP/HTTPS request** to the web server over the Internet.
5. The server finds (or generates) the requested page and sends it back in an **HTTP response**.
6. The browser interprets the HTML, CSS and JavaScript and **displays the page**; hyperlinks connect pages into a global "web" of information.'''

ANS["ec3122-2023-01-03#2(c)"] = r'''Factors determined by the audience type:

1. **Content and language** – the vocabulary, tone and depth of information must match the audience's age, education and knowledge (e.g. simple language for children, technical detail for engineers).
2. **Visual design (layout, colours, fonts)** – a youth audience may like bold colours and animation; a corporate audience needs a clean, professional look; older users need larger fonts and high contrast.
3. **Navigation and usability** – novice users need simple, obvious navigation and guidance; expert users may want shortcuts and advanced search.
4. **Technology / devices and connection speed** – the audience's typical devices (mobile vs desktop), browsers and bandwidth determine page size, use of multimedia and responsive design.

*(Also: accessibility needs and cultural factors.)*'''

ANS["ec3122-2023-01-03#2(d)"] = r'''1. **Enter URL / click link** – the user requests a page, e.g. `https://www.example.com/index.html`.
2. **DNS lookup** – the browser resolves the domain name to an IP address (using cache or DNS servers).
3. **Connection** – the browser opens a TCP connection to the server (and a TLS handshake for HTTPS).
4. **HTTP request** – the browser sends a request such as `GET /index.html`.
5. **Server response** – the server returns a status code (e.g. 200 OK) and the HTML document.
6. **Parsing HTML** – the browser builds the **DOM** tree; it finds linked resources (CSS, JavaScript, images) and requests each of them.
7. **CSS and rendering** – CSS is parsed into the CSSOM; DOM + CSSOM form the render tree; the browser calculates **layout** and **paints** pixels on screen.
8. **JavaScript execution** – scripts run and may modify the page dynamically; the page becomes interactive.'''

ANS["ec3122-2023-01-03#3(a)"] = r'''Expected browser output:

Use the TH element to define table headers.

| **Firstname** | **Lastname** | **Age** |
|:---:|:---:|:---:|
| Jill | Smith | 50 |
| Eve | Jackson | 94 |

Notes for drawing: the paragraph appears first; the table spans the full page width (`width:100%`); header cells (`<th>`) are **bold and centred** by default; data cells are left-aligned; there are no visible borders unless a border style is set.'''

ANS["ec3122-2023-01-03#3(b)"] = r'''```html
<!DOCTYPE html>
<html>
<body>
  <h2>A Description List</h2>
  <dl>
    <dt>Mocha</dt>
    <dd>- Hot Drink (Large)</dd>
    <dt>Milo</dt>
    <dd>- Cold Drink (Medium)</dd>
  </dl>
</body>
</html>
```
`<dl>` defines the description list, `<dt>` the term and `<dd>` its description (indented by the browser).'''

ANS["ec3122-2023-01-03#3(c)"] = r'''```html
<!DOCTYPE html>
<html>
<head>
  <title>Ilam</title>
</head>
<body>
  <p>Ilam is a small hilly district in Province 1 that has pristine landscape of sloped tea gardens and lush green forests.</p>

  <p>The best seasons to travel are during Autumn and Spring.</p>

  <p>There are direct flights from Kathmandu to Biratnagar and Bhadrapur. It takes 5 hours of drive from Biratnagar while its much shorter from Bhadrapur.</p>
</body>
</html>
```'''

ANS["ec3122-2023-01-03#3(d)"] = r'''```html
<!-- i. colour blue -->
<p style="color:blue;">This is paragraph</p>

<!-- ii. text size 50 pixels -->
<p style="font-size:50px;">This is paragraph</p>

<!-- iii. centre align -->
<p style="text-align:center;">This is paragraph</p>

<!-- iv. open link in a new window -->
<a href="https://www.example.com" target="_blank">Visit site</a>

<!-- v. image 250 px wide, 400 px tall -->
<img src="image.jpg" width="250" height="400" alt="Image">
<!-- or style="width:250px; height:400px;" -->

<!-- vi. display smiley.gif -->
<img src="smiley.gif" alt="Smiley face">
```'''

ANS["ec3122-2023-01-03#4(a)"] = r'''**i.** `document.getElementById("demo").innerHTML = "Hello Malaysia and Nepal";`
Finds the HTML element whose `id` is `demo` and replaces its content with the text *Hello Malaysia and Nepal* – a common way to change page content dynamically through the DOM.

**ii.** `<script src="https://www.nilai.edu.my/js/myPage.js"></script>`
Loads an **external JavaScript file** using an **absolute (full) URL** from another web address; the browser downloads and runs `myPage.js`.

**iii.** `<script src="/js/myPage.js"></script>`
Loads an external JavaScript file using a **relative path** (from the root of the current website, in the `js` folder).

**iv.** `<button onclick="window.print()">Print this page</button>`
Creates a button labelled *Print this page*; when clicked, the `onclick` event calls `window.print()`, which opens the browser's print dialog for the current page.

**v.** `const cars = ["Kia", "Proton", "Perodua"];`
Declares a **constant array** named `cars` containing three strings. `const` means the variable cannot be reassigned (although array elements can still be changed); elements are accessed by index, e.g. `cars[0]` is "Kia".'''

ANS["ec3122-2023-01-03#4(b)(i)"] = r'''*The figure shows a form element; it is written in HTML and can be created with JavaScript.*

```html
<button id="btn" onclick="alert('Button pushed!')">Push Me</button>
```
or, creating it with JavaScript:
```html
<script>
  const btn = document.createElement("button");
  btn.textContent = "Push Me";
  btn.onclick = function () { alert("Button pushed!"); };
  document.body.appendChild(btn);
</script>
```'''

ANS["ec3122-2023-01-03#4(b)(ii)"] = r'''```html
<form>
  <label for="email">Email Address:</label><br>
  <input type="email" id="email" name="email">
</form>
```
or with JavaScript:
```html
<script>
  const label = document.createElement("label");
  label.textContent = "Email Address:";
  const input = document.createElement("input");
  input.type = "email";
  input.id = "email";
  document.body.append(label, document.createElement("br"), input);
</script>
```'''

ANS["ec3122-2023-01-03#4(b)(iii)"] = r'''```html
<form>
  <p>Things You liked:</p>
  <input type="checkbox" id="c1" name="liked" value="design">
  <label for="c1">Site design</label><br>
  <input type="checkbox" id="c2" name="liked" value="links">
  <label for="c2">Links</label><br>
  <input type="checkbox" id="c3" name="liked" value="ease" checked>
  <label for="c3">Ease of Use</label><br>
  <input type="checkbox" id="c4" name="liked" value="images">
  <label for="c4">Images</label><br>
  <input type="checkbox" id="c5" name="liked" value="source">
  <label for="c5">Source Code</label>
</form>
```
JavaScript alternative:
```html
<div id="likes"><p>Things You liked:</p></div>
<script>
  const items = ["Site design", "Links", "Ease of Use", "Images", "Source Code"];
  const box = document.getElementById("likes");
  items.forEach(function (text) {
    const cb = document.createElement("input");
    cb.type = "checkbox";
    cb.value = text;
    if (text === "Ease of Use") cb.checked = true;   // pre-ticked as in Figure 7
    const lbl = document.createElement("label");
    lbl.textContent = " " + text;
    box.append(cb, lbl, document.createElement("br"));
  });
</script>
```'''

ANS["ec3122-2023-01-03#4(c)"] = r'''*The question says "CSS", but the tasks are JavaScript; they are answered in JavaScript.*

```javascript
// i.
var carName = "Perodua";

// ii.
var x = 500;

// iii.
alert(10 / 2);          // shows 5

// iv.
function myFunction() {
  // statements
}

// v.
var d = new Date();
alert(d);               // shows current date and time
```'''

# ---------- May 2023 ----------
ANS["ec3122-2023-05-28#1(a)"] = r'''**Multimedia** is the combination of two or more media types – **text, images/graphics, audio, video and animation** – integrated and presented through a computer or digital device, usually with **interactivity** that lets the user control what is presented and when.'''

ANS["ec3122-2023-05-28#1(b)"] = r'''1. **Multiple media integration** – combines text, graphics, audio, video and animation in one application.
2. **Computer-controlled (digital)** – all media are digitally represented, stored and processed by computer.
3. **Interactivity** – users can control navigation and content (clicking, choosing, responding).
4. **Integrated and synchronised presentation** – media are coordinated in time (e.g. narration synchronised with animation).'''

ANS["ec3122-2023-05-28#1(c)"] = r'''**Creative industries**
- Film, animation and visual effects production; music production; game development.
- Advertising and digital marketing – video ads, interactive banners, social-media content.
- Graphic design, digital art, virtual/augmented reality experiences, virtual museum tours.

**Education**
- E-learning platforms and MOOCs with video lectures, animations and quizzes.
- Interactive simulations and virtual labs (e.g. chemistry experiments) that students can explore safely.
- Educational games and multimedia presentations that support different learning styles and distance learning.

**Industry (business and manufacturing)**
- Training and safety simulations (e.g. flight simulators, machine-operation training).
- Product demonstrations, virtual prototypes and 3D design (CAD) presentations.
- Corporate presentations, video conferencing, kiosks and interactive catalogues for marketing and customer support.'''

ANS["ec3122-2023-05-28#1(d)"] = r'''1. **Expensive hardware and software** – high-performance computers, cameras, audio equipment and licensed authoring/editing software (e.g. Adobe, 3D tools) are costly.
2. **Skilled, multidisciplinary team** – projects require designers, animators, video editors, sound engineers, programmers and content experts, whose combined salaries are high.
3. **Time-consuming production and content rights** – creating, editing and testing media (especially video, 3D animation) takes many hours; licensing music, images and footage, and paying actors/voice talent adds further cost.'''

ANS["ec3122-2023-05-28#2(a)"] = r'''An **HTML document** is a plain-text file (extension `.html` or `.htm`) written in **HyperText Markup Language** that defines the **structure and content of a web page**. It is made of **elements** marked by **tags** (e.g. `<p>…</p>`), which may have **attributes** (e.g. `href`, `src`).

Basic structure:
```html
<!DOCTYPE html>          <!-- declares HTML5 document type -->
<html>                   <!-- root element -->
  <head>                 <!-- metadata: title, links to CSS, scripts -->
    <title>My Page</title>
  </head>
  <body>                 <!-- visible content -->
    <h1>Heading</h1>
    <p>Paragraph</p>
  </body>
</html>
```
Browsers read the HTML document and render it; CSS styles its appearance and JavaScript adds behaviour. Hyperlinks connect HTML documents into the World Wide Web.'''

ANS["ec3122-2023-05-28#2(b)"] = r'''Browser independence means the website works and looks consistent in all major browsers (Chrome, Firefox, Safari, Edge) and devices.

1. **Follow web standards** – write valid HTML5/CSS3 according to W3C standards and validate the code; avoid browser-specific (proprietary) tags.
2. **Cross-browser testing** – test the site in different browsers, versions and operating systems, including mobile browsers.
3. **Use CSS resets/normalise and vendor prefixes where needed** – reduce default-style differences between browsers; use feature detection (e.g. Modernizr) and fallbacks for unsupported features.
4. **Responsive design and flexible layouts** – use relative units, flexible grids and media queries so pages adapt to different screen sizes and resolutions.

*(Also: avoid plug-ins such as Flash; use web-safe fonts or web fonts with fallbacks; progressive enhancement / graceful degradation.)*'''

ANS["ec3122-2023-05-28#2(c)"] = r'''- **Robust** – content should be written with standard, valid code so that it can be interpreted reliably by a wide variety of user agents (browsers, mobile devices and assistive technologies such as screen readers), now and in the future.
- **Accessible** – content should be usable by everyone, including people with disabilities: alternative text for images, captions for video, keyboard navigation, sufficient colour contrast, clear structure (WCAG guidelines).
- **Compatible** – content should display and function correctly across different browsers, operating systems, devices and screen sizes (cross-browser and responsive design).'''

ANS["ec3122-2023-05-28#2(d)"] = r'''1. **Information and research** – the web gives instant access to a huge amount of information: news, education resources, product reviews, health information, search engines and online encyclopaedias.
2. **Communication and social interaction** – people use email, social networks, messaging and video calls to keep in touch, share content and collaborate.

*(Other valid reasons: online shopping and banking, entertainment (streaming, games), online learning, work and business.)*'''

ANS["ec3122-2023-05-28#3(a)"] = r'''| Element | Description |
|---|---|
| `<!DOCTYPE html>` | Declaration telling the browser the document is HTML5 |
| `<html>` | Root element that contains the whole page |
| `<head>` | Contains meta-information about the page (not displayed) |
| `<title>` | Sets the page title shown in the browser tab/title bar ("Page Title") |
| `<body>` | Contains all the visible page content |
| `<h1>` | Defines a top-level (largest) heading – "My First Heading" |
| `<p>` | Defines a paragraph – "My first paragraph." |'''

ANS["ec3122-2023-05-28#3(b)"] = r'''```html
<!-- Width and height attributes -->
<img src="logo.png" width="200" height="100" alt="Logo">

<!-- Style attribute -->
<p style="color:red; font-size:20px;">Styled paragraph</p>

<!-- Quote attribute (attribute values in single or double quotes) -->
<p title='John "ShotGun" Nelson'>Hover to see the title</p>
<!-- the q/cite element for quotations -->
<q cite="https://www.who.int">Health is wealth.</q>

<!-- Src attribute -->
<img src="images/flower.jpg" alt="Flower">
```'''

ANS["ec3122-2023-05-28#3(c)"] = r'''```css
/* Unvisited link */
a:link {
  color: blue;
}

/* Visited link */
a:visited {
  color: purple;
}

/* Mouse hover link */
a:hover {
  color: red;
  text-decoration: underline;
}
```
(`a:hover` must come after `a:link` and `a:visited` to take effect.)'''

ANS["ec3122-2023-05-28#3(d)"] = r'''```css
p  { color: navy; }                        /* color */
body { font-family: Arial, sans-serif; }   /* font-family */
h1 { font-size: 32px; }                    /* font-size */
div { border: 2px solid black; }           /* border */
```'''

ANS["ec3122-2023-05-28#4(a)"] = r'''```javascript
// Single variable
var name;
let age;

// Multiple variables (in one statement)
let firstName, lastName, city;
// or
var a = 1, b = 2, c = 3;

// Initializing a variable (declare and assign a value)
let price = 25.50;
const country = "Nepal";
```'''

ANS["ec3122-2023-05-28#4(b)"] = r'''```html
<!DOCTYPE html>
<html>
<body>
  <form id="nameForm" onsubmit="return showName()">
    <label for="fname">First name:</label><br>
    <input type="text" id="fname" name="fname"><br>
    <label for="lname">Last name:</label><br>
    <input type="text" id="lname" name="lname"><br><br>
    <input type="submit" value="Submit">
  </form>

  <script>
    function showName() {
      var f = document.getElementById("fname").value;
      var l = document.getElementById("lname").value;
      if (f === "" || l === "") {
        alert("Please enter first and last name");
        return false;
      }
      alert("Hello " + f + " " + l);
      return false;   // prevent page reload for this demo
    }
  </script>
</body>
</html>
```'''

ANS["ec3122-2023-05-28#4(c)"] = r'''- **Vector graphics** are made of mathematical descriptions of shapes – points, lines, curves and fills. They can be **scaled to any size without losing quality**, files are usually small, and they are easy to edit. Used for logos, icons, illustrations, fonts. Formats: SVG, AI, EPS.
- **Bitmap (raster) graphics** are made of a grid of **pixels**, each with a colour value. They represent photographs and complex images realistically, but **lose quality (pixelate) when enlarged**, and files can be large. Formats: JPEG, PNG, GIF, BMP.'''

ANS["ec3122-2023-05-28#4(d)"] = r'''1. **Selection** – choosing the part of the audio waveform to work on (a region, a track or the whole file), e.g. highlighting a section of a recording to cut or apply an effect.
2. **Editing** – modifying the selected audio: cutting, copying, pasting, deleting, trimming silence, splitting and joining clips, rearranging sections.
3. **Processing** – applying effects and enhancements to the audio: normalisation, volume/gain change, fade in/out, equalisation, noise reduction, echo/reverb, pitch or tempo change.
4. **Output** – saving/exporting the finished audio in the required format and quality (e.g. MP3, WAV), choosing sample rate and bit rate, for use on the web, in a video or presentation.'''

# ---------- Sep 2023 ----------
ANS["ec3122-2023-09-29#1(a)"] = r'''**Commercial**
- Advertising and marketing: video ads, animated banners, interactive product catalogues and 360° product views on e-commerce sites.
- Business presentations, corporate training videos, video conferencing and interactive kiosks in shops and banks.

**Entertainment and fine art**
- Movies, music, animation, video games, streaming services and virtual-reality experiences.
- Digital art, virtual galleries and museum tours, interactive installations and multimedia performances.

**Mathematical and scientific research**
- Visualisation and simulation of complex data and phenomena (3D molecular models, weather and climate simulations, astronomy).
- Animated models of mathematical functions, virtual laboratories, medical imaging (MRI/CT 3D reconstruction) and presenting research results through interactive multimedia.'''

ANS["ec3122-2023-09-29#1(b)"] = r'''**Multimedia** is the integration of several forms of media – text, graphics/images, audio, video and animation – into one digital presentation or application, delivered by computer. A key concept is **interactivity**: the user can navigate, control and respond to the content (interactive multimedia), and the different media are synchronised to communicate information more effectively than any single medium.'''

ANS["ec3122-2023-09-29#1(c)"] = r'''1. **Better understanding and retention** – combining visuals, sound and text appeals to several senses and learning styles; complex ideas become easier to understand and remember.
2. **Increased engagement and interactivity** – users actively participate (clicking, exploring, playing), which keeps their interest and motivation higher than static text.
3. **Flexibility and wide reach** – multimedia content can be delivered on many devices, accessed anytime/anywhere, updated easily and reused; it also improves accessibility through captions, audio narration and visuals.'''

ANS["ec3122-2023-09-29#2(b)"] = r'''- **Before the WWW** (1969–1990), the Internet (ARPANET, then TCP/IP networks) was used mainly by researchers, the military and universities through text-based tools such as email, FTP, Telnet and Usenet, which required technical knowledge.
- **Invention of the WWW (1989–1991)** – Tim Berners-Lee at CERN created HTML, HTTP, URLs, the first web server and browser, allowing **hypertext documents linked across computers**.
- **Graphical browsers (Mosaic 1993, Netscape 1994)** made the Internet easy to use with point-and-click access to text and images, so ordinary people began using it.
- **Explosive growth and commercialisation** – the web turned the Internet into a mass medium: e-commerce, online banking, news, search engines, social media and cloud services.
- **Open standards** – W3C (founded 1994) kept the web open and interoperable, enabling global information sharing and collaboration.
The WWW is therefore the key development that transformed the Internet from a specialist network into the everyday global platform it is today.'''

ANS["ec3122-2023-09-29#2(d)"] = r'''Web standards are mainly made by:

- **W3C (World Wide Web Consortium)** – international community founded by Tim Berners-Lee in 1994; develops standards such as HTML/CSS specifications, XML, SVG, WCAG accessibility guidelines.
- **WHATWG (Web Hypertext Application Technology Working Group)** – formed by browser vendors (Apple, Mozilla, Opera, later Google/Microsoft); maintains the **HTML Living Standard** and DOM standard.
- **Ecma International (TC39)** – standardises **JavaScript (ECMAScript)**.
- **IETF (Internet Engineering Task Force)** – standardises protocols such as **HTTP, TLS, URIs**.

Standards are developed with input from browser vendors, companies, experts and the public, so that the web works consistently across browsers and devices.'''

ANS["ec3122-2023-09-29#3(a)"] = r'''Physical character style tags specify the **exact appearance** of text:

| Tag | Effect |
|---|---|
| `<b>` | **Bold** text |
| `<i>` | *Italic* text |
| `<u>` | Underlined text |
| `<tt>` | Teletype / monospaced (fixed-width) text *(obsolete in HTML5)* |
| `<s>` / `<strike>` | Strikethrough text |
| `<sub>` | Subscript (e.g. H<sub>2</sub>O) |
| `<sup>` | Superscript (e.g. x<sup>2</sup>) |
| `<big>` | Larger text *(obsolete in HTML5)* |
| `<small>` | Smaller text |

They differ from **logical** styles (`<strong>`, `<em>`, `<code>`), which describe the meaning of the text and leave the presentation to the browser.'''

ANS["ec3122-2023-09-29#3(b)"] = r'''```html
<!-- Title attribute: tooltip shown on hover -->
<p title="Nilai University">Hover over this text</p>

<!-- Alt attribute: alternative text for an image -->
<img src="campus.jpg" alt="Photo of the university campus">

<!-- href attribute: destination of a link -->
<a href="https://www.w3.org">Visit W3C</a>

<!-- src attribute: source file of an image/script/media -->
<img src="images/logo.png" alt="Logo">
```'''

ANS["ec3122-2023-09-29#3(c)"] = r'''**Inline style** – `style` attribute on the element:
```html
<p style="color:blue; font-size:18px;">Inline styled paragraph</p>
```

**Internal (embedded) style** – `<style>` block in the `<head>`:
```html
<!DOCTYPE html>
<html>
<head>
  <style>
    body { background-color: lightyellow; }
    h1   { color: green; }
  </style>
</head>
<body>
  <h1>Internal CSS</h1>
</body>
</html>
```

**External style** – separate `.css` file linked with `<link>`:
```html
<!-- index.html -->
<head>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <h1>External CSS</h1>
</body>
```
```css
/* styles.css */
h1 { color: navy; font-family: Arial, sans-serif; }
```'''

ANS["ec3122-2023-09-29#4(a)"] = r'''1. **String** – a sequence of characters written in single, double or back quotes.
   ```javascript
   let name = "Nepal";
   ```
2. **Number** – integers and decimals (one numeric type in JavaScript).
   ```javascript
   let age = 21;
   let price = 99.95;
   ```
3. **Boolean** – one of two values, `true` or `false`, used in conditions.
   ```javascript
   let isLoggedIn = true;
   ```
*(Other types: undefined, null, object/array, BigInt, Symbol.)*'''

ANS["ec3122-2023-09-29#4(b)(i)"] = r'''```html
<button onclick="showMessage()">Click me</button>
<p id="msg"></p>
<script>
  function showMessage() {
    document.getElementById("msg").innerHTML = "Button was clicked!";
  }
</script>
```
`onclick` runs the function when the user clicks the element.'''

ANS["ec3122-2023-09-29#4(b)(ii)"] = r'''```html
<h2 id="title" onmouseover="highlight(this)" onmouseout="normal(this)">
  Move the mouse over me
</h2>
<script>
  function highlight(el) { el.style.color = "red"; }
  function normal(el)    { el.style.color = "black"; }
</script>
```
`onmouseover` runs when the mouse pointer moves onto the element (here the heading turns red).'''

ANS["ec3122-2023-09-29#4(c)"] = r'''1. **Professional product images** – retouching, colour correction and background removal make products look attractive and consistent, increasing online sales.
2. **Stronger brand identity** – consistent colours, filters, logos and watermarks across all images build brand recognition and protect copyright.
3. **Effective marketing materials** – edited photos can be combined with text and graphics for banners, social-media posts, brochures and advertisements.
4. **Cost and time savings** – editing fixes lighting or composition problems without reshooting; images can be resized/optimised for different platforms quickly.
5. **Better website performance and engagement** – optimised (compressed, correctly sized) images load faster, and high-quality visuals attract and retain customers, improving conversion.'''

# ---------- Sep 2024 (June 2025 paper is a reworded repeat) ----------
ANS["ec3122-2024-09-19#1(a)"] = r'''**Multimedia** is the integration of multiple forms of media – text, images, audio, video and animation – presented and controlled by a computer, often interactively.'''

ANS["ec3122-2024-09-19#1(b)"] = r'''1. **Integration of multiple media** – a multimedia system combines at least two media types (e.g. text, graphics, audio, video, animation) into a single presentation or application.
2. **Digital (computer-controlled)** – all media are represented digitally so the computer can store, process, transmit and present them.
3. **Interactivity** – the user can control and navigate the content (choosing paths, clicking links, answering questions), rather than being a passive viewer.
4. **Synchronisation (integration in time)** – time-dependent media such as audio and video must be coordinated with other media (e.g. subtitles synchronised with speech, narration with animation).'''

ANS["ec3122-2024-09-19#1(c)"] = r'''Ways to enhance a traditional text-based presentation:

1. **Images and graphics** – replace long text with photos, diagrams, infographics and charts that summarise data visually.
2. **Video clips** – short demonstrations, interviews or case examples make abstract points concrete and add credibility.
3. **Audio** – narration, sound effects or background music add emphasis and help auditory learners; recorded narration supports self-paced viewing.
4. **Animation and transitions** – build complex diagrams step by step and show processes in motion; used sparingly they guide attention.
5. **Interactivity** – hyperlinks, embedded quizzes, polls and clickable navigation let the audience take part and explore.
6. **Consistent design** – keywords and bullet points instead of paragraphs, with a consistent template, colours and fonts, increasing readability.

Benefits: higher engagement and attention, better understanding and retention, support for different learning styles, and a more professional, memorable presentation.'''

ANS["ec3122-2024-09-19#1(d)"] = r'''1. **Start from the key message** – define the objective and include only media that directly support it.
2. **Use multimedia sparingly and consistently** – limit animations, transitions and sound effects; use a consistent corporate template, fonts and colours.
3. **Ensure quality and relevance** – use clear, high-resolution images and short, edited video clips that illustrate specific points.
4. **Keep slides simple** – one idea per slide, minimal text, sufficient white space; media should not overload the audience.
5. **Rehearse and test** – check timing, audio levels and equipment beforehand, and get feedback from a colleague to make sure the media help rather than distract.'''

ANS["ec3122-2024-09-19#2(a)"] = r'''The **World Wide Web (WWW)** is a system of interlinked **hypertext documents and resources** (web pages written in HTML) stored on web servers and accessed over the **Internet** using **web browsers**, with each resource identified by a **URL** and transferred using the **HTTP/HTTPS** protocol. It was invented by Tim Berners-Lee in 1989.'''

ANS["ec3122-2024-09-19#2(b)"] = r'''Four overall goals when creating web content:

1. **Robust** – use valid, standard code so content works reliably across user agents and assistive technologies.
2. **Accessible** – usable by everyone, including people with disabilities.
3. **Compatible (cross-browser / device independent)** – displays and functions correctly on different browsers, platforms and screen sizes.
4. **Usable / easy to navigate (and portable, maintainable)** – content is clear, well-organised and easy to find, and can be updated easily.'''

ANS["ec3122-2024-09-19#2(c)"] = r'''**Browser independence** – write valid, standards-compliant HTML/CSS; avoid proprietary features; use feature detection and fallbacks; responsive design so the site works on all browsers and devices.

**Target audience** – analyse users' age, knowledge, goals, language and devices; adapt content, tone, layout, colours and navigation to them (e.g. larger fonts for older users, mobile-first design for students).

**Usability** – clear and consistent navigation, logical information structure, readable typography, fast loading, visible search, feedback for user actions, minimal clicks to reach information (follow usability heuristics).

**Accessibility** – follow WCAG: alt text for images, captions/transcripts for media, keyboard operability, semantic headings and labels, sufficient colour contrast, resizable text, ARIA where needed.

**Testing** – test on multiple browsers and devices; validate code (W3C validator); run accessibility checks (screen readers, automated tools); usability testing with real users; performance testing; fix problems iteratively before and after launch.'''

ANS["ec3122-2024-09-19#2(d)"] = r'''Common web design mistakes identified by Jakob Nielsen (from his "Top 10 Mistakes in Web Design"):

1. **Bad search** – search engines that cannot handle typos, plurals or rank results usefully.
2. **PDF files for online reading** – forcing users to read content in PDF instead of web pages.
3. **Not changing the colour of visited links** – users lose track of where they have been.
4. **Non-scannable text** – long blocks of text without headings, bullet points or highlighted keywords.
5. **Fixed font size** – text that users cannot resize.

*(Others on Nielsen's list: page titles with low search-engine visibility, anything that looks like an advertisement, violating design conventions, opening new browser windows, not answering users' questions.)*'''

ANS["ec3122-2024-09-19#2(e)"] = r'''Four essential design considerations:

1. **Browser independence (compatibility)**
2. **Target audience**
3. **Usability (navigation and layout)**
4. **Accessibility**

*(Testing, performance/loading speed and consistency are also acceptable.)*'''

ANS["ec3122-2024-09-19#3(a)"] = r'''```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>My Study Notes</title>
</head>
<body>
  <h1>Introduction to Web Development</h1>

  <h2>What is HTML?</h2>
  <p>HTML (HyperText Markup Language) is the standard markup language used
     to structure content on the web. It uses elements such as headings,
     paragraphs, links and images to describe the content of a page.</p>
</body>
</html>
```
- `<!DOCTYPE html>` – HTML5 document.
- `<title>` in `<head>` – page title shown in the browser tab.
- `<h1>` and `<h2>` – two heading levels showing the structure.
- `<p>` – paragraph of text.'''

ANS["ec3122-2024-09-19#3(b)"] = r'''```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Nepal Travel Page</title>
</head>
<body>
  <h1>Visit Nepal</h1>

  <img src="images/everest.jpg" alt="Mount Everest" width="400" height="250">

  <p>
    <a href="https://www.welcomenepal.com" target="_blank">Visit the Nepal Tourism website</a>
  </p>

  <table border="1">
    <tr>
      <th>Top Destinations</th>
    </tr>
    <tr>
      <td>Kathmandu</td>
    </tr>
    <tr>
      <td>Pokhara</td>
    </tr>
  </table>
</body>
</html>
```
- **Image**: `<img>` with `src` and `alt`.
- **Title**: `<title>` (and an `<h1>` heading).
- **Hyperlink**: `<a href="…">`.
- **Table**: three rows, one column – the first row is a header row using `<th>`.'''

ANS["ec3122-2024-09-19#4(a)"] = r'''```html
<!DOCTYPE html>
<html>
<body>
  <label for="colorInput">Enter a colour name or hex code:</label>
  <input type="text" id="colorInput" placeholder="red or #FF0000">
  <button onclick="changeBackground()">Change colour</button>

  <script>
    function changeBackground() {
      var colour = document.getElementById("colorInput").value.trim();
      if (colour === "") {
        alert("Please enter a colour.");
        return;
      }
      // Check that the browser recognises the colour
      var test = new Option().style;
      test.color = colour;
      if (test.color === "") {
        alert("Invalid colour: " + colour);
        return;
      }
      document.body.style.backgroundColor = colour;
    }
  </script>
</body>
</html>
```
The function reads the user's input, validates it, and sets `document.body.style.backgroundColor`, which accepts both colour names (e.g. `red`) and hex codes (e.g. `#FF0000`).'''

ANS["ec3122-2024-09-19#4(b)"] = r'''```html
<!DOCTYPE html>
<html>
<body>
  <button onclick="showFullName()">Enter your name</button>

  <script>
    function showFullName() {
      var firstName = prompt("Please enter your first name:");
      var lastName  = prompt("Please enter your last name:");

      // Handle cancel or empty input
      if (!firstName || !lastName) {
        alert("Both first and last names are required.");
        return;
      }

      var fullName = (firstName.trim() + " " + lastName.trim()).toUpperCase();
      alert("Your full name is: " + fullName);
    }
  </script>
</body>
</html>
```
Explanation:
- `prompt()` displays a dialog box with an input field and returns the text entered (or `null` if cancelled).
- The two names are joined with a space (string concatenation).
- `toUpperCase()` converts the full name to capital letters.
- `alert()` displays the result in a dialog box, e.g. **"Your full name is: RAM SHARMA"**.'''

ANS["ec3122-2024-09-19#4(c)"] = r'''1. **Inline CSS** – `style` attribute on an element: `<p style="color:red;">`.
2. **Internal (embedded) CSS** – `<style>` element inside `<head>`.
3. **External CSS** – separate `.css` file linked with `<link rel="stylesheet" href="style.css">` in `<head>`.'''

ALIAS = {
  "ec3122-2023-09-29#2(a)": "ec3122-2023-01-03#2(d)",
  "ec3122-2023-09-29#2(c)": "ec3122-2023-01-03#2(b)",
  "ec3122-2024-09-19#2(a)": "ec3122-2024-09-19#2(a)",
}
del ALIAS["ec3122-2024-09-19#2(a)"]
for q in ["1(a)","1(b)","1(c)","1(d)","2(a)","2(b)","2(c)","2(d)","2(e)","3(a)","3(b)","4(a)","4(b)","4(c)"]:
    ALIAS[f"ec3122-2025-06-03#{q}"] = f"ec3122-2024-09-19#{q}"

# ---------- Nov 2025 ----------
ANS["ec3122-2025-11-21#1(a)"] = r'''**i. Animation** – a sequence of images or frames displayed rapidly to create the illusion of movement; used to explain processes, attract attention and entertain (e.g. animated GIFs, CSS/2D/3D animation).

**ii. Audio** – sound elements such as speech, music and sound effects, stored digitally (MP3, WAV); used for narration, background music and feedback.

**iii. Images** – still pictures such as photographs, drawings and graphics, in bitmap (JPEG, PNG) or vector (SVG) format; convey information visually and make content attractive.

**iv. Text** – written words, characters and symbols – the most basic multimedia element; used for titles, menus, content and labels; formatted with fonts, sizes and styles.

**v. Video** – recorded or generated moving pictures with sound (MP4, WebM); used for demonstrations, tutorials, advertisements and entertainment.'''

ANS["ec3122-2025-11-21#1(b)"] = r'''**i. Hyperlink** – a clickable link (text or image) in a web page that takes the user to another page, file, section or website; created in HTML with `<a href="URL">`.

**ii. Client** – the user's device and software (e.g. a web browser) that sends requests for web resources to a server and displays the responses to the user.

**iii. Server** – a computer/software (web server such as Apache or Nginx) that stores websites and applications, receives client requests (HTTP) and sends back the requested pages, data or files.'''

ANS["ec3122-2025-11-21#1(c)"] = r'''1. **Static (fixed) website design** – pages have a fixed width and fixed content written in HTML/CSS; every visitor sees the same content. Simple and fast but not flexible on different screens, and updates require editing the code.
2. **Dynamic website design** – content is generated at request time from a database using server-side languages (PHP, Node.js, etc.) or a CMS; it changes according to user, time or input (e.g. online shops, news sites).
3. **Responsive website design** – uses fluid grids, flexible images and CSS media queries so the layout automatically adapts to any screen size (desktop, tablet, mobile) with a single code base.

*(Also: **adaptive design** – several fixed layouts chosen according to the detected device; **liquid/fluid design** – widths in percentages that stretch with the browser window.)*'''

ANS["ec3122-2025-11-21#2(a)"] = r'''**i. `<head>`** – contains metadata about the document that is not displayed as page content: the `<title>`, character set (`<meta charset>`), viewport settings, links to CSS files, scripts and SEO meta tags. *(Note: `<header>`, a different element, holds introductory content of a page or section.)*

**ii. `<footer>`** – a semantic element that defines the footer of a page or section, usually containing copyright information, contact details, author information and related links.'''

ANS["ec3122-2025-11-21#2(b)"] = r'''```html
<!DOCTYPE html>
<html>
<head>
  <title>Ordering Table</title>
  <style>
    table, th, td { border: 1px solid black; border-collapse: collapse; }
    th, td { padding: 6px 12px; }
  </style>
</head>
<body>
  <table>
    <caption>Table 1: Ordering Table</caption>
    <tr>
      <th>Order Num.</th>
      <th>Item</th>
      <th>Amount</th>
    </tr>
    <tr>
      <td>001</td>
      <td>Smartphone</td>
      <td>35</td>
    </tr>
    <tr>
      <td>002</td>
      <td>Laptop</td>
      <td>22</td>
    </tr>
    <tr>
      <td>004</td>
      <td>Tablet</td>
      <td>1</td>
    </tr>
  </table>
</body>
</html>
```'''

ANS["ec3122-2025-11-21#2(c)"] = r'''```html
<h2>Café Menu</h2>
<dl>
  <dt>11 – Cappuccino</dt>
  <dd>Hot espresso with steamed milk foam</dd>

  <dt>32 – Chicken Sandwich</dt>
  <dd>Grilled chicken with lettuce and mayo on toasted bread</dd>

  <dt>74 – Blueberry Muffin</dt>
  <dd>Freshly baked muffin with blueberries</dd>
</dl>
```
`<dl>` is the description list, `<dt>` holds the menu number and name (the term), and `<dd>` holds the description.'''

ANS["ec3122-2025-11-21#3(a)"] = r'''1. **String** – text enclosed in quotes.
   ```javascript
   let city = "Kathmandu";
   ```
2. **Number** – integer or floating-point values.
   ```javascript
   let marks = 85;
   let gpa = 3.75;
   ```
3. **Boolean** – logical value `true` or `false`.
   ```javascript
   let passed = marks >= 50;   // true
   ```
*(Other types: undefined, null, object/array, BigInt, Symbol.)*'''

ANS["ec3122-2025-11-21#3(b)"] = r'''```javascript
if (marks >= 90) {
  grade = "A+";
} else if (marks >= 80) {
  grade = "A";
} else if (marks >= 70) {
  grade = "B";
} else if (marks >= 60) {
  grade = "C";
} else if (marks >= 50) {
  grade = "D";
} else {
  grade = "Fail";
}
```
Each `case` becomes an `else if` condition in the same order, and `default` becomes the final `else`.'''
STATUS["ec3122-2025-11-21#3(b)"] = "ai-generated-self-checked"

ANS["ec3122-2025-11-21#3(c)"] = r'''The outer loop picks each place; the inner loop pairs it with every place after it. Output (6 lines):

```
Kathmandu and Pokhara
Kathmandu and Lumbini
Kathmandu and Chitwan
Pokhara and Lumbini
Pokhara and Chitwan
Lumbini and Chitwan
```'''
STATUS["ec3122-2025-11-21#3(c)"] = "ai-generated-self-checked"

ANS["ec3122-2025-11-21#3(d)"] = r'''The loop body runs first, then checks `i < 6`. Values of `i` printed: **0, 1, 2, 3, 4, 5**

```
Current value of i: 0
Current value of i: 1
Current value of i: 2
Current value of i: 3
Current value of i: 4
Current value of i: 5
```
After printing 5, `i` becomes 6 and the condition `6 < 6` is false, so the loop stops.'''
STATUS["ec3122-2025-11-21#3(d)"] = "ai-generated-self-checked"

ANS["ec3122-2025-11-21#4(a)"] = r'''**i. Class selector** – selects all elements with a given `class` attribute; written with a dot. Can be reused on many elements.
```css
.highlight { background-color: yellow; }   /* <p class="highlight"> */
```

**ii. Element (type) selector** – selects all elements of a given HTML tag name.
```css
p { color: navy; }                          /* every <p> */
```

**iii. ID selector** – selects the single element with a specific `id`; written with `#`. An id must be unique in a page.
```css
#header { font-size: 24px; }               /* <div id="header"> */
```'''

ANS["ec3122-2025-11-21#4(b)"] = r'''**i. Inline CSS**
```html
<body style="background-color: blue;">
  <h1 style="color: green;">Welcome</h1>
  <p style="color: red;">This text is red.</p>
</body>
```

**ii. Internal CSS**
```html
<!DOCTYPE html>
<html>
<head>
  <style>
    body { background-color: blue; color: red; }
    h1   { color: green; }
  </style>
</head>
<body>
  <h1>Welcome</h1>
  <p>This text is red.</p>
</body>
</html>
```

**iii. External CSS**
```html
<!-- index.html -->
<!DOCTYPE html>
<html>
<head>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <h1>Welcome</h1>
  <p>This text is red.</p>
</body>
</html>
```
```css
/* style.css */
body { background-color: blue; color: red; }
h1   { color: green; }
```'''

ANS["ec3122-2025-11-21#4(c)"] = r'''An **orange 100 × 100 px square** (`.box`) **moves horizontally to the right by 200 px over 2 seconds**, then, because of `alternate`, **moves back to its starting position over the next 2 seconds**. Because of `infinite`, this back-and-forth sliding **repeats forever**.

(Note: the CSS needs an element such as `<div class="box"></div>` in the page for the animation to be visible.)'''

# ---------- Feb 2026 ----------
ANS["ec3122-2026-02-13#1(a)"] = r'''**i. Web pages** – documents written in HTML (with CSS and JavaScript) that are stored on web servers, identified by a URL and displayed in a browser; they can contain text, images, multimedia and links.

**ii. Web browsers** – client software (e.g. Chrome, Firefox, Edge, Safari) that requests web pages from servers using HTTP/HTTPS, interprets HTML/CSS/JavaScript and displays the pages to users.

**iii. Hyperlinks** – clickable elements (text or images) created with `<a href>` that connect one web resource to another, allowing navigation between pages and sites – the basis of the "web".'''

ANS["ec3122-2026-02-13#1(c)"] = r'''**i. Transitional document** – an HTML 4.01/XHTML 1.0 document type (DTD) that **allows deprecated, presentational elements and attributes** such as `<font>`, `<center>`, `align` and `bgcolor`. It was intended to ease the transition from old HTML to standards-based HTML with CSS.
```html
<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN"
 "http://www.w3.org/TR/html4/loose.dtd">
```

**ii. Strict document** – a DTD that **does not allow deprecated presentational elements/attributes or frames**; structure is in HTML and all presentation must be done with CSS. It enforces cleaner, standards-compliant code.
```html
<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01//EN"
 "http://www.w3.org/TR/html4/strict.dtd">
```'''

ANS["ec3122-2026-02-13#1(d)"] = r'''**i. Syntax differences**
- HTML4 needs a long DOCTYPE referencing a DTD; HTML5 uses simply `<!DOCTYPE html>`.
- HTML5 introduces **semantic elements** (`<header>`, `<nav>`, `<article>`, `<section>`, `<footer>`), **multimedia elements** (`<audio>`, `<video>`, `<canvas>`) and new form input types (`email`, `date`, `range`); HTML4 relied on `<div>` and plug-ins (e.g. Flash).
- HTML5 simplifies the charset declaration (`<meta charset="UTF-8">`) and removes presentational tags such as `<font>` and `<center>`.

**ii. Browser support**
- HTML4 is supported by old and new browsers, but multimedia needed third-party plug-ins.
- HTML5 is supported natively by all modern browsers (Chrome, Firefox, Safari, Edge) and mobile browsers; very old browsers (e.g. old Internet Explorer) lack support for some features and need polyfills.

**iii. Future-proofing**
- HTML4 is no longer developed – it is outdated and its plug-in-based features (Flash) are discontinued.
- HTML5 is a **living standard** (WHATWG) that keeps evolving, supports responsive/mobile design, offline storage, APIs (geolocation, local storage, web workers) and accessibility, so it is the future-proof choice.'''

ANS["ec3122-2026-02-13#2(a)"] = r'''**i. `<article>`** – self-contained, independent content that makes sense on its own and could be distributed separately, e.g. a blog post, news article or forum post.

**ii. `<aside>`** – content indirectly related to the main content, usually displayed as a sidebar, e.g. related links, advertisements, author bio or glossary.

**iii. `<footer>`** – footer of a page or section, typically containing copyright, contact information, author and related links.

**iv. `<header>`** – introductory content or navigational aids for a page or section, typically containing a logo, heading, title or search bar.

**v. `<nav>`** – a section containing major navigation links, such as the main menu or table of contents.'''

ANS["ec3122-2026-02-13#2(b)"] = r'''A description list is suitable for items with descriptions; class and name are bolded:

```html
<!DOCTYPE html>
<html>
<head>
  <title>Phone Store</title>
</head>
<body>
  <h1>Phone Store Items</h1>
  <dl>
    <dt><b>Phone</b> – <b>iPhone 15</b></dt>
    <dd>Apple smartphone with A16 Bionic chip, dual-camera system, and 5G support.</dd>

    <dt><b>Phone</b> – <b>Samsung Galaxy S24</b></dt>
    <dd>Samsung flagship phone with high-performance processor, AMOLED display, and 5G.</dd>

    <dt><b>Accessory</b> – <b>USB-C Charger</b></dt>
    <dd>Fast-charging USB-C wall adapter compatible with most smartphones.</dd>

    <dt><b>Accessory</b> – <b>Wireless Earbuds</b></dt>
    <dd>Bluetooth earbuds with charging case and noise reduction for calls.</dd>
  </dl>
</body>
</html>
```
*(An unordered list `<ul>` with `<b>` for class and name is also acceptable.)*'''

ANS["ec3122-2026-02-13#2(c)"] = r'''```html
<!DOCTYPE html>
<html>
<head>
  <title>People and Their Cities</title>
  <style>
    table, th, td { border: 1px solid black; border-collapse: collapse; padding: 6px; }
  </style>
</head>
<body>
  <table>
    <tr>
      <th><i>Name</i></th>
      <th><i>City</i></th>
      <th><i>Country</i></th>
    </tr>
    <tr>
      <td>Kumori</td>
      <td>Tokyo City</td>
      <td>Japan</td>
    </tr>
    <tr>
      <td>Paul</td>
      <td>Manchester City</td>
      <td>England</td>
    </tr>
    <tr>
      <td>Abuela</td>
      <td>Mexico City</td>
      <td>Mexico</td>
    </tr>
  </table>
</body>
</html>
```
The page title is set with `<title>`, and each table header is italicised with `<i>` (or CSS `th { font-style: italic; }`).'''

ANS["ec3122-2026-02-13#3(b)"] = r'''Main reasons to use CSS:

1. **Separation of content and presentation** – HTML handles structure, CSS handles appearance, making code cleaner and easier to maintain.
2. **Consistency and reusability** – one external stylesheet can style every page, giving a consistent look; changing one file updates the whole site.
3. **Faster loading and less code** – styles are written once and cached by the browser, reducing page size.
4. **Responsive and flexible design** – media queries, flexbox and grid let layouts adapt to any device; also supports accessibility and print styles.'''

ANS["ec3122-2026-02-13#3(c)"] = r'''**i. Inline CSS**
```html
<body style="background-color: lightgray; font-family: Arial, sans-serif; color: darkred;">
  <h1 style="font-family: Arial, sans-serif; color: darkred;">Welcome</h1>
  <p style="font-family: Arial, sans-serif; color: darkred;">Styled with inline CSS.</p>
</body>
```

**ii. Internal CSS**
```html
<!DOCTYPE html>
<html>
<head>
  <style>
    body {
      background-color: lightgray;
      font-family: Arial, sans-serif;
      color: darkred;
    }
  </style>
</head>
<body>
  <h1>Welcome</h1>
  <p>Styled with internal CSS.</p>
</body>
</html>
```

**iii. External CSS**
```html
<!-- index.html -->
<!DOCTYPE html>
<html>
<head>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <h1>Welcome</h1>
  <p>Styled with external CSS.</p>
</body>
</html>
```
```css
/* styles.css */
body {
  background-color: lightgray;
  font-family: Arial, sans-serif;
  color: darkred;
}
```'''

ANS["ec3122-2026-02-13#4(a)"] = r'''*The given function already uses `if…else` to compute the group; the `switch (group)` part is rewritten as `if…else`:*

```javascript
function determineHouseColorByNumber(houseNumber) {
  if (houseNumber <= 0) {
    console.log("Invalid house number.");
    return;
  }

  let group;
  if (houseNumber <= 20) group = 1;
  else if (houseNumber <= 40) group = 2;
  else if (houseNumber <= 60) group = 3;
  else if (houseNumber <= 80) group = 4;
  else if (houseNumber <= 100) group = 5;
  else group = 6;

  if (group === 1) {
    console.log("House color: Red (1–20).");
  } else if (group === 2) {
    console.log("House color: Blue (21–40).");
  } else if (group === 3) {
    console.log("House color: Green (41–60).");
  } else if (group === 4) {
    console.log("House color: Yellow (61–80).");
  } else if (group === 5) {
    console.log("House color: Purple (81–100).");
  } else if (group === 6) {
    console.log("House color: Black (101+).");
  } else {
    console.log("Invalid house number.");
  }
}
```
Each `case n:` becomes `group === n` (strict equality, as `switch` uses), and `default` becomes the final `else`.'''
STATUS["ec3122-2026-02-13#4(a)"] = "ai-generated-self-checked"

ANS["ec3122-2026-02-13#4(b)"] = r'''The code is a **nested do…while** loop that prints every unique pair of dishes – each dish is paired with every dish after it (6 items → 6×5/2 = **15 lines**):

```
Momo and Dal Bhat
Momo and Sel Roti
Momo and Gundruk
Momo and Thukpa
Momo and Chatamari
Dal Bhat and Sel Roti
Dal Bhat and Gundruk
Dal Bhat and Thukpa
Dal Bhat and Chatamari
Sel Roti and Gundruk
Sel Roti and Thukpa
Sel Roti and Chatamari
Gundruk and Thukpa
Gundruk and Chatamari
Thukpa and Chatamari
```
Interpretation: `i` runs from 0 to 4 (the outer loop stops when `i < length − 1` is false); for each `i`, `j` starts at `i + 1` and runs to the last index, so no dish is paired with itself and no pair is repeated.'''
STATUS["ec3122-2026-02-13#4(b)"] = "ai-generated-self-checked"

ANS["ec3122-2026-02-13#4(c)"] = r'''```html
<!DOCTYPE html>
<html>
<body>
  <input type="number" id="num1" placeholder="First number">
  <input type="number" id="num2" placeholder="Second number">
  <button onclick="multiplyNumbers()">Multiply</button>
  <p id="result"></p>

  <script>
    function multiplyNumbers() {
      var a = parseFloat(document.getElementById("num1").value);
      var b = parseFloat(document.getElementById("num2").value);
      if (isNaN(a) || isNaN(b)) {
        document.getElementById("result").innerHTML = "Please enter two valid numbers.";
        return;
      }
      var product = a * b;
      document.getElementById("result").innerHTML = a + " × " + b + " = " + product;
    }
  </script>
</body>
</html>
```
*(Using `prompt()` to read the two numbers and `alert()` to display the product is also acceptable.)*'''

ANS["ec3122-2026-02-13#4(d)"] = r'''```html
<!DOCTYPE html>
<html>
<head>
  <title>Hello Example</title>
</head>
<body>
  <button onclick="showMessage()">View</button>
  <p id="output"></p>

  <script>
    function showMessage() {
      document.getElementById("output").innerHTML = "Hello, World!";
      // or: alert("Hello, World!");
    }
  </script>
</body>
</html>
```'''

ALIAS["ec3122-2026-02-13#1(b)"] = "ec3122-2025-11-21#1(c)"
ALIAS["ec3122-2026-02-13#3(a)"] = "ec3122-2025-11-21#4(a)"
