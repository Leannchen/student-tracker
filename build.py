# 從 seeker-tracker/index.html 產生 GitHub 版：加上主畫面圖示與 manifest
import re,sys
src=open('/Users/leann/Desktop/Ai/seeker-tracker/index.html',encoding='utf-8').read()
tags='''<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="192x192" href="icon-192.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="robots" content="noindex">
'''
src=re.sub(r'<link rel="icon"[^>]*>\n?','',src,count=1)
assert '</title>' in src
src=src.replace('</title>','</title>\n'+tags,1)
# 通關碼鎖（只限本人）：通關碼記在 hub/通關碼.txt
GATE_HEAD='<style>html.gated body>*:not(#stgate){display:none!important}\n#stgate{display:none}html.gated #stgate{display:grid;place-items:center;min-height:100vh;padding:24px;background:#F6F1E8;font-family:"PingFang TC","Noto Sans TC",sans-serif;color:#2A2722}\n#stgate form{width:min(340px,100%);background:#FFFCF7;border:1px solid #E3DCD0;border-radius:20px;padding:22px;box-shadow:0 8px 22px rgba(42,39,34,.08)}\n#stgate h1{margin:0;font-size:1.2rem}#stgate p{margin:4px 0 14px;color:#6F6A62;font-size:.9rem}\n#stgate input{width:100%;font:inherit;font-size:16px;padding:12px 14px;border:1px solid #E3DCD0;border-radius:12px;background:#fff;box-sizing:border-box}\n#stgate button{margin-top:12px;width:100%;min-height:44px;border:0;border-radius:12px;background:#4F6548;color:#fff;font:inherit;font-size:1rem;cursor:pointer}\n#stgate .err{color:#A2412F;min-height:1.3em;margin:6px 0 0}</style>\n<script>(function(){var V="293107ba0eef7c07b7e627f927ff5c444cf1848050701336019233fb7274389d";try{if(localStorage.getItem("st-gate")===V)return}catch(e){}document.documentElement.classList.add("gated")})()</script>\n'
GATE_BODY='<div id="stgate"><form id="stform"><h1>學員進程交通進度</h1><p>只限本人使用，請輸入通關碼。</p>\n<input id="stpw" type="password" autocomplete="current-password" aria-label="通關碼" placeholder="通關碼"><p class="err" id="sterr" role="alert"></p>\n<button type="submit">進入</button></form></div>\n<script>(function(){var G={"salt": "984ab5eeeee090fc4f1ade0a25ae7fff", "it": 200000, "ver": "293107ba0eef7c07b7e627f927ff5c444cf1848050701336019233fb7274389d"};function hx(h){return new Uint8Array(h.match(/../g).map(function(x){return parseInt(x,16)}))}\ndocument.getElementById("stform").addEventListener("submit",async function(e){e.preventDefault();var err=document.getElementById("sterr");err.textContent="確認中…";\ntry{var k=await crypto.subtle.importKey("raw",new TextEncoder().encode(document.getElementById("stpw").value.trim().toLowerCase()),"PBKDF2",false,["deriveBits"]);\nvar b=new Uint8Array(await crypto.subtle.deriveBits({name:"PBKDF2",hash:"SHA-256",salt:hx(G.salt),iterations:G.it},k,256));\nvar h=Array.from(b).map(function(x){return x.toString(16).padStart(2,"0")}).join("");\nif(h!==G.ver){err.textContent="通關碼不對，請再試一次。";return}\ntry{localStorage.setItem("st-gate",G.ver)}catch(e){}document.documentElement.classList.remove("gated");err.textContent=""}catch(x){err.textContent="這個瀏覽器無法驗證，請換 Safari 或 Chrome。"}})})()</script>\n'
# 通關碼已關閉（使用者 2026-12-17 要求）；要再開，把下面三行的註解拿掉
# src=src.replace('</title>','</title>\n'+GATE_HEAD,1)
# src=src.replace('<body>','<body>\n'+GATE_BODY,1)
open('/Users/leann/Desktop/Ai/seeker-link/index.html','w',encoding='utf-8').write(src)
print('ok')
