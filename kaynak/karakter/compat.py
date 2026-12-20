import json,re,urllib.request,urllib.parse
def op(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'release-check'}),timeout=40).read().decode('utf-8','replace')
def t(f):
    try: f()
    except Exception as e: print('ERR',repr(e))
def a(): print('blender 5.3 files:',sorted(set(re.findall(r'blender-5\.3[\d.]*-windows-x64\.(?:zip|msi)',op('https://download.blender.org/release/Blender5.3/')))))
def c(r):
    print('##',r,'recent commits')
    for x in json.loads(op(f'https://api.github.com/repos/{r}/commits?per_page=40')):
        m=x['commit']['message'].split('\n')[0]
        if re.search(r'blender|5\.\d|compat|slotted|action|api',m,re.I): print('  ',x['commit']['author']['date'][:10],m[:130])
def i(r):
    print('##',r,'issues mentioning Blender 5')
    for x in json.loads(op('https://api.github.com/search/issues?per_page=12&sort=updated&q='+urllib.parse.quote(f'repo:{r} "blender 5"')))['items']: print('  ',x['state'],x['updated_at'][:10],x['title'][:120])
t(a)
for r in('Parik27/DragonFF','makehumancommunity/mpfb2'): t(lambda:c(r)); t(lambda:i(r))
