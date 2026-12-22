// The fragment is the paper. Don't send it to the server or fetch a pasted URL.
const SkyLink=(()=>{
  'use strict';
  function sky(page,hash,view='all',start={}){
    const url=new URL(page);
    url.search='';
    if(start.ant!=null)url.searchParams.set('ant',start.ant);
    if(start.motion)url.searchParams.set('motion','on');
    if(view!=='all')url.searchParams.set('view',view);
    url.searchParams.set('freehand','');
    url.hash=hash;
    return url.href;
  }
  function fromPaper(page,hash){
    const url=new URL(page);
    const local=url.protocol==='file:' || /\/site\/freehand\//.test(url.pathname);
    return sky(new URL(local?'../../figures/ant-sky/offline/one-ant.html':'../sky/',url),hash);
  }
  function sibling(page,name){
    const url=new URL(page);
    if(url.pathname.endsWith('/offline/one-ant.html'))return new URL('../../../site/'+name+'/index.html',url);
    if(/\/figures\/(ant-sky|wells)\//.test(url.pathname))return new URL('../../site/'+name+'/index.html',url);
    const local=url.protocol==='file:'||url.pathname.includes('/site/');
    return new URL('../'+name+'/'+(local?'index.html':''),url);
  }
  function paper(page,hash){
    const back=sibling(page,'freehand');
    back.hash=hash;
    return back.href;
  }
  function wells(page,hash=null){
    const url=sibling(page,'wells');
    if(hash)return sky(url,hash);
    return url.href;
  }
  // Accept a pasted link, the fragment alone or the value of ?freehand=.
  // Only the position goes back into the address we give to the next reader.
  function fragment(text){
    const value=text.trim();
    const sep=value.indexOf('#');
    return '#'+(sep<0?value:value.slice(sep+1));
  }
  function read(page){
    const url=new URL(page);
    const value=url.searchParams.get('freehand');
    if(value!==null) return fragment(value.includes('#')?value:url.hash||value);
    // A whole, unescaped Freehand address after '?' has its own #.
    if(/^\?(?:https?:|file:)/i.test(url.search)||url.hash.startsWith('#1/'))
      return fragment(url.hash);
    return null;
  }
  return {sky,fromPaper,paper,wells,fragment,read};
})();
if(typeof module!=='undefined')module.exports=SkyLink;
