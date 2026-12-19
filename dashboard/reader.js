'use strict';
/* Offline Markdown reader: read.html?doc=lessons/week_01/README.md (old #path links still work)
   Text comes from docs.js (built by tools/build_course_home.py) because browsers
   block reading local files from file:// pages. All text is escaped before display. */
(()=>{
const $=id=>document.getElementById(id);
const files=new Set(DOCS.files), docs=DOCS.docs;
const esc=s=>s.replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const slug=s=>s.toLowerCase().replace(/<[^>]+>/g,'').replace(/&[a-z#0-9]+;/g,'').replace(/[^\w\s-]/g,'').trim().replace(/\s+/g,'-');

function resolve(base,target){
  const parts=base.split('/');parts.pop();
  for(const seg of target.split('/')){
    if(seg==='..')parts.pop();else if(seg&&seg!=='.')parts.push(seg);
  }
  return parts.join('/');
}
let current='';
function linkHref(target){
  if(/^(https?:|mailto:)/i.test(target))return {href:target,external:true};
  if(/^[a-z]+:/i.test(target))return null; // no javascript:, file: and the like
  if(target.startsWith('#'))return {href:target};
  const [path,frag]=target.split('#');
  const full=resolve(current,decodeURI(path));
  const missing=!files.has(full)&&!/\/$/.test(path);
  if(full.endsWith('.md'))return {href:'read.html?doc='+encodeURI(full)+(frag?'#'+frag:''),missing};
  if(/^lessons\/.+\.py$/.test(full))return {href:'code.html?file='+encodeURI(full),missing};
  return {href:full+(frag?'#'+frag:''),missing};
}
function inline(text){
  const codes=[];
  let s=text.replace(/`([^`]+)`/g,(_,c)=>{codes.push(c);return '\u0000'+(codes.length-1)+'\u0000';});
  s=esc(s);
  s=s.replace(/\[([^\]]+)\]\(([^)\s]+)(?:\s+&quot;[^&]*&quot;)?\)/g,(m,label,url)=>{
    const raw=url.replace(/&amp;/g,'&');
    const t=linkHref(raw);if(!t)return label;
    if(t.missing)return '<span class="missing" title="Not in this copy of the course yet">'+label+'</span>';
    return '<a href="'+esc(t.href)+'"'+(t.external?' target="_blank" rel="noopener"':'')+'>'+label+'</a>';
  });
  s=s.replace(/\*\*([^*]+)\*\*/g,'<strong>$1</strong>').replace(/(^|[^\w*])\*([^*\s][^*]*)\*(?!\w)/g,'$1<em>$2</em>').replace(/(^|\W)_([^_\s][^_]*)_(?!\w)/g,'$1<em>$2</em>');
  s=s.replace(/\u0000(\d+)\u0000/g,(_,i)=>{
    const code=codes[+i];
    // Turn `file.html` style references to real course files into links.
    if(/^[\w./-]+\.(html|md|py)$/.test(code)){const t=linkHref(code);if(t&&!t.missing&&!t.external)return '<a href="'+esc(t.href)+'"><code>'+esc(code)+'</code></a>';}
    return '<code>'+esc(code)+'</code>';
  });
  return s;
}
function render(md){
  const lines=md.replace(/\r/g,'').split('\n');
  const out=[];let i=0;const heads=[];
  const isTable=j=>/^\s*\|/.test(lines[j]||'')&&/^\s*\|?\s*:?-{2,}/.test(lines[j+1]||'');
  const cells=l=>l.trim().replace(/^\||\|$/g,'').split(/(?<!\\)\|/).map(c=>c.trim());
  while(i<lines.length){
    const line=lines[i];
    let m;
    if(/^\s*```/.test(line)){
      const lang=line.trim().slice(3).trim();const buf=[];i++;
      while(i<lines.length&&!/^\s*```/.test(lines[i]))buf.push(lines[i++]);
      i++;out.push('<pre data-lang="'+esc(lang)+'"><code>'+esc(buf.join('\n'))+'</code></pre>');continue;
    }
    if((m=/^(#{1,4})\s+(.*)$/.exec(line))){
      const level=m[1].length, html=inline(m[2]);let id=slug(html)||'section';
      while(heads.some(h=>h.id===id))id+='-';
      if(level<=3&&level>1)heads.push({id,level,text:m[2].replace(/[*`]/g,'').replace(/\[([^\]]+)\]\([^)]*\)/g,'$1')});
      out.push('<h'+level+' id="'+id+'">'+html+'</h'+level+'>');i++;continue;
    }
    if(/^\s*(---|\*\*\*|___)\s*$/.test(line)){out.push('<hr>');i++;continue;}
    if(isTable(i)){
      const head=cells(lines[i]);i+=2;const body=[];
      while(i<lines.length&&/^\s*\|/.test(lines[i]))body.push(cells(lines[i++]));
      out.push('<table><thead><tr>'+head.map(c=>'<th>'+inline(c)+'</th>').join('')+'</tr></thead><tbody>'+
        body.map(r=>'<tr>'+r.map(c=>'<td>'+inline(c)+'</td>').join('')+'</tr>').join('')+'</tbody></table>');continue;
    }
    if(/^>\s?/.test(line)){
      const buf=[];while(i<lines.length&&/^>\s?/.test(lines[i]))buf.push(lines[i++].replace(/^>\s?/,''));
      out.push('<blockquote>'+render(buf.join('\n')).html+'</blockquote>');continue;
    }
    if(/^\s*([-*+]|\d+[.)])\s+/.test(line)){
      // Lists, with nesting by indentation.
      const stack=[];let html='';
      while(i<lines.length){
        const l=lines[i];
        const item=/^(\s*)([-*+]|\d+[.)])\s+(.*)$/.exec(l);
        if(item){
          const indent=item[1].length, ordered=/\d/.test(item[2]);
          while(stack.length&&indent<stack.at(-1).indent){html+='</li></'+stack.pop().tag+'>';}
          if(!stack.length||indent>stack.at(-1).indent){const tag=ordered?'ol':'ul';stack.push({indent,tag});html+='<'+tag+'>';}
          else html+='</li>';
          let text=item[3];i++;
          while(i<lines.length&&lines[i].trim()&&!/^\s*([-*+]|\d+[.)])\s+/.test(lines[i])&&/^\s/.test(lines[i])&&!/^\s*```/.test(lines[i]))text+=' '+lines[i++].trim();
          const box=/^\[( |x)\]\s+(.*)$/i.exec(text);
          html+='<li>'+(box?(box[1]===' '?'☐ ':'☑ ')+inline(box[2]):inline(text));
          continue;
        }
        if(!l.trim()&&/^\s*([-*+]|\d+[.)])\s+/.test(lines[i+1]||'')){i++;continue;}
        if(l.trim()&&/^\s+/.test(l)&&stack.length){html+=' '+inline(l.trim());i++;continue;}
        break;
      }
      while(stack.length)html+='</li></'+stack.pop().tag+'>';
      out.push(html);continue;
    }
    if(!line.trim()){i++;continue;}
    const buf=[line];i++;
    while(i<lines.length&&lines[i].trim()&&!/^(#{1,4}\s|\s*```|>|\s*([-*+]|\d+[.)])\s+|\s*\|)/.test(lines[i]))buf.push(lines[i++]);
    out.push('<p>'+inline(buf.map(s=>s.trim()).join(' ')).replace(/ {2,}/g,' ')+'</p>');
  }
  return {html:out.join('\n'),heads};
}

