#!/usr/bin/env python3
"""Build the standalone, illustrated reader from the original source files."""
from pathlib import Path
from html import escape
import base64
import json
import re
import argparse

ROOT=Path(__file__).resolve().parent

def datauri(path):
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")

def paragraph(s):
    e=escape(s)
    e=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',e)
    cls=' class="scene-break"' if s.strip()=='……' else (' class="end-mark"' if s.strip()=='**（全书完）**' else '')
    return f'<p{cls}>{e}</p>'

def build(out):
    chapters=[]
    for i in range(1,18):
        content=(ROOT/'manuscript'/f'{i:02}.md').read_text(encoding='utf-8')
        heading, body=content.split('\n',1)
        number, title=re.match(r'^#\s+(第.+?章)\s+(.+?)\s*$',heading).groups()
        paras=re.split(r'\n\s*\n',body.strip())
        chapters.append(dict(i=i,key=f'chapter-{i:02}',number=number,title=title,
                        paragraphs=[p for p in paras if p.strip()],content=content,
                        image=datauri(ROOT/'assets'/f'{i:02}.png')))
    toc=''.join(f'<a class="toc-item" href="#{c["key"]}"><span>{escape(c["number"])}</span><b>{escape(c["title"])}</b><span class="toc-arrow" aria-hidden="true">›</span></a>' for c in chapters)
    rail=''.join(f'<a href="#{c["key"]}" data-chapter="{c["i"]}"><span>{escape(c["number"])}</span><b>{escape(c["title"])}</b></a>' for c in chapters)
    articles=[]
    for c in chapters:
        i=c['i']
        prev=f'<a class="page-link" href="#{chapters[i-2]["key"]}"><small>上一章</small>{escape(chapters[i-2]["title"])}</a>' if i>1 else '<a class="page-link" href="#contents"><small>返回</small>目录</a>'
        nxt=f'<a class="page-link next" href="#{chapters[i]["key"]}"><small>下一章</small>{escape(chapters[i]["title"])}　→</a>' if i<17 else '<a class="page-link next" href="#contents"><small>全书完</small>返回目录　→</a>'
        paras='\n'.join(paragraph(p) for p in c['paragraphs'])
        articles.append(f"""<article id="{c['key']}" class="chapter" data-index="{i}">
<header class="chapter-head"><p class="chapter-number">{escape(c['number'])}</p><h1 tabindex="-1">{escape(c['title'])}</h1>
<img class="chapter-art" src="{c['image']}" alt="{escape(c['title'])} 章首插画" width="384" height="256" decoding="async">
</header>
<div class="prose">{paras}</div>
<nav class="page-nav" aria-label="章节导航">{prev}{nxt}</nav>
</article>""")
    count=sum(len(re.findall(r'[\u3400-\u9fff]',c['content'])) for c in chapters)
    template=(ROOT/'site'/'template.html').read_text(encoding='utf-8')
    substitutions={'@@COVER@@':datauri(ROOT/'assets'/'cover.png'),'@@TOC@@':toc,'@@RAIL@@':rail,'@@ARTICLES@@':'\n'.join(articles),'@@COUNT@@':f'{count/10000:.1f}','@@OPTIONS@@':''.join(f'<option value="{c["key"]}">{escape(c["number"])}　{escape(c["title"])}</option>' for c in chapters)}
    for k,v in substitutions.items():
        assert template.count(k)==1,k
        template=template.replace(k,v)
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(template,encoding='utf-8')
    print(f'{len(chapters)} chapters; {count} Chinese characters; {out} ({out.stat().st_size:,} bytes)')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--output',type=Path,default=ROOT/'index.html')
    build(p.parse_args().output)
