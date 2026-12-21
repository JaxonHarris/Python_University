'use strict';
/* Markdown for the dashboard (course guides, projects, keys). Adapted from
   dashboard/reader.js. Every piece of text is escaped before display. Links to
   course files carry data-open="<path>" so the dashboard opens them itself. */
(function(){
const PU=window.PU=window.PU||{};
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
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
  if(/^https?:/i.test(target))return {href:target,external:true};
  if(/^[a-z]+:/i.test(target))return null;
  if(target.startsWith('#'))return {href:target};
  const [path,frag]=target.split('#');
  return {href:'#',open:resolve(current,decodeURI(path))+(frag?'#'+frag:'')};
}
function inline(text){
  const codes=[];
  let s=text.replace(/`([^`]+)`/g,(_,c)=>{codes.push(c);return '\u0000'+(codes.length-1)+'\u0000';});
  s=esc(s);
  s=s.replace(/\[([^\]]+)\]\(([^)\s]+)(?:\s+&quot;[^&]*&quot;)?\)/g,(m,label,url)=>{
    const raw=url.replace(/&amp;/g,'&');
    const t=linkHref(raw);if(!t)return label;
    if(t.open)return '<a href="#" data-open="'+esc(t.open)+'">'+label+'</a>';
    return '<a href="'+esc(t.href)+'"'+(t.external?' target="_blank" rel="noopener"':'')+'>'+label+'</a>';
  });
  s=s.replace(/\*\*([^*]+)\*\*/g,'<strong>$1</strong>').replace(/(^|[^\w*])\*([^*\s][^*]*)\*(?!\w)/g,'$1<em>$2</em>').replace(/(^|\W)_([^_\s][^_]*)_(?!\w)/g,'$1<em>$2</em>');
  s=s.replace(/\u0000(\d+)\u0000/g,(_,i)=>{
    const code=codes[+i];
    // Turn `file.html` style references to real course files into links.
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

PU.md={render:(md,base)=>{current=base||'';return render(md).html;},esc};
})();
