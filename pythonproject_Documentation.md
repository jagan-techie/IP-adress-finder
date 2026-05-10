### 📄 d:\PROJECTS\pythonproject\maths.r
*Saved at: 12/24/2025, 9:04:16 AM*

**[ADDED]**
```
1     library(dplyr)
2     library(ggplot2)
3     library(lubridate)
4     # Replace with your CSV paths
5     aq <- read.csv("air_quality.csv") # date, pm25, pm10, no2, so2, o3
6     health <- read.csv("health_counts.csv") # date, respiratory_count
7     weather <- read.csv("weather.csv") # date, temp, rh
8     df <- aq %>%
9     inner_join(health, by = "date") %>%
10    inner_join(weather, by = "date") %>%
11    mutate(date = ymd(date),
12    dow = wday(date, label = TRUE),
13    month = month(date, label = TRUE))
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:44:37 AM*

**[REMOVED]**
```
(from line ~53)
  width: 95%;

```
**[ADDED]**
```
53      width: 95.2%;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:44:24 AM*

**[REMOVED]**
```
(from line ~53)
  width: 100%;

```
**[ADDED]**
```
53      width: 95%;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:44:21 AM*

**[REMOVED]**
```
(from line ~53)
width: 100%;

```
**[ADDED]**
```
53      width: 100%;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:44:16 AM*

**[REMOVED]**
```
(from line ~53)


```
**[ADDED]**
```
53    width: 100%;
54      margin-top: 10px;
55      padding: 10px;
56      font-family: "Iceland", sans-serif;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:44:09 AM*

**[REMOVED]**
```
(from line ~53)
  

```
**[ADDED]**
```
53    
```
**[REMOVED]**
```
(from line ~56)
input, button {

```
**[ADDED]**
```
56    button {
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:44:00 AM*

**[REMOVED]**
```
(from line ~52)
input

```
**[ADDED]**
```
52    input {
53      
54    }
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:43:58 AM*

**[REMOVED]**
```
(from line ~52)
inou

```
**[ADDED]**
```
52    input
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:43:56 AM*

**[ADDED]**
```
52    inou
53    
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:43:13 AM*

**[REMOVED]**
```
(from line ~40)
  background: rgba(0, 0, 0, 0.02);

```
**[ADDED]**
```
40      background: transparent;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:42:53 AM*

**[REMOVED]**
```
(from line ~40)
  background: rgba(0, 0, 0, 0.0);

```
**[ADDED]**
```
40      background: rgba(0, 0, 0, 0.02);
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:42:51 AM*

**[REMOVED]**
```
(from line ~40)
  background: rgba(0, 0, 0, 0.012);

```
**[ADDED]**
```
40      background: rgba(0, 0, 0, 0.0);
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:42:34 AM*

**[REMOVED]**
```
(from line ~40)
  background: rgba(0, 0, 0, 0.0);

```
**[ADDED]**
```
40      background: rgba(0, 0, 0, 0.012);
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:42:32 AM*

**[REMOVED]**
```
(from line ~40)
  background: rgba(0, 0, 0, 0.032);

```
**[ADDED]**
```
40      background: rgba(0, 0, 0, 0.0);
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:42:27 AM*

**[REMOVED]**
```
(from line ~40)
  background: rgba(0, 0, 0, 0.039);

```
**[ADDED]**
```
40      background: rgba(0, 0, 0, 0.032);
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:42:21 AM*

**[REMOVED]**
```
(from line ~40)
  background: #0000000a;

```
**[ADDED]**
```
40      background: rgba(0, 0, 0, 0.039);
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:41:56 AM*

**[REMOVED]**
```
(from line ~40)
  background: #00000023;

```
**[ADDED]**
```
40      background: #0000000a;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:41:38 AM*

**[REMOVED]**
```
(from line ~40)
  background: #0000004d;

```
**[ADDED]**
```
40      background: #00000023;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:41:22 AM*

**[REMOVED]**
```
(from line ~40)
  background: #000000;

```
**[ADDED]**
```
40      background: #0000004d;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:41:18 AM*

**[REMOVED]**
```
(from line ~40)
  background: rgb(0, 0, 0);

```
**[ADDED]**
```
40      background: #000000;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:41:16 AM*

**[REMOVED]**
```
(from line ~40)
  background: oklab(0% 0 0);

```
**[ADDED]**
```
40      background: rgb(0, 0, 0);
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:41:14 AM*

**[REMOVED]**
```
(from line ~40)
  background: lch(0% 0 0);

```
**[ADDED]**
```
40      background: oklab(0% 0 0);
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:41:13 AM*

**[REMOVED]**
```
(from line ~40)
  background: lab(0% 0 0);

```
**[ADDED]**
```
40      background: lch(0% 0 0);
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:41:12 AM*

**[REMOVED]**
```
(from line ~40)
  background: hwb(0 0% 100%);

```
**[ADDED]**
```
40      background: lab(0% 0 0);
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:41:11 AM*

**[REMOVED]**
```
(from line ~40)
  background: hsl(0, 0%, 0%);

```
**[ADDED]**
```
40      background: hwb(0 0% 100%);
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:41:09 AM*

**[REMOVED]**
```
(from line ~40)
  background: #000000;

```
**[ADDED]**
```
40      background: hsl(0, 0%, 0%);
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:40:48 AM*

**[REMOVED]**
```
(from line ~40)
  background: #00000;

```
**[ADDED]**
```
40      background: #000000;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:40:44 AM*

**[REMOVED]**
```
(from line ~40)
  background: #0000;

```
**[ADDED]**
```
40      background: #00000;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:40:42 AM*

**[REMOVED]**
```
(from line ~40)
  background: #;

```
**[ADDED]**
```
40      background: #0000;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:40:27 AM*

**[REMOVED]**
```
(from line ~40)
  background: black;

```
**[ADDED]**
```
40      background: #;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:40:25 AM*

**[REMOVED]**
```
(from line ~40)
  background: ;

```
**[ADDED]**
```
40      background: black;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:40:19 AM*

**[REMOVED]**
```
(from line ~40)
  background: transparent;

```
**[ADDED]**
```
40      background: ;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:39:55 AM*

**[REMOVED]**
```
(from line ~40)
  background: rgba(0, 0, 0, 0.65);

```
**[ADDED]**
```
40      background: transparent;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:39:12 AM*

**[REMOVED]**
```
(from line ~77)
  font-size: ;

```
**[ADDED]**
```
77      font-size: 1.2rem;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:39:07 AM*

**[REMOVED]**
```
(from line ~77)
  font

```
**[ADDED]**
```
77      font-size: ;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:39:04 AM*

**[REMOVED]**
```
(from line ~77)
  font-size: ;}
rem

```
**[ADDED]**
```
77      font
78    }
79    
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:39:02 AM*

**[REMOVED]**
```
(from line ~77)
  font
}


```
**[ADDED]**
```
77      font-size: ;}
78    rem
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:38:58 AM*

**[ADDED]**
```
77      font
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:38:05 AM*

**[REMOVED]**
```
(from line ~80)
  font-weight: ;

```
**[ADDED]**
```
80      font-weight: bold;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:38:04 AM*

**[REMOVED]**
```
(from line ~80)
  font

```
**[ADDED]**
```
80      font-weight: ;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:38:01 AM*

**[REMOVED]**
```
(from line ~80)
  fo

```
**[ADDED]**
```
80      font
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:37:59 AM*

**[REMOVED]**
```
(from line ~80)
  

```
**[ADDED]**
```
80      fo
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:37:56 AM*

**[REMOVED]**
```
(from line ~79)
.result 
```
**[ADDED]**
```
79    .result span {
80      
81    }
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:37:53 AM*

**[REMOVED]**
```
(from line ~79)
.result
```
**[ADDED]**
```
79    .result 
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:37:52 AM*

**[ADDED]**
```
79    .result
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:37:48 AM*

**[ADDED]**
```
78    
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/23/2025, 10:36:28 AM*

**[REMOVED]**
```
(from line ~30)
        <p><span>IP:</span> {{ result.ip }}</p>
        <p><span>Hostname:</span> {{ result.hostname }}</p>
        <p><span>Country:</span> {{ result.country }}</p>
        <p><span>City:</span> {{ result.city }}</p>
        <p><span>ISP:</span> {{ result.isp }}</p>
        <p><span class="label">Ping Response:</span> {{ result.ping }}</p>

```
**[ADDED]**
```
30            <p><span class="label">IP Address:</span> {{ result.ip }}</p>
31                <p><span class="label">Hostname:</span> {{ result.hostname }}</p>
32                <p><span class="label">Country:</span> {{ result.country }}</p>
33                <p><span class="label">Region:</span> {{ result.region }}</p>
34                <p><span class="label">City:</span> {{ result.city }}</p>
35                <p><span class="label">ISP / Organization:</span> {{ result.isp }}</p>
36                <p><span class="label">Ping Response:</span> {{ result.ping }}</p>
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/23/2025, 10:35:10 AM*

**[REMOVED]**
```
(from line ~35)
            <p><span class="label">Ping Response:</span> {{ result.ping }}</p>

```
**[ADDED]**
```
35            <p><span class="label">Ping Response:</span> {{ result.ping }}</p>
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/23/2025, 10:35:04 AM*

**[REMOVED]**
```
(from line ~35)
        <p><span class="label">ISP / Organization:</span> {{ result.isp }}</p>

```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/23/2025, 10:35:00 AM*

