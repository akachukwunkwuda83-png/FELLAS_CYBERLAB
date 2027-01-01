from pathlib import Path

tools = {
    "fellas_url_safety.html": """
<h1>URL SAFETY</h1>
<p>Check suspicious links before opening them.</p>
<input id="url" placeholder="Enter URL to inspect">
<button onclick="check()">CHECK URL</button>
<pre id="result"></pre>
<script>
function check(){
let u=document.getElementById('url').value.trim();
let r=document.getElementById('result');
try{
let x=new URL(u);
let warnings=[];
if(x.protocol!=='https:')warnings.push('Not using HTTPS');
if(x.username||x.password)warnings.push('Contains embedded credentials');
if(x.hostname.includes('xn--'))warnings.push('Internationalized domain name');
r.textContent=warnings.length?'Warnings: '+warnings.join(', '):'No basic URL-format warning detected. This does not prove the site is safe.';
}catch(e){r.textContent='Invalid URL format.';}
}
</script>
""",
    "fellas_hash_generator.html": """
<h1>HASH GENERATOR</h1>
<p>Generate SHA-256 hashes locally.</p>
<textarea id="input" placeholder="Enter text"></textarea>
<button onclick="generate()">GENERATE SHA-256</button>
<pre id="result"></pre>
<script>
async function generate(){
let data=new TextEncoder().encode(document.getElementById('input').value);
let hash=await crypto.subtle.digest('SHA-256',data);
document.getElementById('result').textContent=
Array.from(new Uint8Array(hash)).map(b=>b.toString(16).padStart(2,'0')).join('');
}
</script>
""",
    "fellas_device_audit.html": """
<h1>DEVICE AUDIT</h1>
<p>View basic browser and device information.</p>
<button onclick="audit()">RUN AUDIT</button>
<pre id="result"></pre>
<script>
function audit(){
document.getElementById('result').textContent=
'Platform: '+navigator.platform+
'\\nBrowser: '+navigator.userAgent+
'\\nLanguage: '+navigator.language+
'\\nScreen: '+screen.width+' x '+screen.height+
'\\nOnline: '+navigator.onLine;
}
</script>
"""
}

template = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Fellas CyberLab</title>
<style>
body{background:#080d18;color:#00d9ff;font-family:Arial;padding:25px}
input,textarea{display:block;width:95%;padding:12px;margin:15px 0;background:#101c2c;color:white;border:1px solid #00d9ff}
button{padding:12px 20px;background:#00bde8;color:#00101a;border:0;font-weight:bold}
pre{white-space:pre-wrap;overflow-wrap:anywhere;color:#fff}
footer{margin-top:50px;text-align:center;font-size:12px}
</style>
</head>
<body>
<header><h2>FELLAS CYBERLAB GLOBAL</h2></header>
MAIN
<footer>FOUNDED BY FELLAS | LEARN • BUILD • PROTECT</footer>
</body>
</html>
"""

for filename, content in tools.items():
    Path(filename).write_text(template.replace("MAIN", content.strip()))
    print("CREATED:", filename)

dashboard = Path("fellas_dashboard.html")
s = dashboard.read_text()

links = {
    "URL SAFETY": "fellas_url_safety.html",
    "HASH GENERATOR": "fellas_hash_generator.html",
    "DEVICE AUDIT": "fellas_device_audit.html"
}

for name, page in links.items():
    s = s.replace(
        f"showNotice('{name}')",
        f"location.href='{page}'"
    )

dashboard.write_text(s)
print("DASHBOARD UPDATED")
