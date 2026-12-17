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
open('/Users/leann/Desktop/Ai/seeker-link/index.html','w',encoding='utf-8').write(src)
print('ok')