/* Reading order for the pager: start page, syllabus, pack guides, then stage guides. */
const order=['START_HERE.md','SYLLABUS.md',...[...files].filter(f=>/^lessons\/week_\d+\/README\.md$/.test(f)).sort()];

function show(){
  // ?doc=path#heading, or the older #path#heading form.
  const query=new URLSearchParams(location.search).get('doc');
  const hash=decodeURIComponent(location.hash.slice(1));
  const legacy=!query&&/\.md(#|$)/.test(hash);
  const [path,frag]=query?[query,hash]:legacy?hash.split('#'):['',hash];
  current=path&&docs[path]!==undefined?path:'START_HERE.md';
  const known=docs[current]!==undefined;
  const {html,heads}=known?render(docs[current]):{html:'<h1>Page not found</h1><p>This page is not in this copy of the course.</p>',heads:[]};
  $('doc').innerHTML=html;
  const h1=$('doc').querySelector('h1');
  document.title=(h1?h1.textContent:current)+' · Python University';
  // Copy buttons on code blocks.
  $('doc').querySelectorAll('pre').forEach(pre=>{
    const code=pre.textContent,b=document.createElement('button');b.type='button';b.textContent='Copy';
    b.onclick=()=>navigator.clipboard.writeText(code).then(()=>{b.textContent='Copied';setTimeout(()=>b.textContent='Copy',1500);},()=>{b.textContent='Select and copy';});
    pre.append(b);
  });
  // Breadcrumbs
  const crumbs=$('crumbs');crumbs.replaceChildren();
  const add=(text,link)=>{if(crumbs.childNodes.length)crumbs.append(' / ');const n=link?document.createElement('a'):document.createElement('span');n.textContent=text;if(link)n.href=link;crumbs.append(n);};
  add('Course home','index.html');
  const pack=/lessons\/week_(\d+)\//.exec(current), stage=/lessons\/stage_0(\d)\//.exec(current);
  if(pack){add('Pack '+(+pack[1])+' · '+COURSE.names[+pack[1]-1],'index.html#map');}
  if(stage){add('Stage '+stage[1],'index.html#map');}
  add(current.split('/').pop());
  // Table of contents
  $('toc').replaceChildren(...heads.map(h=>{const a=document.createElement('a');a.href='#'+h.id;a.textContent=h.text;if(h.level===3)a.style.paddingLeft='24px';a.dataset.id=h.id;return a;}));
  $('toc').parentElement.hidden=heads.length<2;
  // Pager
  const at=order.indexOf(current);$('pager').replaceChildren();
  const pageLink=(p,text)=>{const a=document.createElement('a');a.className='button ghost';a.href='read.html?doc='+encodeURI(p);a.textContent=text;return a;};
  if(at>0)$('pager').append(pageLink(order[at-1],'← '+nameOf(order[at-1])));else $('pager').append(document.createElement('span'));
  if(at>=0&&at<order.length-1)$('pager').append(pageLink(order[at+1],nameOf(order[at+1])+' →'));
  $('raw').href=current;
  if(frag){const t=document.getElementById(frag);if(t){t.scrollIntoView();return;}}
  window.scrollTo(0,0);
}
function nameOf(p){
  const m=/week_(\d+)/.exec(p);if(m)return 'Pack '+(+m[1])+' guide';
  return {'START_HERE.md':'Start here','SYLLABUS.md':'Syllabus'}[p]||p;
}
// Highlight the section being read.
addEventListener('scroll',()=>{
  let active=null;
  $('doc').querySelectorAll('h2,h3').forEach(h=>{if(h.getBoundingClientRect().top<120)active=h.id;});
  $('toc').querySelectorAll('a').forEach(a=>a.classList.toggle('active',a.dataset.id===active));
},{passive:true});
addEventListener('hashchange',()=>{if(/\.md(#|$)/.test(location.hash))show();});
show();
})();
