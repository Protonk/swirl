// A local cut, even if the visitor pasted an entire URL. Paper.unpack owns
// the format, including the limits and the rule for seating a real guest.
const SkyPaper=(()=>{
  'use strict';
  const el=id=>document.getElementById(id);
  const dialog=el('paper'),input=el('address'),message=dialog.querySelector('.message');
  function parse(hash){
    const {field}=Paper.unpack(hash);
    if(!field.queue.length&&!field.tables.some(t=>t.guest))
      throw new Error('This paper has no lights. Draw a traveller or seat a guest in Freehand.');
    return field;
  }
  function open(error='',help=false){
    message.textContent=error;
    dialog.querySelector('details').open=help;
    dialog.showModal();
    if(help)dialog.querySelector('summary').focus();
    else input.focus();
  }
  function setup(){
    const original=new URL(location.href);
    original.search=original.hash='';
    el('original').href=original.href;
    el('example').href=SkyLink.sky(original,'#1/13.500/5.3.400,3.5.600/6,1');
    el('import').onclick=()=>open();
    dialog.querySelector('.close').onclick=()=>dialog.close();
    dialog.querySelector('form').onsubmit=e=>{
      e.preventDefault();
      const hash=SkyLink.fragment(input.value);
      try{parse(hash);}
      catch(error){message.textContent=error.message;input.focus();return;}
      dialog.close();
      location.href=SkyLink.sky(location.href,hash);
    };
    const hash=SkyLink.read(location.href);
    // A pasted second paper can have exactly the same path and query.
    // Let the browser do ordinary navigation for the original sky's footnote.
    window.addEventListener('hashchange',()=>{
      if(SkyLink.read(location.href)!==hash)location.reload();
    });
    if(hash===null)return;
    if(hash==='#'){open();return;}
    let field;
    try{field=parse(hash);}
    catch(error){open(error.message);return;}
    const source=Bottle.record(field);
    el('source').href=SkyLink.paper(location.href,hash);
    el('machine').hidden=false;
    document.body.classList.add('bottle');
    const note=document.querySelector('.note');
    document.title='A sky on the Klein bottle · Swirl';
    document.querySelector('h1').replaceChildren('A sky on the Klein bottle',note);
    note.removeAttribute('href');
    note.tabIndex=0;
    note.setAttribute('role','button');
    note.setAttribute('aria-label','How this paper makes a sky');
    note.querySelector('.preview span').textContent='Each light belongs to a slip. The oldest table sets the join. How the bottle works →';
    note.onclick=()=>open('',true);
    note.onkeydown=e=>{
      if(e.key==='Enter'||e.key===' '){e.preventDefault();open('',true);}
    };
    const share=el('share'),link=SkyLink.sky(location.href,hash);
    let timer;
    share.onclick=async()=>{
      try{
        await navigator.clipboard.writeText(link);
        share.textContent='Copied';
        clearTimeout(timer);
        timer=setTimeout(()=>{share.textContent='Copy sky';},1800);
      }catch{
        open('Copy this sky address.');
        input.value=link;
        input.select();
      }
    };
    return source;
  }
  function caption(source,phase){
    const {calls,word,still}=source.frame(Math.floor(phase));
    let text=calls?'Call '+calls+' · '+word:'Opening';
    if(word && String(word).length>10){
      const digits=String(word);
      text='Call '+calls+' · '+digits.slice(0,3)+'…'+digits.slice(-3);
    }
    if(still)text+=' · At rest';
    if(el('call').textContent!==text)el('call').textContent=text;
  }
  return {setup,caption};
})();