**[ADDED]**
```
35            <p><span class="label">ISP / Organization:</span> {{ result.isp }}</p>
36                <p><span class="label">Ping Response:</span> {{ result.ping }}</p>
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:31:22 AM*

**[REMOVED]**
```
(from line ~3)
html,
body {

```
**[ADDED]**
```
3     html, body {
```
**[REMOVED]**
```
(from line ~8)
}
body {

```
**[REMOVED]**
```
(from line ~9)
  /* padding: 30px; */
  /* background-color: black; */
  /* background-size: cover; */
  /* background-image: url("/static/hacker.webp");
    
    background-repeat: no-repeat;
    background-position: center; */

```
**[ADDED]**
```
11    /* MATRIX CANVAS */
```
**[REMOVED]**
```
(from line ~14)
  top: 0;
  left: 0;
  position: fixed;

```
**[REMOVED]**
```
(from line ~17)
  z-index: -1;
  pointer-events: none; /* SEND TO BACK */
  pointer-events: none; /* ALLOW CLICKS ON UI */
  filter: drop-shadow(0 0 8px #00ff00);

```
**[ADDED]**
```
17      z-index: 0;
18      pointer-events: none;
```
**[REMOVED]**
```
(from line ~21)
h2 {
  font-family: "Orbitron", sans-serif;
  text-transform: uppercase;
  color: #fff;
  display: flex;
  justify-self: center;

```
**[ADDED]**
```
21    /* OPTIONAL IMAGE OVERLAY */
22    .bg-image {
23      position: fixed;
24      inset: 0;
25      background: url("/static/hacker.webp") center / cover no-repeat;
26      opacity: 0.15;
27      z-index: 1;
28      pointer-events: none;
```
**[ADDED]**
```
31    /* UI CONTAINER */
```
**[REMOVED]**
```
(from line ~33)
  /* background: rgba(255, 255, 255, 0.271); */
  border: 1px solid white;

```
**[ADDED]**
```
33      position: relative;
34      z-index: 2;
```
**[REMOVED]**
```
(from line ~36)
  margin: auto;
  margin-top: 1.8rem;

```
**[ADDED]**
```
36      margin: 2rem auto;
```
**[REMOVED]**
```
(from line ~39)
  position: relative;
  z-index: ;
  /* box-shadow: 0 0 10px #aaa; */

```
**[ADDED]**
```
39      border: 1px solid #00ff88;
```
**[REMOVED]**
```
(from line ~41)
  backdrop-filter: blur(4px);

```
**[ADDED]**
```
41      backdrop-filter: blur(6px);
```
**[REMOVED]**
```
(from line ~45)
p {
  font-size: 1.2rem;

```
**[ADDED]**
```
45    h2 {
46      font-family: "Orbitron", sans-serif;
47      text-transform: uppercase;
48      color: white;
49      text-align: center;
```
**[REMOVED]**
```
(from line ~52)
.container,
h2,
p,
input,
button {
  position: relative;
  z-index: 2;
}

span {
  font-weight: bold;
}

input {
  font-family: "Iceland", sans-serif;
  width: 95.2%;
  padding: 10px;

```
**[ADDED]**
```
52    input, button {
53      width: 100%;
```
**[ADDED]**
```
55      padding: 10px;
56      font-family: "Iceland", sans-serif;
```
**[ADDED]**
```
58    
```
**[REMOVED]**
```
(from line ~60)
  font-family: "Iceland", sans-serif;
  font-size: 1rem;
  font-weight: bold;
  width: 100%;
  padding: 10px;
  margin-top: 15px;

```
**[REMOVED]**
```
(from line ~61)
  color: white;

```
**[REMOVED]**
```
(from line ~62)
  border-radius: 6px;

```
**[ADDED]**
```
62      color: white;
63      font-weight: bold;
```
**[ADDED]**
```
66    
```
**[ADDED]**
```
70    
```
**[REMOVED]**
```
(from line ~72)
  margin-top: 20px;
  padding: 15px;

```
**[ADDED]**
```
72      margin-top: 15px;
73      padding: 10px;
```
**[REMOVED]**
```
(from line ~75)
  border-radius: 8px;

```
**[ADDED]**
```
75      color: black;
76      border-radius: 6px;
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/23/2025, 10:30:48 AM*

**[REMOVED]**
```
(from line ~4)
    <title>Advanced IP Information Tool</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='styles.css') }}">
    <style>
  </style>

```
**[ADDED]**
```
4       <title>Advanced IP Information Tool</title>
5       <link rel="stylesheet" href="{{ url_for('static', filename='styles.css') }}">
```
**[REMOVED]**
```
(from line ~7)
<body>       
<canvas id="matrix"></canvas>
<div class="container">
    

```
**[ADDED]**
```
7     <body>
8     
9       <!-- ✅ FULLSCREEN MATRIX BACKGROUND -->
10      <canvas id="matrix"></canvas>
11    
12      <!-- ✅ OPTIONAL IMAGE OVERLAY -->
13      <div class="bg-image"></div>
14    
15      <!-- ✅ UI CONTENT -->
16      <div class="container">
```
**[REMOVED]**
```
(from line ~20)
        <input type="text" name="domain" placeholder="Enter domain (example: google.com)" required>
        <button type="submit">Get IP Details</button>

```
**[ADDED]**
```
20          <input type="text" name="domain" placeholder="Enter domain (example: google.com)" required>
21          <button type="submit">Get IP Details</button>
```
**[REMOVED]**
```
(from line ~26)
        <h3>Results:</h3>

        {% if result.error %}
            <p style="color:red;">{{ result.error }}</p>
        {% else %}
            <p><span class="label">IP Address:</span> {{ result.ip }}</p>
            <p><span class="label">Hostname:</span> {{ result.hostname }}</p>
            <p><span class="label">Country:</span> {{ result.country }}</p>
            <p><span class="label">Region:</span> {{ result.region }}</p>
            <p><span class="label">City:</span> {{ result.city }}</p>
            <p><span class="label">ISP / Organization:</span> {{ result.isp }}</p>
            <p><span class="label">Ping Response:</span> {{ result.ping }}</p>
        {% endif %}

```
**[ADDED]**
```
26          <h3>Results:</h3>
27          {% if result.error %}
28            <p style="color:red;">{{ result.error }}</p>
29          {% else %}
30            <p><span>IP:</span> {{ result.ip }}</p>
31            <p><span>Hostname:</span> {{ result.hostname }}</p>
32            <p><span>Country:</span> {{ result.country }}</p>
33            <p><span>City:</span> {{ result.city }}</p>
34            <p><span>ISP:</span> {{ result.isp }}</p>
35          {% endif %}
```
**[ADDED]**
```
38      </div>
```
**[REMOVED]**
```
(from line ~40)
</div>

```
**[ADDED]**
```
40      <!-- ✅ MATRIX SCRIPT -->
41      <script>
42        const canvas = document.getElementById("matrix");
43        const ctx = canvas.getContext("2d");
```
**[REMOVED]**
```
(from line ~45)
<script>
  const canvas = document.getElementById("matrix");
  const ctx = canvas.getContext("2d");

```
**[ADDED]**
```
45        const letters = "01";
46        const fontSize = 16;
47        let columns, drops;
```
**[REMOVED]**
```
(from line ~49)
  function resizeCanvas() {
    const dpr = window.devicePixelRatio || 1;

```
**[ADDED]**
```
49        function setupMatrix() {
50          const dpr = window.devicePixelRatio || 1;
```
**[REMOVED]**
```
(from line ~52)
    canvas.width = window.innerWidth * dpr;
    canvas.height = window.innerHeight * dpr;

```
**[ADDED]**
```
52          canvas.width = window.innerWidth * dpr;
53          canvas.height = window.innerHeight * dpr;
```
**[REMOVED]**
```
(from line ~55)
    canvas.style.width = window.innerWidth + "px";
    canvas.style.height = window.innerHeight + "px";

```
**[ADDED]**
```
55          canvas.style.width = window.innerWidth + "px";
56          canvas.style.height = window.innerHeight + "px";
```
**[REMOVED]**
```
(from line ~58)
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

```
**[ADDED]**
```
58          ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
```
**[REMOVED]**
```
(from line ~60)
  resizeCanvas();
  window.addEventListener("resize", resizeCanvas);

```
**[ADDED]**
```
60          columns = Math.floor(window.innerWidth / fontSize);
61          drops = new Array(columns).fill(0);
62        }
```
**[REMOVED]**
```
(from line ~64)
  const letters = "01";
  const fontSize = 16;
  let columns = Math.floor(window.innerWidth / fontSize);
  let drops = Array(columns).fill(1);

```
**[ADDED]**
```
64        function drawMatrix() {
65          ctx.fillStyle = "rgba(0, 0, 0, 0.08)";
66          ctx.fillRect(0, 0, canvas.width, canvas.height);
```
**[REMOVED]**
```
(from line ~68)
  function draw() {
    ctx.fillStyle = "rgba(0, 0, 0, 0.08)";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

```
**[ADDED]**
```
68          ctx.fillStyle = "#00ff00";
69          ctx.font = fontSize + "px Iceland, monospace";
```
**[REMOVED]**
```
(from line ~71)
    ctx.fillStyle = "#00ff00";
    ctx.font = fontSize + "px Iceland";

```
**[ADDED]**
```
71          for (let i = 0; i < drops.length; i++) {
72            const char = letters[Math.floor(Math.random() * letters.length)];
73            ctx.fillText(char, i * fontSize, drops[i] * fontSize);
```
**[REMOVED]**
```
(from line ~75)
    for (let i = 0; i < drops.length; i++) {
      const text = letters[Math.floor(Math.random() * letters.length)];
      ctx.fillText(text, i * fontSize, drops[i] * fontSize);

      if (drops[i] * fontSize > window.innerHeight && Math.random() > 0.975) {
        drops[i] = 0;

```
**[ADDED]**
```
75            if (drops[i] * fontSize > window.innerHeight && Math.random() > 0.975) {
76              drops[i] = 0;
77            }
78            drops[i]++;
```
**[REMOVED]**
```
(from line ~80)

      drops[i]++;

```
**[REMOVED]**
```
(from line ~81)
  }

```
**[REMOVED]**
```
(from line ~82)
  setInterval(draw, 33);
</script>

```
**[ADDED]**
```
82        setupMatrix();
83        setInterval(drawMatrix, 33);
84        window.addEventListener("resize", setupMatrix);
85      </script>
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/23/2025, 10:29:24 AM*

**[REMOVED]**
```
(from line ~10)


```
**[ADDED]**
```
10    <canvas id="matrix"></canvas>
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/23/2025, 10:29:19 AM*

**[REMOVED]**
```
(from line ~12)
    <canvas id="matrix"></canvas>

```
**[ADDED]**
```
12        
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:24:44 AM*

**[REMOVED]**
```
(from line ~52)
  z-ind

```
**[ADDED]**
```
52      z-index: ;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:24:43 AM*

**[REMOVED]**
```
(from line ~52)
  

```
**[ADDED]**
```
52      z-ind
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:24:40 AM*

**[ADDED]**
```
52      
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:24:29 AM*

**[REMOVED]**
```
(from line ~51)
  position: rela;

```
**[ADDED]**
```
51      position: relative;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:24:28 AM*

**[REMOVED]**
```
(from line ~51)
  posi

```
**[ADDED]**
```
51      position: rela;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:24:25 AM*

**[ADDED]**
```
51      posi
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:24:17 AM*

**[REMOVED]**
```
(from line ~1)
@import url('https://fonts.googleapis.com/css2?family=Iceland&family=Orbitron:wght@400..900&display=swap');

```
**[ADDED]**
```
1     @import url("https://fonts.googleapis.com/css2?family=Iceland&family=Orbitron:wght@400..900&display=swap");
```
**[REMOVED]**
```
(from line ~3)
html, body {
      margin: 0;
      padding: 0;
      background: black;
      overflow: hidden;
    }

```
**[ADDED]**
```
3     html,
```
**[REMOVED]**
```
(from line ~5)
    font-family: "Iceland", sans-serif;
    /* padding: 30px; */
    /* background-color: black; */
    /* background-size: cover; */
    /* background-image: url("/static/hacker.webp");

```
**[ADDED]**
```
5       margin: 0;
6       padding: 0;
7       background: black;
8       overflow: hidden;
9     }
10    body {
11      font-family: "Iceland", sans-serif;
12      /* padding: 30px; */
13      /* background-color: black; */
14      /* background-size: cover; */
15      /* background-image: url("/static/hacker.webp");
```
**[REMOVED]**
```
(from line ~21)
 canvas {
      position: fixed;

```
**[ADDED]**
```
21    canvas {
22      position: fixed;
```
**[REMOVED]**
```
(from line ~30)
  pointer-events: none;        /* SEND TO BACK */

```
**[ADDED]**
```
30      pointer-events: none; /* SEND TO BACK */
```
**[REMOVED]**
```
(from line ~33)
    }

```
**[ADDED]**
```
33    }
```
**[REMOVED]**
```
(from line ~36)
    font-family: "Orbitron", sans-serif;
    text-transform: uppercase;
    color: #fff;
    display: flex;
    justify-self: center;

```
**[ADDED]**
```
36      font-family: "Orbitron", sans-serif;
37      text-transform: uppercase;
38      color: #fff;
39      display: flex;
40      justify-self: center;
```
**[REMOVED]**
```
(from line ~43)

        .container {
            /* background: rgba(255, 255, 255, 0.271); */
            border: 1px solid white;
            max-width: 500px;
            margin: auto;
            margin-top: 1.8rem;
            padding: 25px;
            border-radius: 10px;
            /* box-shadow: 0 0 10px #aaa; */
             background: rgba(0, 0, 0, 0.65);

```
**[ADDED]**
```
43    .container {
44      /* background: rgba(255, 255, 255, 0.271); */
45      border: 1px solid white;
46      max-width: 500px;
47      margin: auto;
48      margin-top: 1.8rem;
49      padding: 25px;
50      border-radius: 10px;
51      /* box-shadow: 0 0 10px #aaa; */
52      background: rgba(0, 0, 0, 0.65);
```
**[REMOVED]**
```
(from line ~55)
        }

```
**[ADDED]**
```
55    }
```
**[REMOVED]**
```
(from line ~58)
    font-size: 1.2rem;

```
**[ADDED]**
```
58      font-size: 1.2rem;
```
**[REMOVED]**
```
(from line ~71)
    font-weight: bold;

```
**[ADDED]**
```
71      font-weight: bold;
```
**[REMOVED]**
```
(from line ~74)
        input {
            font-family: "Iceland", sans-serif;
            width: 95.2%;
            padding: 10px;
            margin-top: 10px;
        }
        button {
            font-family: "Iceland", sans-serif;
            font-size: 1rem;
            font-weight: bold;
            width: 100%;
            padding: 10px;
            margin-top: 15px;
            background: #007bff;
            color: white;
            border: none;
            border-radius: 6px;
            cursor: pointer;
        }
        button:hover { background: #005fcc; }
        .result {
            margin-top: 20px;
            padding: 15px;
            background: #f6f6f6;
            border-radius: 8px;
        }
```
**[ADDED]**
```
74    input {
75      font-family: "Iceland", sans-serif;
76      width: 95.2%;
77      padding: 10px;
78      margin-top: 10px;
79    }
80    button {
81      font-family: "Iceland", sans-serif;
82      font-size: 1rem;
83      font-weight: bold;
84      width: 100%;
85      padding: 10px;
86      margin-top: 15px;
87      background: #007bff;
88      color: white;
89      border: none;
90      border-radius: 6px;
91      cursor: pointer;
92    }
93    button:hover {
94      background: #005fcc;
95    }
96    .result {
97      margin-top: 20px;
98      padding: 15px;
99      background: #f6f6f6;
100     border-radius: 8px;
101   }
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:23:54 AM*

**[ADDED]**
```
24      position: fixed;
25      inset: 0;
```
**[REMOVED]**
```
(from line ~28)
  z-index: -1;          /* SEND TO BACK */

```
**[ADDED]**
```
28      z-index: -1;
29      pointer-events: none;        /* SEND TO BACK */
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/23/2025, 10:17:53 AM*

**[REMOVED]**
```
(from line ~41)
    const canvas = document.getElementById("matrix");
    const ctx = canvas.getContext("2d");

```
**[ADDED]**
```
41      const canvas = document.getElementById("matrix");
42      const ctx = canvas.getContext("2d");
```
**[REMOVED]**
```
(from line ~44)
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;

```
**[ADDED]**
```
44      function resizeCanvas() {
45        const dpr = window.devicePixelRatio || 1;
```
**[REMOVED]**
```
(from line ~47)
    const letters = "01";
    const fontSize = 16;
    const columns = Math.floor(canvas.width / fontSize);
    const drops = Array(columns).fill(1);

```
**[ADDED]**
```
47        canvas.width = window.innerWidth * dpr;
48        canvas.height = window.innerHeight * dpr;
```
**[REMOVED]**
```
(from line ~50)
    function draw() {
      ctx.fillStyle = "rgba(0, 0, 0, 0.08)";
      ctx.fillRect(0, 0, canvas.width, canvas.height);

```
**[ADDED]**
```
50        canvas.style.width = window.innerWidth + "px";
51        canvas.style.height = window.innerHeight + "px";
```
**[REMOVED]**
```
(from line ~53)
      ctx.fillStyle = "#00ff00";
      ctx.font = fontSize + "px monospace";

```
**[ADDED]**
```
53        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
54      }
```
**[REMOVED]**
```
(from line ~56)
      for (let i = 0; i < drops.length; i++) {
        const text = letters[Math.floor(Math.random() * letters.length)];
        ctx.fillText(text, i * fontSize, drops[i] * fontSize);

```
**[ADDED]**
```
56      resizeCanvas();
57      window.addEventListener("resize", resizeCanvas);
```
**[REMOVED]**
```
(from line ~59)
        if (drops[i] * fontSize > canvas.height && Math.random() > 0.975) {
          drops[i] = 0;
        }
        drops[i]++;

```
**[ADDED]**
```
59      const letters = "01";
60      const fontSize = 16;
61      let columns = Math.floor(window.innerWidth / fontSize);
62      let drops = Array(columns).fill(1);
63    
64      function draw() {
65        ctx.fillStyle = "rgba(0, 0, 0, 0.08)";
66        ctx.fillRect(0, 0, canvas.width, canvas.height);
67    
68        ctx.fillStyle = "#00ff00";
69        ctx.font = fontSize + "px Iceland";
70    
71        for (let i = 0; i < drops.length; i++) {
72          const text = letters[Math.floor(Math.random() * letters.length)];
73          ctx.fillText(text, i * fontSize, drops[i] * fontSize);
74    
75          if (drops[i] * fontSize > window.innerHeight && Math.random() > 0.975) {
76            drops[i] = 0;
```
**[ADDED]**
```
78    
79          drops[i]++;
```
**[ADDED]**
```
81      }
```
**[REMOVED]**
```
(from line ~83)
    setInterval(draw, 33);

```
**[ADDED]**
```
83      setInterval(draw, 33);
84    </script>
```
**[REMOVED]**
```
(from line ~86)
    window.addEventListener("resize", () => {
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;
    });
  </script>

```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:15:27 AM*

**[REMOVED]**
```
(from line ~41)
            background: rgba(255, 255, 255, 0.271);

```
**[ADDED]**
```
41                /* background: rgba(255, 255, 255, 0.271); */
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:15:17 AM*

**[REMOVED]**
```
(from line ~49)
            

```
**[ADDED]**
```
49                 background: rgba(0, 0, 0, 0.65);
50      backdrop-filter: blur(4px);
51      color: #00ff88;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:15:15 AM*

**[ADDED]**
```
49                
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:15:01 AM*

**[ADDED]**
```
28      filter: drop-shadow(0 0 8px #00ff00);
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:14:37 AM*

**[ADDED]**
```
54    .container,
55    h2,
56    p,
57    input,
58    button {
59      position: relative;
60      z-index: 2;
61    }
62    
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:14:13 AM*

**[REMOVED]**
```
(from line ~21)
      display: block;

```
**[ADDED]**
```
21          position: fixed;
22      top: 0;
23      left: 0;
24      width: 100vw;
25      height: 100vh;
26      z-index: -1;          /* SEND TO BACK */
27      pointer-events: none; /* ALLOW CLICKS ON UI */
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:12:23 AM*

**[REMOVED]**
```
(from line ~12)
    background-color: black;

```
**[ADDED]**
```
12        /* background-color: black; */
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:12:20 AM*

**[REMOVED]**
```
(from line ~3)


```
**[ADDED]**
```
3     html, body {
4           margin: 0;
5           padding: 0;
6           background: black;
7           overflow: hidden;
8         }
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:12:18 AM*

**[ADDED]**
```
3     
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:12:15 AM*

**[REMOVED]**
```
(from line ~5)
    padding: 30px; */

```
**[ADDED]**
```
5         /* padding: 30px; */
```
**[REMOVED]**
```
(from line ~11)
    background-position: center;

```
**[ADDED]**
```
11        background-position: center; */
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:12:13 AM*

**[REMOVED]**
```
(from line ~5)
    /* padding: 30px; */

```
**[ADDED]**
```
5         padding: 30px; */
```
**[REMOVED]**
```
(from line ~11)
    background-position: center; */

```
**[ADDED]**
```
11        background-position: center;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:11:29 AM*

**[REMOVED]**
```
(from line ~5)
    padding: 30px;

```
**[ADDED]**
```
5         /* padding: 30px; */
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:11:23 AM*

**[REMOVED]**
```
(from line ~7)
    background-size: cover;

```
**[ADDED]**
```
7         /* background-size: cover; */
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:11:15 AM*

**[ADDED]**
```
7         background-size: cover;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:11:13 AM*

**[REMOVED]**
```
(from line ~8)
    background-size: cover;

```
**[ADDED]**
```
8         
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:11:03 AM*

**[REMOVED]**
```
(from line ~7)
    background-image: url("/static/hacker.webp");

```
**[ADDED]**
```
7         /* background-image: url("/static/hacker.webp");
```
**[REMOVED]**
```
(from line ~10)
    background-position: center;

```
**[ADDED]**
```
10        background-position: center; */
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:10:58 AM*

**[REMOVED]**
```
(from line ~7)
    /* background-image: url("/static/hacker.webp");

```
**[ADDED]**
```
7         background-image: url("/static/hacker.webp");
```
**[REMOVED]**
```
(from line ~10)
    background-position: center; */

```
**[ADDED]**
```
10        background-position: center;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:10:46 AM*

**[REMOVED]**
```
(from line ~14)
      /* display: block; */

```
**[ADDED]**
```
14          display: block;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:10:44 AM*

**[ADDED]**
```
13     canvas {
14          /* display: block; */
15        }
16    
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/23/2025, 10:10:39 AM*

**[REMOVED]**
```
(from line ~7)
    canvas {
      /* display: block; */
    }

```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/23/2025, 10:10:28 AM*

**[REMOVED]**
```
(from line ~8)
      display: block;

```
**[ADDED]**
```
8           /* display: block; */
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:10:11 AM*

**[REMOVED]**
```
(from line ~6)
    background-color: ;

```
**[ADDED]**
```
6         background-color: black;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:10:09 AM*

**[REMOVED]**
```
(from line ~6)
    

```
**[ADDED]**
```
6         background-color: ;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:10:03 AM*

**[ADDED]**
```
6         
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/23/2025, 10:09:56 AM*

**[REMOVED]**
```
(from line ~7)
    html, body {
      background: black;
      overflow: hidden;
    }

```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/23/2025, 10:09:22 AM*

**[ADDED]**
```
47    <script>
48        const canvas = document.getElementById("matrix");
49        const ctx = canvas.getContext("2d");
50    
51        canvas.width = window.innerWidth;
52        canvas.height = window.innerHeight;
53    
54        const letters = "01";
55        const fontSize = 16;
56        const columns = Math.floor(canvas.width / fontSize);
57        const drops = Array(columns).fill(1);
58    
59        function draw() {
60          ctx.fillStyle = "rgba(0, 0, 0, 0.08)";
61          ctx.fillRect(0, 0, canvas.width, canvas.height);
62    
63          ctx.fillStyle = "#00ff00";
64          ctx.font = fontSize + "px monospace";
65    
66          for (let i = 0; i < drops.length; i++) {
67            const text = letters[Math.floor(Math.random() * letters.length)];
68            ctx.fillText(text, i * fontSize, drops[i] * fontSize);
69    
70            if (drops[i] * fontSize > canvas.height && Math.random() > 0.975) {
71              drops[i] = 0;
72            }
73            drops[i]++;
74          }
75        }
76    
77        setInterval(draw, 33);
78    
79        window.addEventListener("resize", () => {
80          canvas.width = window.innerWidth;
81          canvas.height = window.innerHeight;
82        });
83      </script>
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/23/2025, 10:08:57 AM*

**[ADDED]**
```
19        <canvas id="matrix"></canvas>
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/23/2025, 10:08:37 AM*

**[REMOVED]**
```
(from line ~6)
    background-image: url("/static/hacker.webp");

```
**[ADDED]**
```
6         /* background-image: url("/static/hacker.webp");
```
**[REMOVED]**
```
(from line ~9)
    background-position: center;

```
**[ADDED]**
```
9         background-position: center; */
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/23/2025, 10:08:12 AM*

**[REMOVED]**
```
(from line ~8)
      margin: 0;
      padding: 0;

```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/23/2025, 10:08:06 AM*

**[REMOVED]**
```
(from line ~6)
    

```
**[ADDED]**
```
6         <style>
7         html, body {
8           margin: 0;
9           padding: 0;
10          background: black;
11          overflow: hidden;
12        }
13        canvas {
14          display: block;
15        }
16      </style>
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/23/2025, 10:08:05 AM*

**[REMOVED]**
```
(from line ~6)


```
**[ADDED]**
```
6         
```

---

### 📄 d:\PROJECTS\pythonproject\try.html
*Saved at: 12/23/2025, 10:07:57 AM*

**[REMOVED]**
```
(from line ~8)
  

```
**[ADDED]**
```
8       <style>
9         html, body {
10          margin: 0;
11          padding: 0;
12          background: black;
13          overflow: hidden;
14        }
15        canvas {
16          display: block;
17        }
18      </style>
```

---

### 📄 d:\PROJECTS\pythonproject\try.html
*Saved at: 12/23/2025, 10:07:54 AM*

**[REMOVED]**
```
(from line ~8)
  <style>
    html, body {
      margin: 0;
      padding: 0;
      background: black;
      overflow: hidden;
    }
    canvas {
      display: block;
    }
  </style>

```
**[ADDED]**
```
8       
```

---

### 📄 d:\PROJECTS\pythonproject\try.html
*Saved at: 12/23/2025, 10:07:04 AM*

**[REMOVED]**
```
(from line ~3)
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Document</title>
    <link rel="stylesheet" href="try-style.css" />
    <script>
      const canvas = document.getElementById("matrix");
      const ctx = canvas.getContext("2d");

```
**[ADDED]**
```
3     <head>
4       <meta charset="UTF-8" />
5       <meta name="viewport" content="width=device-width, initial-scale=1.0" />
6       <title>Matrix Binary Rain</title>
```
**[REMOVED]**
```
(from line ~8)
      // Full screen
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;

```
**[ADDED]**
```
8       <style>
9         html, body {
10          margin: 0;
11          padding: 0;
12          background: black;
13          overflow: hidden;
14        }
15        canvas {
16          display: block;
17        }
18      </style>
19    </head>
```
**[REMOVED]**
```
(from line ~21)
      const letters = "01";
      const fontSize = 16;
      const columns = canvas.width / fontSize;

```
**[ADDED]**
```
21    <body>
22      <canvas id="matrix"></canvas>
```
**[REMOVED]**
```
(from line ~24)
      const drops = Array.from({ length: columns }).fill(1);

```
**[ADDED]**
```
24      <script>
25        const canvas = document.getElementById("matrix");
26        const ctx = canvas.getContext("2d");
```
**[REMOVED]**
```
(from line ~28)
      function draw() {
        // Fade effect
        ctx.fillStyle = "rgba(0, 0, 0, 0.08)";
        ctx.fillRect(0, 0, canvas.width, canvas.height);

```
**[ADDED]**
```
28        canvas.width = window.innerWidth;
29        canvas.height = window.innerHeight;
```
**[REMOVED]**
```
(from line ~31)
        ctx.fillStyle = "#00ff00";
        ctx.font = fontSize + "px monospace";

```
**[ADDED]**
```
31        const letters = "01";
32        const fontSize = 16;
33        const columns = Math.floor(canvas.width / fontSize);
34        const drops = Array(columns).fill(1);
```
**[REMOVED]**
```
(from line ~36)
        for (let i = 0; i < drops.length; i++) {
          const text = letters[Math.floor(Math.random() * letters.length)];
          ctx.fillText(text, i * fontSize, drops[i] * fontSize);

```
**[ADDED]**
```
36        function draw() {
37          ctx.fillStyle = "rgba(0, 0, 0, 0.08)";
38          ctx.fillRect(0, 0, canvas.width, canvas.height);
```
**[REMOVED]**
```
(from line ~40)
          if (drops[i] * fontSize > canvas.height && Math.random() > 0.975) {
            drops[i] = 0;
          }

```
**[ADDED]**
```
40          ctx.fillStyle = "#00ff00";
41          ctx.font = fontSize + "px monospace";
```
**[REMOVED]**
```
(from line ~43)
          drops[i]++;

```
**[ADDED]**
```
43          for (let i = 0; i < drops.length; i++) {
44            const text = letters[Math.floor(Math.random() * letters.length)];
45            ctx.fillText(text, i * fontSize, drops[i] * fontSize);
46    
47            if (drops[i] * fontSize > canvas.height && Math.random() > 0.975) {
48              drops[i] = 0;
```
**[ADDED]**
```
50            drops[i]++;
```
**[ADDED]**
```
52        }
```
**[REMOVED]**
```
(from line ~54)
      setInterval(draw, 33);

```
**[ADDED]**
```
54        setInterval(draw, 33);
```
**[REMOVED]**
```
(from line ~56)
      // Resize support
      window.addEventListener("resize", () => {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
      });
    </script>
  </head>
  <body>
    <canvas id="matrix"></canvas>
  </body>

```
**[ADDED]**
```
56        window.addEventListener("resize", () => {
57          canvas.width = window.innerWidth;
58          canvas.height = window.innerHeight;
59        });
60      </script>
61    </body>
```

---

### 📄 d:\PROJECTS\pythonproject\try.html
*Saved at: 12/23/2025, 10:05:38 AM*

**[REMOVED]**
```
(from line ~3)
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

```
**[ADDED]**
```
3       <head>
4         <meta charset="UTF-8" />
5         <meta name="viewport" content="width=device-width, initial-scale=1.0" />
```
**[REMOVED]**
```
(from line ~7)
    <link rel="stylesheet" href="try-style.css">

```
**[ADDED]**
```
7         <link rel="stylesheet" href="try-style.css" />
```
**[REMOVED]**
```
(from line ~9)
  const canvas = document.getElementById("matrix");
  const ctx = canvas.getContext("2d");

```
**[ADDED]**
```
9           const canvas = document.getElementById("matrix");
10          const ctx = canvas.getContext("2d");
```
**[REMOVED]**
```
(from line ~12)
  // Full screen
  canvas.width = window.innerWidth;
  canvas.height = window.innerHeight;

```
**[ADDED]**
```
12          // Full screen
13          canvas.width = window.innerWidth;
14          canvas.height = window.innerHeight;
```
**[REMOVED]**
```
(from line ~16)
  const letters = "01";
  const fontSize = 16;
  const columns = canvas.width / fontSize;

```
**[ADDED]**
```
16          const letters = "01";
17          const fontSize = 16;
18          const columns = canvas.width / fontSize;
```
**[REMOVED]**
```
(from line ~20)
  const drops = Array.from({ length: columns }).fill(1);

```
**[ADDED]**
```
20          const drops = Array.from({ length: columns }).fill(1);
```
**[REMOVED]**
```
(from line ~22)
  function draw() {
    // Fade effect
    ctx.fillStyle = "rgba(0, 0, 0, 0.08)";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

```
**[ADDED]**
```
22          function draw() {
23            // Fade effect
24            ctx.fillStyle = "rgba(0, 0, 0, 0.08)";
25            ctx.fillRect(0, 0, canvas.width, canvas.height);
```
**[REMOVED]**
```
(from line ~27)
    ctx.fillStyle = "#00ff00";
    ctx.font = fontSize + "px monospace";

```
**[ADDED]**
```
27            ctx.fillStyle = "#00ff00";
28            ctx.font = fontSize + "px monospace";
```
**[REMOVED]**
```
(from line ~30)
    for (let i = 0; i < drops.length; i++) {
      const text = letters[Math.floor(Math.random() * letters.length)];
      ctx.fillText(text, i * fontSize, drops[i] * fontSize);

```
**[ADDED]**
```
30            for (let i = 0; i < drops.length; i++) {
31              const text = letters[Math.floor(Math.random() * letters.length)];
32              ctx.fillText(text, i * fontSize, drops[i] * fontSize);
```
**[REMOVED]**
```
(from line ~34)
      if (drops[i] * fontSize > canvas.height && Math.random() > 0.975) {
        drops[i] = 0;

```
**[ADDED]**
```
34              if (drops[i] * fontSize > canvas.height && Math.random() > 0.975) {
35                drops[i] = 0;
36              }
37    
38              drops[i]++;
39            }
```
**[REMOVED]**
```
(from line ~42)
      drops[i]++;
    }
  }

```
**[ADDED]**
```
42          setInterval(draw, 33);
```
**[REMOVED]**
```
(from line ~44)
  setInterval(draw, 33);

  // Resize support
  window.addEventListener("resize", () => {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
  });
</script>

</head>
<body>

```
**[ADDED]**
```
44          // Resize support
45          window.addEventListener("resize", () => {
46            canvas.width = window.innerWidth;
47            canvas.height = window.innerHeight;
48          });
49        </script>
50      </head>
51      <body>
```
**[REMOVED]**
```
(from line ~53)
</body>
</html>
```
**[ADDED]**
```
53      </body>
54    </html>
```

---

### 📄 d:\PROJECTS\pythonproject\try.html
*Saved at: 12/23/2025, 10:05:32 AM*

**[ADDED]**
```
8         <script>
9       const canvas = document.getElementById("matrix");
10      const ctx = canvas.getContext("2d");
11    
12      // Full screen
13      canvas.width = window.innerWidth;
14      canvas.height = window.innerHeight;
15    
16      const letters = "01";
17      const fontSize = 16;
18      const columns = canvas.width / fontSize;
19    
20      const drops = Array.from({ length: columns }).fill(1);
21    
22      function draw() {
23        // Fade effect
24        ctx.fillStyle = "rgba(0, 0, 0, 0.08)";
25        ctx.fillRect(0, 0, canvas.width, canvas.height);
26    
27        ctx.fillStyle = "#00ff00";
28        ctx.font = fontSize + "px monospace";
29    
30        for (let i = 0; i < drops.length; i++) {
31          const text = letters[Math.floor(Math.random() * letters.length)];
32          ctx.fillText(text, i * fontSize, drops[i] * fontSize);
33    
34          if (drops[i] * fontSize > canvas.height && Math.random() > 0.975) {
35            drops[i] = 0;
36          }
37    
38          drops[i]++;
39        }
40      }
41    
42      setInterval(draw, 33);
43    
44      // Resize support
45      window.addEventListener("resize", () => {
46        canvas.width = window.innerWidth;
47        canvas.height = window.innerHeight;
48      });
49    </script>
50    
```

---

### 📄 d:\PROJECTS\pythonproject\bgScript.js
*Saved at: 12/23/2025, 10:05:21 AM*

**[REMOVED]**
```
(from line ~1)
<script>
  const canvas = document.getElementById("matrix");
  const ctx = canvas.getContext("2d");

  // Full screen
  canvas.width = window.innerWidth;
  canvas.height = window.innerHeight;

  const letters = "01";
  const fontSize = 16;
  const columns = canvas.width / fontSize;

  const drops = Array.from({ length: columns }).fill(1);

  function draw() {
    // Fade effect
    ctx.fillStyle = "rgba(0, 0, 0, 0.08)";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    ctx.fillStyle = "#00ff00";
    ctx.font = fontSize + "px monospace";

    for (let i = 0; i < drops.length; i++) {
      const text = letters[Math.floor(Math.random() * letters.length)];
      ctx.fillText(text, i * fontSize, drops[i] * fontSize);

      if (drops[i] * fontSize > canvas.height && Math.random() > 0.975) {
        drops[i] = 0;
      }

      drops[i]++;
    }
  }

  setInterval(draw, 33);

  // Resize support
  window.addEventListener("resize", () => {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
  });
</script>

```

---

### 📄 d:\PROJECTS\pythonproject\bgScript.js
*Saved at: 12/23/2025, 10:05:13 AM*

**[ADDED]**
```
1     <script>
2       const canvas = document.getElementById("matrix");
3       const ctx = canvas.getContext("2d");
4     
5       // Full screen
6       canvas.width = window.innerWidth;
7       canvas.height = window.innerHeight;
8     
9       const letters = "01";
10      const fontSize = 16;
11      const columns = canvas.width / fontSize;
12    
13      const drops = Array.from({ length: columns }).fill(1);
14    
15      function draw() {
16        // Fade effect
17        ctx.fillStyle = "rgba(0, 0, 0, 0.08)";
18        ctx.fillRect(0, 0, canvas.width, canvas.height);
19    
20        ctx.fillStyle = "#00ff00";
21        ctx.font = fontSize + "px monospace";
22    
23        for (let i = 0; i < drops.length; i++) {
24          const text = letters[Math.floor(Math.random() * letters.length)];
25          ctx.fillText(text, i * fontSize, drops[i] * fontSize);
26    
27          if (drops[i] * fontSize > canvas.height && Math.random() > 0.975) {
28            drops[i] = 0;
29          }
30    
31          drops[i]++;
32        }
33      }
34    
35      setInterval(draw, 33);
36    
37      // Resize support
38      window.addEventListener("resize", () => {
39        canvas.width = window.innerWidth;
40        canvas.height = window.innerHeight;
41      });
42    </script>
```

---

### 📄 d:\PROJECTS\pythonproject\try-style.css
*Saved at: 12/23/2025, 10:04:40 AM*

**[REMOVED]**
```
(from line ~3)
  width: 100%;
  height: 100%;

```
**[ADDED]**
```
3       padding: 0;
```
**[REMOVED]**
```
(from line ~8)
.snow,
.snow::before,
.snow::after {
  position: absolute;
  inset: 0;
  content: "";

  /* VERTICAL COLUMNS */
  background-image:
    linear-gradient(
      rgba(0,255,0,0.8) 2px,
      transparent 2px
    );
  background-size: 14px 22px;

  animation: rain 3s linear infinite;

```
**[ADDED]**
```
8     canvas {
9       display: block;
```
**[REMOVED]**
```
(from line ~11)

/* LAYER 2 */
.snow::before {
  opacity: 0.6;
  animation-duration: 4.5s;
  background-size: 18px 26px;
}

/* LAYER 3 */
.snow::after {
  opacity: 0.3;
  animation-duration: 6s;
  background-size: 22px 30px;
}

/* FALLING MOTION */
@keyframes rain {
  from {
    background-position: 0 -600px;
  }
  to {
    background-position: 0 600px;
  }
}

```

---

### 📄 d:\PROJECTS\pythonproject\try.html
*Saved at: 12/23/2025, 10:04:29 AM*

**[REMOVED]**
```
(from line ~10)
    <div class="snow"></div>

```
**[ADDED]**
```
10        <canvas id="matrix"></canvas>
```

---

### 📄 d:\PROJECTS\pythonproject\try-style.css
*Saved at: 12/22/2025, 11:02:59 AM*

**[REMOVED]**
```
(from line ~1)
html {

```
**[ADDED]**
```
1     html, body {
2       margin: 0;
3       width: 100%;
```
**[REMOVED]**
```
(from line ~9)
/* MAIN BINARY RAIN */

```
**[ADDED]**
```
15    
16      /* VERTICAL COLUMNS */
```
**[REMOVED]**
```
(from line ~18)
    repeating-linear-gradient(
      to bottom,
      rgba(0,255,0,0.9) 0px,
      rgba(0,255,0,0.9) 2px,
      transparent 2px,
      transparent 18px

```
**[ADDED]**
```
18        linear-gradient(
19          rgba(0,255,0,0.8) 2px,
20          transparent 2px
```
**[REMOVED]**
```
(from line ~22)
  background-size: 12px 20px;

```
**[ADDED]**
```
22      background-size: 14px 22px;
23    
```
**[REMOVED]**
```
(from line ~27)
/* DEPTH LAYERS */

```
**[ADDED]**
```
27    /* LAYER 2 */
```
**[REMOVED]**
```
(from line ~31)
  transform: translateX(-40px);

```
**[ADDED]**
```
31      background-size: 18px 26px;
```
**[ADDED]**
```
34    /* LAYER 3 */
```
**[REMOVED]**
```
(from line ~38)
  transform: translateX(-80px);

```
**[ADDED]**
```
38      background-size: 22px 30px;
```
**[REMOVED]**
```
(from line ~41)
/* FALLING ANIMATION */

```
**[ADDED]**
```
41    /* FALLING MOTION */
```

---

### 📄 d:\PROJECTS\pythonproject\try.html
*Saved at: 12/22/2025, 11:01:41 AM*

**[REMOVED]**
```
(from line ~11)


```

---

### 📄 d:\PROJECTS\pythonproject\try.html
*Saved at: 12/22/2025, 11:01:40 AM*

**[REMOVED]**
```
(from line ~10)
    

```
**[ADDED]**
```
10        <div class="snow"></div>
11    
```

---

### 📄 d:\PROJECTS\pythonproject\try-style.css
*Saved at: 12/22/2025, 11:01:27 AM*

**[ADDED]**
```
1     html {
2       height: 100%;
3       background: black;
4       overflow: hidden;
5     }
6     
7     /* MAIN BINARY RAIN */
8     .snow,
9     .snow::before,
10    .snow::after {
11      position: absolute;
12      inset: 0;
13      content: "";
14      background-image:
15        repeating-linear-gradient(
16          to bottom,
17          rgba(0,255,0,0.9) 0px,
18          rgba(0,255,0,0.9) 2px,
19          transparent 2px,
20          transparent 18px
21        );
22      background-size: 12px 20px;
23      animation: rain 3s linear infinite;
24    }
25    
26    /* DEPTH LAYERS */
27    .snow::before {
28      opacity: 0.6;
29      animation-duration: 4.5s;
30      transform: translateX(-40px);
31    }
32    
33    .snow::after {
34      opacity: 0.3;
35      animation-duration: 6s;
36      transform: translateX(-80px);
37    }
38    
39    /* FALLING ANIMATION */
40    @keyframes rain {
41      from {
42        background-position: 0 -600px;
43      }
44      to {
45        background-position: 0 600px;
46      }
47    }
```

---

### 📄 d:\PROJECTS\pythonproject\try.html
*Saved at: 12/22/2025, 10:57:31 AM*

**[REMOVED]**
```
(from line ~7)
    <link rel="stylesheet" href="">

```
**[ADDED]**
```
7         <link rel="stylesheet" href="try-style.css">
```

---

### 📄 d:\PROJECTS\pythonproject\try.html
*Saved at: 12/22/2025, 10:57:22 AM*

**[REMOVED]**
```
(from line ~7)
    <link rel="stylesheet" href="
    ">

```
**[ADDED]**
```
7         <link rel="stylesheet" href="">
```

---

### 📄 d:\PROJECTS\pythonproject\try.html
*Saved at: 12/22/2025, 10:57:17 AM*

**[REMOVED]**
```
(from line ~7)
    <link rel="stylesheet" href="">

```
**[ADDED]**
```
7         <link rel="stylesheet" href="
8         ">
```

---

### 📄 d:\PROJECTS\pythonproject\try.html
*Saved at: 12/22/2025, 10:57:15 AM*

**[REMOVED]**
```
(from line ~7)
    link

```
**[ADDED]**
```
7         <link rel="stylesheet" href="">
```

---

### 📄 d:\PROJECTS\pythonproject\try.html
*Saved at: 12/22/2025, 10:57:14 AM*

**[REMOVED]**
```
(from line ~7)
    <style></style>

```
**[ADDED]**
```
7         link
```

---

### 📄 d:\PROJECTS\pythonproject\try.html
*Saved at: 12/22/2025, 10:57:08 AM*

**[ADDED]**
```
7         <style></style>
```

---

### 📄 d:\PROJECTS\pythonproject\try.html
*Saved at: 12/22/2025, 10:57:03 AM*

**[ADDED]**
```
1     <!DOCTYPE html>
2     <html lang="en">
3     <head>
4         <meta charset="UTF-8">
5         <meta name="viewport" content="width=device-width, initial-scale=1.0">
6         <title>Document</title>
7     </head>
8     <body>
9         
10    </body>
11    </html>
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:20:48 AM*

**[REMOVED]**
```
(from line ~26)
            margin-top: 2rem;

```
**[ADDED]**
```
26                margin-top: 1.8rem;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:20:34 AM*

**[REMOVED]**
```
(from line ~26)
            margin-top: ;

```
**[ADDED]**
```
26                margin-top: 2rem;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:20:28 AM*

**[REMOVED]**
```
(from line ~26)
            ma

```
**[ADDED]**
```
26                margin-top: ;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:20:25 AM*

**[ADDED]**
```
26                ma
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:19:56 AM*

**[REMOVED]**
```
(from line ~40)
            

```
**[ADDED]**
```
40                font-family: "Iceland", sans-serif;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:19:45 AM*

**[ADDED]**
```
40                
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:18:56 AM*

**[REMOVED]**
```
(from line ~47)
            font-weight: ;

```
**[ADDED]**
```
47                font-weight: bold;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:18:52 AM*

**[REMOVED]**
```
(from line ~47)
            font

```
**[ADDED]**
```
47                font-weight: ;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:18:50 AM*

**[ADDED]**
```
47                font
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:18:28 AM*

**[REMOVED]**
```
(from line ~46)
            font-size: 1re;

```
**[ADDED]**
```
46                font-size: 1rem;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:18:27 AM*

**[REMOVED]**
```
(from line ~46)
            font-size: ;

```
**[ADDED]**
```
46                font-size: 1re;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:18:21 AM*

**[REMOVED]**
```
(from line ~46)
            font

```
**[ADDED]**
```
46                font-size: ;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:18:19 AM*

**[ADDED]**
```
46                font
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:18:04 AM*

**[REMOVED]**
```
(from line ~45)
            

```
**[ADDED]**
```
45                font-family: "Iceland", sans-serif;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:17:55 AM*

**[ADDED]**
```
45                
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:17:46 AM*

**[ADDED]**
```
19    
20    
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:16:50 AM*

**[REMOVED]**
```
(from line ~30)
    font-size: 1.5rem;

```
**[ADDED]**
```
30        font-size: 1.2rem;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:16:36 AM*

**[REMOVED]**
```
(from line ~30)
    font-size: 1rem;

```
**[ADDED]**
```
30        font-size: 1.5rem;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:15:56 AM*

**[REMOVED]**
```
(from line ~30)
    font-size: 1;

```
**[ADDED]**
```
30        font-size: 1rem;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:15:55 AM*

**[REMOVED]**
```
(from line ~30)
    font-size: ;

```
**[ADDED]**
```
30        font-size: 1;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:15:52 AM*

**[REMOVED]**
```
(from line ~30)
    font

```
**[ADDED]**
```
30        font-size: ;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:15:51 AM*

**[ADDED]**
```
29    p {
30        font
31    }
```
**[REMOVED]**
```
(from line ~33)
        

```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:15:44 AM*

**[ADDED]**
```
29    
30            
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:15:42 AM*

**[REMOVED]**
```
(from line ~30)
    font-weight: b;

```
**[ADDED]**
```
30        font-weight: bold;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:15:40 AM*

**[REMOVED]**
```
(from line ~30)
    font-weight: ;

```
**[ADDED]**
```
30        font-weight: b;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:15:39 AM*

**[REMOVED]**
```
(from line ~30)
    font

```
**[ADDED]**
```
30        font-weight: ;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:15:36 AM*

**[REMOVED]**
```
(from line ~30)
    

```
**[ADDED]**
```
30        font
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:15:32 AM*

**[REMOVED]**
```
(from line ~29)
spa

```
**[ADDED]**
```
29    span {
30        
31    }
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:15:29 AM*

**[ADDED]**
```
29    spa
```
**[REMOVED]**
```
(from line ~31)
        

```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:15:27 AM*

**[ADDED]**
```
28    
29    
30            
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:14:35 AM*

**[ADDED]**
```
14        text-transform: uppercase;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:13:34 AM*

**[ADDED]**
```
13        font-family: "Orbitron", sans-serif;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:13:21 AM*

**[REMOVED]**
```
(from line ~4)
    font-family: Arial;

```
**[ADDED]**
```
4         font-family: "Iceland", sans-serif;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:12:45 AM*

**[REMOVED]**
```
(from line ~10)


```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:12:40 AM*

**[REMOVED]**
```
(from line ~10)
    /* display: flex;
    justify-content: center; */

```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:12:17 AM*

**[ADDED]**
```
1     @import url('https://fonts.googleapis.com/css2?family=Iceland&family=Orbitron:wght@400..900&display=swap');
```
**[REMOVED]**
```
(from line ~3)


```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:12:15 AM*

**[ADDED]**
```
1     
2     
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:10:18 AM*

**[REMOVED]**
```
(from line ~16)
    jus

```
**[ADDED]**
```
16        justify-self: center;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:10:15 AM*

**[REMOVED]**
```
(from line ~16)
    align-items:;

```
**[ADDED]**
```
16        jus
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:10:10 AM*

**[REMOVED]**
```
(from line ~16)
    align-items: ;

```
**[ADDED]**
```
16        align-items:;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:10:08 AM*

**[REMOVED]**
```
(from line ~16)
    al

```
**[ADDED]**
```
16        align-items: ;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:10:06 AM*

**[ADDED]**
```
16        al
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:10:04 AM*

**[REMOVED]**
```
(from line ~15)
    display: ;

```
**[ADDED]**
```
15        display: flex;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:10:02 AM*

**[REMOVED]**
```
(from line ~15)
    just

```
**[ADDED]**
```
15        display: ;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:09:58 AM*

**[REMOVED]**
```
(from line ~15)
    align-self: center;

```
**[ADDED]**
```
15        just
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:09:36 AM*

**[REMOVED]**
```
(from line ~15)
    align-self: ;

```
**[ADDED]**
```
15        align-self: center;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:09:34 AM*

**[REMOVED]**
```
(from line ~15)
    ali

```
**[ADDED]**
```
15        align-self: ;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:09:28 AM*

**[ADDED]**
```
15        ali
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:09:10 AM*

**[REMOVED]**
```
(from line ~14)
    color: ;

```
**[ADDED]**
```
14        color: #fff;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:09:08 AM*

**[REMOVED]**
```
(from line ~14)
    

```
**[ADDED]**
```
14        color: ;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:09:05 AM*

**[ADDED]**
```
13    h2 {
14        
15    }
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:08:18 AM*

**[REMOVED]**
```
(from line ~23)
            width: 95%;

```
**[ADDED]**
```
23                width: 95.2%;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:07:55 AM*

**[REMOVED]**
```
(from line ~8)
    display: flex;
    justify-content: center;
    

```
**[ADDED]**
```
8         /* display: flex;
9         justify-content: center; */
10    
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:07:36 AM*

**[ADDED]**
```
10        
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:07:34 AM*

**[REMOVED]**
```
(from line ~9)
    justify-content: ;

```
**[ADDED]**
```
9         justify-content: center;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:07:32 AM*

**[REMOVED]**
```
(from line ~9)
    ju

```
**[ADDED]**
```
9         justify-content: ;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:07:30 AM*

**[REMOVED]**
```
(from line ~9)
    

```
**[ADDED]**
```
9         ju
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:07:28 AM*

**[ADDED]**
```
9         
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:07:26 AM*

**[REMOVED]**
```
(from line ~8)
    

```
**[ADDED]**
```
8         display: flex;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:07:23 AM*

**[ADDED]**
```
8         
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:05:53 AM*

**[REMOVED]**
```
(from line ~11)
            background: rgba(255, 255, 255, 0.343);

```
**[ADDED]**
```
11                background: rgba(255, 255, 255, 0.271);
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:05:24 AM*

**[REMOVED]**
```
(from line ~17)
            box-shadow: 0 0 10px #aaa;

```
**[ADDED]**
```
17                /* box-shadow: 0 0 10px #aaa; */
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:04:36 AM*

**[REMOVED]**
```
(from line ~12)
            border: 1px solid ;

```
**[ADDED]**
```
12                border: 1px solid white;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:04:33 AM*

**[REMOVED]**
```
(from line ~12)
            border: ;

```
**[ADDED]**
```
12                border: 1px solid ;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:04:28 AM*

**[REMOVED]**
```
(from line ~12)
            borde

```
**[ADDED]**
```
12                border: ;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:04:27 AM*

**[ADDED]**
```
12                borde
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:04:14 AM*

**[REMOVED]**
```
(from line ~11)
            background: rgba(255, 255, 255, 0.231);

```
**[ADDED]**
```
11                background: rgba(255, 255, 255, 0.343);
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:03:06 AM*

**[REMOVED]**
```
(from line ~11)
            background: white;

```
**[ADDED]**
```
11                background: rgba(255, 255, 255, 0.231);
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:02:38 AM*

**[REMOVED]**
```
(from line ~19)
            width: %;

```
**[ADDED]**
```
19                width: 95%;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 9:02:31 AM*

**[REMOVED]**
```
(from line ~19)
            width: 100%;

```
**[ADDED]**
```
19                width: %;
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 8:01:14 AM*

**[REMOVED]**
```
(from line ~2)
            font-family: Arial, sans-serif;
            background: #eef2f3;
            padding: 40px;
        }

```
**[ADDED]**
```
2         font-family: Arial;
3         padding: 30px;
4         background-image: url("/static/hacker.webp");
5         background-size: cover;
6         background-repeat: no-repeat;
7         background-position: center;
8     }
9     
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 8:00:08 AM*

**[REMOVED]**
```
(from line ~1)
  body {

```
**[ADDED]**
```
1     body {
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 8:00:03 AM*

**[REMOVED]**
```
(from line ~1)

        body {
    font-family: Arial;
    padding: 30px;
    background-image: url("/static/hacker.webp");
    background-size: cover;
    background-repeat: no-repeat;
    background-position: center;
}

```
**[ADDED]**
```
1       body {
2                 font-family: Arial, sans-serif;
3                 background: #eef2f3;
4                 padding: 40px;
5             }
```
**[REMOVED]**
```
(from line ~7)
            max-width: 600px;

```
**[REMOVED]**
```
(from line ~8)
            padding: 25px;

```
**[ADDED]**
```
8                 max-width: 500px;
```
**[REMOVED]**
```
(from line ~10)
            border-radius: 12px;
            box-shadow: 0px 0px 10px #aaa;

```
**[ADDED]**
```
10                padding: 25px;
11                border-radius: 10px;
12                box-shadow: 0 0 10px #aaa;
```
**[REMOVED]**
```
(from line ~14)
    .domain-input {
    width: 400px;        
    height: 45px;         
    font-size: 16px; 
    padding: 10px 15px;  
    border-radius: 8px;    
    border: 1px solid #ccc;
    outline: none;
}

.domain-input:focus {
    border-color: #007bff;
    box-shadow: 0 0 5px rgba(0, 123, 255, 0.5);
}


```
**[ADDED]**
```
14            input {
15                width: 100%;
16                padding: 10px;
17                margin-top: 10px;
18            }
```
**[REMOVED]**
```
(from line ~21)
            padding: 12px;

```
**[ADDED]**
```
21                padding: 10px;
22                margin-top: 15px;
```
**[REMOVED]**
```
(from line ~27)
            margin-top: 12px;

```
**[ADDED]**
```
27                cursor: pointer;
```
**[ADDED]**
```
29            button:hover { background: #005fcc; }
```
**[REMOVED]**
```
(from line ~31)
            margin-top: 25px;

```
**[ADDED]**
```
31                margin-top: 20px;
```
**[REMOVED]**
```
(from line ~33)
            background: #f7f7f7;

```
**[ADDED]**
```
33                background: #f6f6f6;
```
**[REMOVED]**
```
(from line ~35)
        }
        h3 { margin-bottom: 8px; }
        .label { font-weight: bold; }
```
**[ADDED]**
```
35            }
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:59:33 AM*

**[REMOVED]**
```
(from line ~1)
<!DOCTYPE html>
<html>
<head>
    <title>Advanced IP Information Tool</title>
    <style>

```
**[ADDED]**
```
1     
```
**[REMOVED]**
```
(from line ~3)
            font-family: Arial;
            background: #eef3f8;
            padding: 30px;
        }

```
**[ADDED]**
```
3         font-family: Arial;
4         padding: 30px;
5         background-image: url("/static/hacker.webp");
6         background-size: cover;
7         background-repeat: no-repeat;
8         background-position: center;
9     }
```
**[REMOVED]**
```
(from line ~18)
        input {
            width: 100%;
            padding: 12px;
            margin-top: 10px;
        }

```
**[ADDED]**
```
18        .domain-input {
19        width: 400px;        
20        height: 45px;         
21        font-size: 16px; 
22        padding: 10px 15px;  
23        border-radius: 8px;    
24        border: 1px solid #ccc;
25        outline: none;
26    }
27    
28    .domain-input:focus {
29        border-color: #007bff;
30        box-shadow: 0 0 5px rgba(0, 123, 255, 0.5);
31    }
32    
```
**[REMOVED]**
```
(from line ~49)
        .label { font-weight: bold; }
    </style>
</head>
<body>

<div class="container">
    <h2>Advanced IP Address Finder</h2>

    <form method="POST">
        <input type="text" name="domain" placeholder="Enter domain (example: google.com)" required>
        <button type="submit">Get IP Details</button>
    </form>

    {% if result %}
    <div class="result">
        <h3>Results:</h3>

        {% if result.error %}
            <p style="color:red;">{{ result.error }}</p>
        {% else %}
            <p><span class="label">IP Address:</span> {{ result.ip }}</p>
            <p><span class="label">Hostname:</span> {{ result.hostname }}</p>
            <p><span class="label">Country:</span> {{ result.country }}</p>
            <p><span class="label">Region:</span> {{ result.region }}</p>
            <p><span class="label">City:</span> {{ result.city }}</p>
            <p><span class="label">ISP / Organization:</span> {{ result.isp }}</p>
            <p><span class="label">Ping Response:</span> {{ result.ping }}</p>
        {% endif %}
    </div>
    {% endif %}

</div>

</body>
</html>

```
**[ADDED]**
```
49            .label { font-weight: bold; }
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:59:23 AM*

**[REMOVED]**
```
(from line ~1)


```
**[ADDED]**
```
1     <!DOCTYPE html>
2     <html>
3     <head>
4         <title>Advanced IP Information Tool</title>
5         <style>
```
**[REMOVED]**
```
(from line ~7)
    font-family: Arial;
    padding: 30px;
    background-image: url("/static/hacker.webp");
    background-size: cover;
    background-repeat: no-repeat;
    background-position: center;
}

```
**[ADDED]**
```
7                 font-family: Arial;
8                 background: #eef3f8;
9                 padding: 30px;
10            }
```
**[REMOVED]**
```
(from line ~19)
    .domain-input {
    width: 400px;        
    height: 45px;         
    font-size: 16px; 
    padding: 10px 15px;  
    border-radius: 8px;    
    border: 1px solid #ccc;
    outline: none;
}

.domain-input:focus {
    border-color: #007bff;
    box-shadow: 0 0 5px rgba(0, 123, 255, 0.5);
}


```
**[ADDED]**
```
19            input {
20                width: 100%;
21                padding: 12px;
22                margin-top: 10px;
23            }
```
**[REMOVED]**
```
(from line ~40)
        .label { font-weight: bold; }
```
**[ADDED]**
```
40            .label { font-weight: bold; }
41        </style>
42    </head>
43    <body>
44    
45    <div class="container">
46        <h2>Advanced IP Address Finder</h2>
47    
48        <form method="POST">
49            <input type="text" name="domain" placeholder="Enter domain (example: google.com)" required>
50            <button type="submit">Get IP Details</button>
51        </form>
52    
53        {% if result %}
54        <div class="result">
55            <h3>Results:</h3>
56    
57            {% if result.error %}
58                <p style="color:red;">{{ result.error }}</p>
59            {% else %}
60                <p><span class="label">IP Address:</span> {{ result.ip }}</p>
61                <p><span class="label">Hostname:</span> {{ result.hostname }}</p>
62                <p><span class="label">Country:</span> {{ result.country }}</p>
63                <p><span class="label">Region:</span> {{ result.region }}</p>
64                <p><span class="label">City:</span> {{ result.city }}</p>
65                <p><span class="label">ISP / Organization:</span> {{ result.isp }}</p>
66                <p><span class="label">Ping Response:</span> {{ result.ping }}</p>
67            {% endif %}
68        </div>
69        {% endif %}
70    
71    </div>
72    
73    </body>
74    </html>
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:58:15 AM*

**[REMOVED]**
```
(from line ~19)
    width: 40.domain-input {
    width: 400px;          /* control width */
    height: 45px;          /* control height */
    font-size: 16px;       /* text size */
    padding: 10px 15px;    /* inner spacing */
    border-radius: 8px;    /* rounded corners */
    border: 1px solid #ccc;
    outline: none;
}

/* Optional: focus effect */
.domain-input:focus {
    border-color: #007bff;
    box-shadow: 0 0 5px rgba(0, 123, 255, 0.5);
}
0px;        

```
**[ADDED]**
```
19        width: 400px;        
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:58:11 AM*

**[REMOVED]**
```
(from line ~19)
    width: 400px;        

```
**[ADDED]**
```
19        width: 40.domain-input {
20        width: 400px;          /* control width */
21        height: 45px;          /* control height */
22        font-size: 16px;       /* text size */
23        padding: 10px 15px;    /* inner spacing */
24        border-radius: 8px;    /* rounded corners */
25        border: 1px solid #ccc;
26        outline: none;
27    }
28    
29    /* Optional: focus effect */
30    .domain-input:focus {
31        border-color: #007bff;
32        box-shadow: 0 0 5px rgba(0, 123, 255, 0.5);
33    }
34    0px;        
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:56:13 AM*

**[REMOVED]**
```
(from line ~19)
    width: 40px;        

```
**[ADDED]**
```
19        width: 400px;        
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:55:25 AM*

**[REMOVED]**
```
(from line ~19)
    width: 400px;        

```
**[ADDED]**
```
19        width: 40px;        
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:54:37 AM*

**[REMOVED]**
```
(from line ~28)


```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:54:35 AM*

**[REMOVED]**
```
(from line ~19)
    width: 4px;        

```
**[ADDED]**
```
19        width: 400px;        
```
**[ADDED]**
```
28    
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:54:29 AM*

**[REMOVED]**
```
(from line ~19)
    width: 4000px;        

```
**[ADDED]**
```
19        width: 4px;        
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:53:57 AM*

**[REMOVED]**
```
(from line ~19)
    width: 400px;        

```
**[ADDED]**
```
19        width: 4000px;        
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:52:05 AM*

**[REMOVED]**
```
(from line ~19)
    width: 390px;        

```
**[ADDED]**
```
19        width: 400px;        
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:51:50 AM*

**[REMOVED]**
```
(from line ~19)
    width: 3px;        

```
**[ADDED]**
```
19        width: 390px;        
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:51:48 AM*

**[REMOVED]**
```
(from line ~19)
    width: 35px;        

```
**[ADDED]**
```
19        width: 3px;        
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:51:46 AM*

**[REMOVED]**
```
(from line ~19)
    width: 350px;        

```
**[ADDED]**
```
19        width: 35px;        
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:51:40 AM*

**[REMOVED]**
```
(from line ~19)
    width: 40px;        

```
**[ADDED]**
```
19        width: 350px;        
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:51:37 AM*

**[REMOVED]**
```
(from line ~19)
    width: 400px;        

```
**[ADDED]**
```
19        width: 40px;        
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:43:00 AM*

**[REMOVED]**
```
(from line ~28)
/* Optional: focus effect */

```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:42:37 AM*

**[REMOVED]**
```
(from line ~19)
    width: 400px;         
    height: 45px;          
    font-size: 16px;  
    padding: 10px 15px;   
    border-radius: 8px;    /

```
**[ADDED]**
```
19        width: 400px;        
20        height: 45px;         
21        font-size: 16px; 
22        padding: 10px 15px;  
23        border-radius: 8px;    
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:42:36 AM*

**[REMOVED]**
```
(from line ~19)
    width: 400px;          /* control width */
    height: 45px;          /* control height */
    font-size: 16px;       /* text size */
    padding: 10px 15px;    /* inner spacing */
    border-radius: 8px;    /* rounded corners */

```
**[ADDED]**
```
19        width: 400px;         
20        height: 45px;          
21        font-size: 16px;  
22        padding: 10px 15px;   
23        border-radius: 8px;    /
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:41:01 AM*

**[REMOVED]**
```
(from line ~17)
            

```
**[ADDED]**
```
17            }
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:40:59 AM*

**[ADDED]**
```
17                
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:40:51 AM*

**[REMOVED]**
```
(from line ~17)
      .domain-input {

```
**[ADDED]**
```
17        .domain-input {
```

---

### 📄 d:\PROJECTS\pythonproject\static\styles.css
*Saved at: 12/22/2025, 7:40:46 AM*

**[REMOVED]**
```
(from line ~17)
        }
        input {
            width: 100%;
            padding: 12px;
            margin-top: 10px;
        }

```
**[ADDED]**
```
17          .domain-input {
18        width: 400px;          /* control width */
19        height: 45px;          /* control height */
20        font-size: 16px;       /* text size */
21        padding: 10px 15px;    /* inner spacing */
22        border-radius: 8px;    /* rounded corners */
23        border: 1px solid #ccc;
24        outline: none;
25    }
26    
27    /* Optional: focus effect */
28    .domain-input:focus {
29        border-color: #007bff;
30        box-shadow: 0 0 5px rgba(0, 123, 255, 0.5);
31    }
32    
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/22/2025, 7:37:47 AM*

**[REMOVED]**
```
(from line ~14)
        <input type="text" name="domain" placeholder="Enter domain (example: google.com)" >

```
**[ADDED]**
```
14            <input type="text" name="domain" placeholder="Enter domain (example: google.com)" required>
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/22/2025, 7:37:37 AM*

**[REMOVED]**
```
(from line ~14)
        <input type="text" name="domain" placeholder="Enter domain (example: google.com)" required>

```
**[ADDED]**
```
14            <input type="text" name="domain" placeholder="Enter domain (example: google.com)" >
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/22/2025, 7:33:30 AM*

**[REMOVED]**
```
(from line ~5)


```

---

### 📄 d:\PROJECTS\pythonproject\static\staticcs.css
*Saved at: 12/22/2025, 7:31:29 AM*

**[REMOVED]**
```
(from line ~10)


```

---

### 📄 d:\PROJECTS\pythonproject\static\staticcs.css
*Saved at: 12/22/2025, 7:31:27 AM*

**[REMOVED]**
```
(from line ~11)
        }

```

---

### 📄 d:\PROJECTS\pythonproject\static\staticcs.css
*Saved at: 12/22/2025, 7:31:19 AM*

**[REMOVED]**
```
(from line ~3)
    body {

```

---

### 📄 d:\PROJECTS\pythonproject\static\staticcs.css
*Saved at: 12/22/2025, 7:31:11 AM*

**[REMOVED]**
```
(from line ~3)
           body {

```
**[ADDED]**
```
3         body {
```

---

### 📄 d:\PROJECTS\pythonproject\static\staticcs.css
*Saved at: 12/22/2025, 7:31:06 AM*

**[REMOVED]**
```
(from line ~3)
            font-family: Arial;
            background: #eef3f8;
            padding: 30px;
            background-image:url("hacker.webp");
            background-size: cover;

```
**[ADDED]**
```
3                body {
4         font-family: Arial;
5         padding: 30px;
6         background-image: url("/static/hacker.webp");
7         background-size: cover;
8         background-repeat: no-repeat;
9         background-position: center;
10    }
11    
```

---

### 📄 d:\PROJECTS\pythonproject\static\staticcs.css
*Saved at: 12/22/2025, 7:30:34 AM*

**[REMOVED]**
```
(from line ~1)
    <style>

```
**[ADDED]**
```
1     
```

---

### 📄 d:\PROJECTS\pythonproject\static\staticcs.css
*Saved at: 12/22/2025, 7:30:29 AM*

**[REMOVED]**
```
(from line ~38)
        .label { font-weight: bold; }
    </style>
```
**[ADDED]**
```
38            .label { font-weight: bold; }
```

---

### 📄 d:\PROJECTS\pythonproject\static\staticcs.css
*Saved at: 12/22/2025, 7:30:25 AM*

**[ADDED]**
```
1         <style>
2             body {
3                 font-family: Arial;
4                 background: #eef3f8;
5                 padding: 30px;
6                 background-image:url("hacker.webp");
7                 background-size: cover;
8             }
9             .container {
10                max-width: 600px;
11                background: white;
12                padding: 25px;
13                margin: auto;
14                border-radius: 12px;
15                box-shadow: 0px 0px 10px #aaa;
16            }
17            input {
18                width: 100%;
19                padding: 12px;
20                margin-top: 10px;
21            }
22            button {
23                width: 100%;
24                padding: 12px;
25                background: #007bff;
26                color: white;
27                border: none;
28                border-radius: 6px;
29                margin-top: 12px;
30            }
31            .result {
32                margin-top: 25px;
33                padding: 15px;
34                background: #f7f7f7;
35                border-radius: 8px;
36            }
37            h3 { margin-bottom: 8px; }
38            .label { font-weight: bold; }
39        </style>
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/22/2025, 7:29:31 AM*

**[REMOVED]**
```
(from line ~5)
    <style>
        body {
            font-family: Arial;
            background: #eef3f8;
            padding: 30px;
            background-image:url("hacker.webp");
            background-size: cover;
        }
        .container {
            max-width: 600px;
            background: white;
            padding: 25px;
            margin: auto;
            border-radius: 12px;
            box-shadow: 0px 0px 10px #aaa;
        }
        input {
            width: 100%;
            padding: 12px;
            margin-top: 10px;
        }
        button {
            width: 100%;
            padding: 12px;
            background: #007bff;
            color: white;
            border: none;
            border-radius: 6px;
            margin-top: 12px;
        }
        .result {
            margin-top: 25px;
            padding: 15px;
            background: #f7f7f7;
            border-radius: 8px;
        }
        h3 { margin-bottom: 8px; }
        .label { font-weight: bold; }
    </style>

```
**[ADDED]**
```
5     
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/22/2025, 7:29:22 AM*

**[ADDED]**
```
44        <link rel="stylesheet" href="{{ url_for('static', filename='styles.css') }}">
45    
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/22/2025, 7:26:09 AM*

**[REMOVED]**
```
(from line ~10)
            background-image:url(hacker.webp");

```
**[ADDED]**
```
10                background-image:url("hacker.webp");
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/22/2025, 7:26:07 AM*

**[REMOVED]**
```
(from line ~8)
            /* background: #eef3f8; */

```
**[ADDED]**
```
8                 background: #eef3f8;
```
**[REMOVED]**
```
(from line ~10)
            background-image:url("hacker.webp");

```
**[ADDED]**
```
10                background-image:url(hacker.webp");
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/22/2025, 7:25:41 AM*

**[REMOVED]**
```
(from line ~8)
            background: #eef3f8;

```
**[ADDED]**
```
8                 /* background: #eef3f8; */
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/22/2025, 7:25:23 AM*

**[REMOVED]**
```
(from line ~10)
            background-image:url('hacker.webp");

```
**[ADDED]**
```
10                background-image:url("hacker.webp");
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/22/2025, 7:25:20 AM*

**[REMOVED]**
```
(from line ~10)
            background-image:url('hacker.webp);

```
**[ADDED]**
```
10                background-image:url('hacker.webp");
```

---

### 📄 d:\PROJECTS\pythonproject\templates\index.html
*Saved at: 12/22/2025, 7:25:19 AM*

**[REMOVED]**
```
(from line ~10)
            background-image:url('hacker.webp');

```
**[ADDED]**
```
10                background-image:url('hacker.webp);
```

---

### 📄 d:\PROJECTS\pythonproject\text_image.py
*Saved at: 12/22/2025, 6:50:45 AM*

**[ADDED]**
```
1     import torch
2     from diffusers import StableDiffusionPipeline
3     from PIL import Image
4     # Load the model
5     pipe = StableDiffusionPipeline.from_pretrained("CompVis/stable-diffusion-v1-4", torch_dtype=torch.float16)
6     pipe = pipe.to("cuda")
7     # Generate an image based on a text prompt
8     prompt = "A futuristic Hyderabad city"
9     image = pipe(prompt).images[0]
10    # Save the image
11    image.save("generated_image.png")
12    # Display the image
13    image.show()
14    # Display the image in Google Colab
15    from IPython.display import Image as IPyImage
16    IPyImage("generated_image.png")
```

---

### 📄 d:\pythonproject\app.py
*Saved at: 11/24/2025, 7:30:14 AM*

**[REMOVED]**
```
(from line ~55)
    return render_templ ate("index.html", result=result)

```
**[ADDED]**
```
55        return render_template("index.html", result=result)
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/24/2025, 7:29:51 AM*

**[REMOVED]**
```
(from line ~11)
             background-size: cover;

```
**[ADDED]**
```
11                background-size: cover;
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/24/2025, 7:29:48 AM*

**[REMOVED]**
```
(from line ~11)
            background-size: cover;

```
**[ADDED]**
```
11                 background-size: cover;
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/24/2025, 7:29:47 AM*

**[ADDED]**
```
8                 background: #eef3f8;
```
**[ADDED]**
```
15                background: white;
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/24/2025, 7:29:07 AM*

**[REMOVED]**
```
(from line ~14)
            background: white;

```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/24/2025, 7:28:36 AM*

**[REMOVED]**
```
(from line ~8)
            background: #eef3f8;

```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/24/2025, 7:28:04 AM*

**[REMOVED]**
```
(from line ~11)
             background-size: cover;

```
**[ADDED]**
```
11                background-size: cover;
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/24/2025, 7:28:02 AM*

**[REMOVED]**
```
(from line ~10)
            background-image:url('hacker.webp'); background-size: cover;

```
**[ADDED]**
```
10                background-image:url('hacker.webp');
11                 background-size: cover;
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:53:54 PM*

**[REMOVED]**
```
(from line ~10)
            background-image:url('hacker.webp'); background-size: cover;"

```
**[ADDED]**
```
10                background-image:url('hacker.webp'); background-size: cover;
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:53:51 PM*

**[REMOVED]**
```
(from line ~10)
            style="background-image:url('hacker.webp'); background-size: cover;"

```
**[ADDED]**
```
10                background-image:url('hacker.webp'); background-size: cover;"
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:53:46 PM*

**[REMOVED]**
```
(from line ~10)
            

```
**[ADDED]**
```
10                style="background-image:url('hacker.webp'); background-size: cover;"
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:53:43 PM*

**[ADDED]**
```
10                
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:53:37 PM*

**[REMOVED]**
```
(from line ~43)
<body >       

```
**[ADDED]**
```
43    <body>       
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:53:35 PM*

**[REMOVED]**
```
(from line ~43)
<body style="background-image:url('hacker.webp'); background-size: cover;">       

```
**[ADDED]**
```
43    <body >       
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:52:34 PM*

**[REMOVED]**
```
(from line ~43)
<body style="background-image:url('hacker'.webp'); background-size: cover;">       

```
**[ADDED]**
```
43    <body style="background-image:url('hacker.webp'); background-size: cover;">       
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:52:26 PM*

**[REMOVED]**
```
(from line ~43)
<body style="background-image:url('hacker'.jp'); background-size: cover;">       

```
**[ADDED]**
```
43    <body style="background-image:url('hacker'.webp'); background-size: cover;">       
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:52:23 PM*

**[REMOVED]**
```
(from line ~43)
<body style="background-image:url('hacker'.jpg'); background-size: cover;">       

```
**[ADDED]**
```
43    <body style="background-image:url('hacker'.jp'); background-size: cover;">       
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:52:19 PM*

**[REMOVED]**
```
(from line ~43)
<body style="background-image:url('web'.jpg'); background-size: cover;">       

```
**[ADDED]**
```
43    <body style="background-image:url('hacker'.jpg'); background-size: cover;">       
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:52:13 PM*

**[REMOVED]**
```
(from line ~43)
<body style="background-image:url(''.jpg'); background-size: cover;">       

```
**[ADDED]**
```
43    <body style="background-image:url('web'.jpg'); background-size: cover;">       
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:52:11 PM*

**[REMOVED]**
```
(from line ~43)
<body style="background-image:url(.jpg'); background-size: cover;">       

```
**[ADDED]**
```
43    <body style="background-image:url(''.jpg'); background-size: cover;">       
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:52:08 PM*

**[REMOVED]**
```
(from line ~43)
<body style="background-image:url('https://www.publicdomainpictures.net/pictures/320000/velka/abstract-blue-background.jpg'); background-size: cover;">       

```
**[ADDED]**
```
43    <body style="background-image:url(.jpg'); background-size: cover;">       
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:49:34 PM*

**[REMOVED]**
```
(from line ~43)
<body style="background-image: ;url('https://www.publicdomainpictures.net/pictures/320000/velka/abstract-blue-background.jpg'); background-size: cover;">       

```
**[ADDED]**
```
43    <body style="background-image:url('https://www.publicdomainpictures.net/pictures/320000/velka/abstract-blue-background.jpg'); background-size: cover;">       
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:49:23 PM*

**[REMOVED]**
```
(from line ~43)
<body style="background-image: ;url('https://www.publicdomainpictures.net/pictures/320000/velka/abstract-blue-background.jpg'); background-size: cover;">   

```
**[ADDED]**
```
43    <body style="background-image: ;url('https://www.publicdomainpictures.net/pictures/320000/velka/abstract-blue-background.jpg'); background-size: cover;">       
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:49:21 PM*

**[REMOVED]**
```
(from line ~43)
<body style="background-image: ;"

```
**[ADDED]**
```
43    <body style="background-image: ;url('https://www.publicdomainpictures.net/pictures/320000/velka/abstract-blue-background.jpg'); background-size: cover;">   
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:49:06 PM*

**[REMOVED]**
```
(from line ~43)
<body style="back"

```
**[ADDED]**
```
43    <body style="background-image: ;"
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:49:02 PM*

**[REMOVED]**
```
(from line ~43)
<body style="bacj"

```
**[ADDED]**
```
43    <body style="back"
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:49:01 PM*

**[REMOVED]**
```
(from line ~43)
<body style=""

```
**[ADDED]**
```
43    <body style="bacj"
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:48:59 PM*

**[REMOVED]**
```
(from line ~43)
<body style

```
**[ADDED]**
```
43    <body style=""
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:48:55 PM*

**[REMOVED]**
```
(from line ~43)
<body 

```
**[ADDED]**
```
43    <body style
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:48:52 PM*

**[REMOVED]**
```
(from line ~43)
<body>

```
**[ADDED]**
```
43    <body 
```

---

### 📄 d:\pythonproject\app.py
*Saved at: 11/23/2025, 7:46:47 PM*

**[ADDED]**
```
1     from flask import Flask, render_template, request
2     import socket
3     import requests
4     from pythonping import ping
5     
6     app = Flask(__name__)
7     
8     def get_ip_details(domain):
9         details = {}
10    
11        try:
12            # Get IP Address
13            ip_address = socket.gethostbyname(domain)
14            details['ip'] = ip_address
15    
16            # Reverse DNS
17            try:
18                hostname = socket.gethostbyaddr(ip_address)[0]
19            except:
20                hostname = "Not available"
21            details['hostname'] = hostname
22    
23            # NEW: IPINFO API (more accurate)
24            try:
25                response = requests.get(f"https://ipinfo.io/{ip_address}/json").json()
26                details['country'] = response.get("country", "Unknown")
27                details['city'] = response.get("city", "Unknown")
28                details['region'] = response.get("region", "Unknown")
29                details['isp'] = response.get("org", "Unknown")
30            except:
31                details['country'] = "Unknown"
32                details['city'] = "Unknown"
33                details['region'] = "Unknown"
34                details['isp'] = "Unknown"
35    
36            # Ping
37            try:
38                ping_result = ping(ip_address, count=2)
39                details['ping'] = str(ping_result.rtt_avg_ms) + " ms"
40            except:
41                details['ping'] = "Ping failed"
42    
43        except Exception as e:
44            details['error'] = f"Unable to fetch details: {e}"
45    
46        return details
47    
48    
49    @app.route('/', methods=['GET', 'POST'])
50    def index():
51        result = None
52        if request.method == 'POST':
53            domain = request.form['domain']
54            result = get_ip_details(domain)
55        return render_template("index.html", result=result)
56    
57    if __name__ == '__main__':
58        app.run(debug=True)
```

---

### 📄 d:\pythonproject\app.py
*Saved at: 11/23/2025, 7:46:46 PM*

**[REMOVED]**
```
(from line ~1)
from flask import Flask, render_template, request
import socket
import requests
from pythonping import ping

app = Flask(__name__)

def get_ip_details(domain):
    details = {}

    try:
        # Get IP Address
        ip_address = socket.gethostbyname(domain)
        details['ip'] = ip_address

        # Reverse DNS (hostname)
        try:
            hostname = socket.gethostbyaddr(ip_address)[0]
        except:
            hostname = "Not available"
        details['hostname'] = hostname

        # Get Geolocation from API
        try:
            response = requests.get(f"http://ip-api.com/json/{ip_address}").json()
            details['country'] = response.get("country", "Unknown")
            details['city'] = response.get("city", "Unknown")
            details['isp'] = response.get("isp", "Unknown")
            details['region'] = response.get("regionName", "Unknown")
        except:
            details['country'] = "Unknown"
            details['city'] = "Unknown"
            details['isp'] = "Unknown"
            details['region'] = "Unknown"

        # Ping test
        try:
            ping_result = ping(ip_address, count=3)
            details['ping'] = str(ping_result.rtt_avg_ms) + " ms"
        except:
            details['ping'] = "Ping failed"

    except Exception as e:
        details['error'] = f"Unable to fetch details: {e}"

    return details


@app.route('/', methods=['GET', 'POST'])
def index():
    result = None

    if request.method == 'POST':
        domain = request.form['domain']
        result = get_ip_details(domain)

    return render_template("index.html", result=result)

if __name__ == '__main__':
    app.run(debug=True)

```

---

### 📄 d:\pythonproject\app.py
*Saved at: 11/23/2025, 7:36:06 PM*

**[REMOVED]**
```
(from line ~61)
im
```

---

### 📄 d:\pythonproject\app.py
*Saved at: 11/23/2025, 7:36:03 PM*

**[ADDED]**
```
61    im
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:35:44 PM*

**[ADDED]**
```
1     <!DOCTYPE html>
2     <html>
3     <head>
4         <title>Advanced IP Information Tool</title>
5         <style>
6             body {
7                 font-family: Arial;
8                 background: #eef3f8;
9                 padding: 30px;
10            }
11            .container {
12                max-width: 600px;
13                background: white;
14                padding: 25px;
15                margin: auto;
16                border-radius: 12px;
17                box-shadow: 0px 0px 10px #aaa;
18            }
19            input {
20                width: 100%;
21                padding: 12px;
22                margin-top: 10px;
23            }
24            button {
25                width: 100%;
26                padding: 12px;
27                background: #007bff;
28                color: white;
29                border: none;
30                border-radius: 6px;
31                margin-top: 12px;
32            }
33            .result {
34                margin-top: 25px;
35                padding: 15px;
36                background: #f7f7f7;
37                border-radius: 8px;
38            }
39            h3 { margin-bottom: 8px; }
40            .label { font-weight: bold; }
41        </style>
42    </head>
43    <body>
44    
45    <div class="container">
46        <h2>Advanced IP Address Finder</h2>
47    
48        <form method="POST">
49            <input type="text" name="domain" placeholder="Enter domain (example: google.com)" required>
50            <button type="submit">Get IP Details</button>
51        </form>
52    
53        {% if result %}
54        <div class="result">
55            <h3>Results:</h3>
56    
57            {% if result.error %}
58                <p style="color:red;">{{ result.error }}</p>
59            {% else %}
60                <p><span class="label">IP Address:</span> {{ result.ip }}</p>
61                <p><span class="label">Hostname:</span> {{ result.hostname }}</p>
62                <p><span class="label">Country:</span> {{ result.country }}</p>
63                <p><span class="label">Region:</span> {{ result.region }}</p>
64                <p><span class="label">City:</span> {{ result.city }}</p>
65                <p><span class="label">ISP / Organization:</span> {{ result.isp }}</p>
66                <p><span class="label">Ping Response:</span> {{ result.ping }}</p>
67            {% endif %}
68        </div>
69        {% endif %}
70    
71    </div>
72    
73    </body>
74    </html>
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:35:37 PM*

**[REMOVED]**
```
(from line ~1)
<!DOCTYPE html>
<html>
<head>
    <title>IP Address Finder</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #eef2f3;
            padding: 40px;
        }
        .container {
            background: white;
            max-width: 500px;
            margin: auto;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 0 10px #aaa;
        }
        input {
            width: 100%;
            padding: 10px;
            margin-top: 10px;
        }
        button {
            width: 100%;
            padding: 10px;
            margin-top: 15px;
            background: #007bff;
            color: white;
            border: none;
            border-radius: 6px;
            cursor: pointer;
        }
        button:hover { background: #005fcc; }
        .result {
            margin-top: 20px;
            padding: 15px;
            background: #f6f6f6;
            border-radius: 8px;
        }
    </style>
</head>
<body>

<div class="container">
    <h2>IP Address Finder</h2>

    <form method="POST">
        <input type="text" name="domain" placeholder="Enter domain (example: google.com)" required>
        <button type="submit">Find IP</button>
    </form>

    {% if ip_address %}
        <div class="result">
            <p><strong>Domain:</strong> {{ domain }}</p>
            <p><strong>IP Address:</strong> {{ ip_address }}</p>
        </div>
    {% endif %}

    {% if error %}
        <div class="result">
            <p style="color: red;">{{ error }}</p>
        </div>
    {% endif %}
</div>

</body>
</html>

```

---

### 📄 d:\pythonproject\app.py
*Saved at: 11/23/2025, 7:35:21 PM*

**[ADDED]**
```
1     from flask import Flask, render_template, request
2     import socket
3     import requests
4     from pythonping import ping
5     
6     app = Flask(__name__)
7     
8     def get_ip_details(domain):
9         details = {}
10    
11        try:
12            # Get IP Address
13            ip_address = socket.gethostbyname(domain)
14            details['ip'] = ip_address
15    
16            # Reverse DNS (hostname)
17            try:
18                hostname = socket.gethostbyaddr(ip_address)[0]
19            except:
20                hostname = "Not available"
21            details['hostname'] = hostname
22    
23            # Get Geolocation from API
24            try:
25                response = requests.get(f"http://ip-api.com/json/{ip_address}").json()
26                details['country'] = response.get("country", "Unknown")
27                details['city'] = response.get("city", "Unknown")
28                details['isp'] = response.get("isp", "Unknown")
29                details['region'] = response.get("regionName", "Unknown")
30            except:
31                details['country'] = "Unknown"
32                details['city'] = "Unknown"
33                details['isp'] = "Unknown"
34                details['region'] = "Unknown"
35    
36            # Ping test
37            try:
38                ping_result = ping(ip_address, count=3)
39                details['ping'] = str(ping_result.rtt_avg_ms) + " ms"
40            except:
41                details['ping'] = "Ping failed"
42    
43        except Exception as e:
44            details['error'] = f"Unable to fetch details: {e}"
45    
46        return details
47    
48    
49    @app.route('/', methods=['GET', 'POST'])
50    def index():
51        result = None
52    
53        if request.method == 'POST':
54            domain = request.form['domain']
55            result = get_ip_details(domain)
56    
57        return render_template("index.html", result=result)
58    
59    if __name__ == '__main__':
60        app.run(debug=True)
```

---

### 📄 d:\pythonproject\app.py
*Saved at: 11/23/2025, 7:35:17 PM*

**[REMOVED]**
```
(from line ~1)
from flask import Flask, render_template, request
import socket

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    ip_address = None
    domain = None
    error = None

    if request.method == 'POST':
        domain = request.form['domain']

        try:
            ip_address = socket.gethostbyname(domain)
        except:
            error = "Invalid domain or unable to fetch IP."

    return render_template('index.html', ip_address=ip_address, domain=domain, error=error)

if __name__ == '__main__':
    app.run(debug=True)

```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:19:39 PM*

**[ADDED]**
```
1     <!DOCTYPE html>
2     <html>
3     <head>
4         <title>IP Address Finder</title>
5         <style>
6             body {
7                 font-family: Arial, sans-serif;
8                 background: #eef2f3;
9                 padding: 40px;
10            }
11            .container {
12                background: white;
13                max-width: 500px;
14                margin: auto;
15                padding: 25px;
16                border-radius: 10px;
17                box-shadow: 0 0 10px #aaa;
18            }
19            input {
20                width: 100%;
21                padding: 10px;
22                margin-top: 10px;
23            }
24            button {
25                width: 100%;
26                padding: 10px;
27                margin-top: 15px;
28                background: #007bff;
29                color: white;
30                border: none;
31                border-radius: 6px;
32                cursor: pointer;
33            }
34            button:hover { background: #005fcc; }
35            .result {
36                margin-top: 20px;
37                padding: 15px;
38                background: #f6f6f6;
39                border-radius: 8px;
40            }
41        </style>
42    </head>
43    <body>
44    
45    <div class="container">
46        <h2>IP Address Finder</h2>
47    
48        <form method="POST">
49            <input type="text" name="domain" placeholder="Enter domain (example: google.com)" required>
50            <button type="submit">Find IP</button>
51        </form>
52    
53        {% if ip_address %}
54            <div class="result">
55                <p><strong>Domain:</strong> {{ domain }}</p>
56                <p><strong>IP Address:</strong> {{ ip_address }}</p>
57            </div>
58        {% endif %}
59    
60        {% if error %}
61            <div class="result">
62                <p style="color: red;">{{ error }}</p>
63            </div>
64        {% endif %}
65    </div>
66    
67    </body>
68    </html>
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/23/2025, 7:19:38 PM*

**[REMOVED]**
```
(from line ~1)
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Smart FAQ Chatbot</title>
    <link rel="stylesheet" href="/static/styles.css">
</head>
<body>

<div class="chat-container">
    <div class="chat-header">Smart FAQ Chatbot</div>

    <div id="chat-box" class="chat-box">
        <!-- Messages appear here -->
    </div>

    <div class="input-area">
        <input id="user-input" type="text" placeholder="Type your message...">
        <button onclick="sendMessage()">Send</button>
    </div>
</div>

<script src="/static/script.js"></script>
</body>
</html>

```

---

### 📄 d:\pythonproject\app.py
*Saved at: 11/23/2025, 7:12:07 PM*

**[ADDED]**
```
1     from flask import Flask, render_template, request
2     import socket
3     
4     app = Flask(__name__)
5     
6     @app.route('/', methods=['GET', 'POST'])
7     def index():
8         ip_address = None
9         domain = None
10        error = None
11    
12        if request.method == 'POST':
13            domain = request.form['domain']
14    
15            try:
16                ip_address = socket.gethostbyname(domain)
17            except:
18                error = "Invalid domain or unable to fetch IP."
19    
20        return render_template('index.html', ip_address=ip_address, domain=domain, error=error)
21    
22    if __name__ == '__main__':
23        app.run(debug=True)
```

---

### 📄 d:\pythonproject\app.py
*Saved at: 11/23/2025, 7:11:59 PM*

**[REMOVED]**
```
(from line ~1)
from flask import Flask, render_template, request, jsonify
import json
import difflib
import wikipedia

app = Flask(__name__)

# Load FAQ data from JSON
with open("data.json", "r") as file:
    faq_data = json.load(file)


def wiki_search(query):
    """Search Wikipedia and return a short summary."""
    try:
        result = wikipedia.summary(query, sentences=2)
        return result
    except:
        return None


def get_response(user_input):
    user_input = user_input.lower()

    # STEP 1 — Try matching FAQ (JSON file)
    possible_matches = difflib.get_close_matches(user_input, faq_data.keys(), n=1, cutoff=0.5)

    if possible_matches:
        best_match = possible_matches[0]
        return faq_data[best_match]

    # STEP 2 — If no FAQ match → Search Wikipedia
    wiki_result = wiki_search(user_input)
    if wiki_result:
        return wiki_result

    # STEP 3 — If nothing matches
    return "Sorry, I don't have information about that. Please try asking something else."


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/get_response", methods=["POST"])
def respond():
    user_msg = request.form["message"]
    bot_reply = get_response(user_msg)
    return jsonify({"reply": bot_reply})


if __name__ == "__main__":
    wikipedia.set_lang("en")   # Use English Wikipedia
    app.run(debug=True)

```

---

### 📄 d:\pythonproject\app.py
*Saved at: 11/20/2025, 8:04:17 AM*

**[ADDED]**
```
1     from flask import Flask, render_template, request, jsonify
2     import json
3     import difflib
4     import wikipedia
5     
6     app = Flask(__name__)
7     
8     # Load FAQ data from JSON
9     with open("data.json", "r") as file:
10        faq_data = json.load(file)
11    
12    
13    def wiki_search(query):
14        """Search Wikipedia and return a short summary."""
15        try:
16            result = wikipedia.summary(query, sentences=2)
17            return result
18        except:
19            return None
20    
21    
22    def get_response(user_input):
23        user_input = user_input.lower()
24    
25        # STEP 1 — Try matching FAQ (JSON file)
26        possible_matches = difflib.get_close_matches(user_input, faq_data.keys(), n=1, cutoff=0.5)
27    
28        if possible_matches:
29            best_match = possible_matches[0]
30            return faq_data[best_match]
31    
32        # STEP 2 — If no FAQ match → Search Wikipedia
33        wiki_result = wiki_search(user_input)
34        if wiki_result:
35            return wiki_result
36    
37        # STEP 3 — If nothing matches
38        return "Sorry, I don't have information about that. Please try asking something else."
39    
40    
41    @app.route("/")
42    def index():
43        return render_template("index.html")
44    
45    
46    @app.route("/get_response", methods=["POST"])
47    def respond():
48        user_msg = request.form["message"]
49        bot_reply = get_response(user_msg)
50        return jsonify({"reply": bot_reply})
51    
52    
53    if __name__ == "__main__":
54        wikipedia.set_lang("en")   # Use English Wikipedia
55        app.run(debug=True)
```

---

### 📄 d:\pythonproject\app.py
*Saved at: 11/20/2025, 8:04:14 AM*

**[REMOVED]**
```
(from line ~1)
from flask import Flask, render_template, request, jsonify
import json
import difflib

app = Flask(__name__)

# Load FAQ data from JSON
with open("data.json", "r") as file:
    faq_data = json.load(file)

def get_response(user_input):
    user_input = user_input.lower()

    # Find closest matching question using difflib
    possible_matches = difflib.get_close_matches(user_input, faq_data.keys(), n=1, cutoff=0.5)

    if possible_matches:
        best_match = possible_matches[0]
        return faq_data[best_match]
    else:
        return "I'm not fully trained on this question. Please try asking something else."

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get_response", methods=["POST"])
def respond():
    user_msg = request.form["message"]
    bot_reply = get_response(user_msg)
    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)

```

---

### 📄 d:\pythonproject\app.py
*Saved at: 11/20/2025, 7:59:18 AM*

**[ADDED]**
```
1     from flask import Flask, render_template, request, jsonify
2     import json
3     import difflib
4     
5     app = Flask(__name__)
6     
7     # Load FAQ data from JSON
8     with open("data.json", "r") as file:
9         faq_data = json.load(file)
10    
11    def get_response(user_input):
12        user_input = user_input.lower()
13    
14        # Find closest matching question using difflib
15        possible_matches = difflib.get_close_matches(user_input, faq_data.keys(), n=1, cutoff=0.5)
16    
17        if possible_matches:
18            best_match = possible_matches[0]
19            return faq_data[best_match]
20        else:
21            return "I'm not fully trained on this question. Please try asking something else."
22    
23    @app.route("/")
24    def index():
25        return render_template("index.html")
26    
27    @app.route("/get_response", methods=["POST"])
28    def respond():
29        user_msg = request.form["message"]
30        bot_reply = get_response(user_msg)
31        return jsonify({"reply": bot_reply})
32    
33    if __name__ == "__main__":
34        app.run(debug=True)
```

---

### 📄 d:\pythonproject\data.json
*Saved at: 11/20/2025, 7:59:09 AM*

**[ADDED]**
```
1     {
2         "hi": "Hello! How can I assist you today?",
3         "hello": "Hi! Ask me anything.",
4         "what is your name": "I am SmartChat, your virtual assistant.",
5         "college timings": "Most colleges operate from 9:00 AM to 4:30 PM.",
6         "courses available": "Our institute offers MCA, BCA, BTech, and MBA programs.",
7         "admission process": "The admission process includes an entrance test followed by counseling.",
8         "python": "Python is a high-level programming language used for AI, ML, and Web Development.",
9         "web technology": "Web technology includes HTML, CSS, JavaScript, and backend frameworks.",
10        "fees details": "Fee structure depends on the course you choose. Contact admin for exact details.",
11        "library timings": "The library is open from 9:30 AM to 5:00 PM.",
12        "placement support": "Yes, placement training and mock interviews are provided."
13    }
```

---

### 📄 d:\pythonproject\templates\index.html
*Saved at: 11/20/2025, 7:58:14 AM*

**[ADDED]**
```
1     <!DOCTYPE html>
2     <html lang="en">
3     <head>
4         <meta charset="UTF-8">
5         <title>Smart FAQ Chatbot</title>
6         <link rel="stylesheet" href="/static/styles.css">
7     </head>
8     <body>
9     
10    <div class="chat-container">
11        <div class="chat-header">Smart FAQ Chatbot</div>
12    
13        <div id="chat-box" class="chat-box">
14            <!-- Messages appear here -->
15        </div>
16    
17        <div class="input-area">
18            <input id="user-input" type="text" placeholder="Type your message...">
19            <button onclick="sendMessage()">Send</button>
20        </div>
21    </div>
22    
23    <script src="/static/script.js"></script>
24    </body>
25    </html>
```

---

### 📄 d:\pythonproject\static\style.css
*Saved at: 11/20/2025, 7:58:04 AM*

**[ADDED]**
```
1     body {
2         font-family: Arial, sans-serif;
3         background: #e6e6e6;
4     }
5     
6     .chat-container {
7         width: 400px;
8         margin: 40px auto;
9         background: white;
10        border-radius: 15px;
11        box-shadow: 0 0 15px rgba(0,0,0,0.2);
12    }
13    
14    .chat-header {
15        background: #4CAF50;
16        color: white;
17        padding: 15px;
18        text-align: center;
19        font-size: 20px;
20        border-radius: 15px 15px 0 0;
21    }
22    
23    .chat-box {
24        height: 400px;
25        overflow-y: auto;
26        padding: 15px;
27    }
28    
29    .user-message, .bot-message {
30        max-width: 80%;
31        padding: 10px;
32        margin-bottom: 10px;
33        border-radius: 10px;
34        width: fit-content;
35    }
36    
37    .user-message {
38        background: #DCF8C6;
39        margin-left: auto;
40    }
41    
42    .bot-message {
43        background: #F1F0F0;
44        margin-right: auto;
45    }
46    
47    .input-area {
48        display: flex;
49        border-top: 1px solid #ccc;
50    }
51    
52    input {
53        flex: 1;
54        padding: 10px;
55        border: none;
56    }
57    
58    button {
59        width: 80px;
60        background: #4CAF50;
61        border: none;
62        color: white;
63        cursor: pointer;
64    }
65    
66    button:hover {
67        background: #45A049;
68    }
```

---

### 📄 d:\pythonproject\static\script.js
*Saved at: 11/20/2025, 7:57:53 AM*

**[ADDED]**
```
1     function sendMessage() {
2         let inputField = document.getElementById("user-input");
3         let message = inputField.value.trim();
4     
5         if (message === "") return;
6     
7         // Display user message
8         appendMessage(message, "user-message");
9     
10        inputField.value = "";
11    
12        // Display typing animation
13        appendMessage("Typing...", "bot-message", "typing");
14    
15        // Send message to backend
16        fetch("/get_response", {
17            method: "POST",
18            headers: { "Content-Type": "application/x-www-form-urlencoded" },
19            body: "message=" + message
20        })
21        .then(response => response.json())
22        .then(data => {
23            
24            // Remove typing animation
25            removeTyping();
26    
27            // Display actual reply
28            appendMessage(data.reply, "bot-message");
29        });
30    }
31    
32    // Add message to chat box
33    function appendMessage(text, className, id = null) {
34        let chatBox = document.getElementById("chat-box");
35    
36        let msg = document.createElement("div");
37        msg.className = className;
38        msg.textContent = text;
39    
40        if (id) msg.id = id;
41    
42        chatBox.appendChild(msg);
43        chatBox.scrollTop = chatBox.scrollHeight;
44    }
45    
46    // Remove typing message
47    function removeTyping() {
48        let typingMsg = document.getElementById("typing");
49        if (typingMsg) typingMsg.remove();
50    }
```

---

