/* Filtering enhances the complete static directory; no network is needed. */
(()=>{
  'use strict';
  const form=document.getElementById('company-filters');
  if(!form)return;
  const query=document.getElementById('company-query');
  const group=document.getElementById('company-group');
  const count=document.getElementById('company-count');
  const empty=document.getElementById('company-empty');
  const emptyMessage=empty?.querySelector('[data-directory-empty-message]');
  const allGroups=empty?.querySelector('[data-directory-all-groups]');
  const fullGuide=empty?.querySelector('[data-full-guide-search]');
  const sections=[...document.querySelectorAll('.directory-section')];
  const handoffs='.directory-compare, .directory-source-link, .directory-company-heading h3 a, [data-full-guide-search]';
  const search=globalThis.S2SSearch;
  if(!search){document.documentElement.removeAttribute('data-page-enhancement');return;}
  const aliases=node=>{try{const value=JSON.parse(node.dataset.searchAliases||'[]');return Array.isArray(value)?value:[];}catch{return [];}};
  const cards=sections.map((section,order)=>({section,order,rows:[...section.querySelectorAll('[data-company]')].map((node,index)=>({node,index,compiled:search.compile({name:node.dataset.searchName||node.querySelector('.directory-company-heading a')?.textContent||'',aliases:aliases(node),text:node.dataset.search||node.textContent})}))}));
  const companies=cards.flatMap(({rows})=>rows.map(row=>row.compiled));
  const disclosures=new Map();
  for(const detail of document.querySelectorAll('.directory-company details, .directory-scope')){
    const company=detail.closest('[data-company]')?.dataset.company||'';
    disclosures.set(`${company}:${detail.className}`,detail);
  }
  const sectionParent=sections[0]?.parentNode,sectionAnchor=sections.at(-1)?.nextSibling;
  let displayedSearch;
  const read=savedQuery=>{
    const params=new URLSearchParams(location.search);
    query.value=savedQuery??params.get('q')??'';
    const selected=params.get('group')||'';group.value=[...group.options].some(option=>option.value===selected)?selected:'';
  };
  function filter(updateURL=true){
    const key=search.normalize(query.value);
    const {matches,company}=search.find(companies,key);
    const ranks=new Map(matches.map(({entry,rank})=>[entry,rank]));
    let visible=0;
    cards.forEach(entry=>{
      const {section,rows}=entry;let own=0;entry.best=Infinity;
      rows.forEach(row=>{
        const {node}=row;row.rank=ranks.get(row.compiled)??-1;
        const match=(!group.value||section.dataset.group===group.value)&&row.rank>=0;
        node.hidden=!match;
        if(match){own++;visible++;entry.best=Math.min(entry.best,row.rank);}
      });
      const list=section.querySelector('.directory-grid')||rows[0]?.node.parentNode;
      if(list) [...rows].sort((a,b)=>(key?a.rank-b.rank:0)||a.index-b.index).forEach(row=>list.append(row.node));
      section.hidden=own===0;
      section.querySelector('.directory-section-heading>span').textContent=`${own} ${own===1?'company':'companies'}`;
    });
    if(sectionParent) [...cards].sort((a,b)=>(key?a.best-b.best:0)||a.order-b.order).forEach(entry=>sectionParent.insertBefore(entry.section,sectionAnchor));
    count.textContent=`${visible} ${visible===1?'company':'companies'}${visible&&company?.close?' with a similar name':''}`;
    empty.hidden=visible!==0;
    const scoped=Boolean(group.value);
    if(emptyMessage)emptyMessage.textContent=scoped
      ?`No matches in ${group.selectedOptions[0].textContent}.`
      :'No companies match this search.';
    if(allGroups)allGroups.hidden=!scoped;
    if(fullGuide){
      fullGuide.hidden=scoped&&Boolean(allGroups);
      fullGuide.href='/?'+new URLSearchParams({search:query.value})+'#browse-guide';
    }
    if(updateURL){
      const url=new URL(location.href);
      if(query.value.trim())url.searchParams.set('q',query.value.trim());else url.searchParams.delete('q');
      if(group.value)url.searchParams.set('group',group.value);else url.searchParams.delete('group');
      const state={...history.state};
      delete state.directoryReturn;
      try{history.replaceState(state,'',url);}catch{}
    }
    displayedSearch=location.search;
  }

  document.addEventListener('click',event=>{
    const link=event.target.closest?.('a[href]');
    if(!link||!event.isTrusted||event.defaultPrevented||event.button!==0||event.ctrlKey||event.metaKey||
      event.shiftKey||event.altKey||link.hasAttribute('download')||(link.target&&link.target.toLowerCase()!=='_self')||
      link.href.split('#')[0]===location.href.split('#')[0])return;
    const {directoryReturn,...state}=history.state||{};
    if(link.matches(handoffs)){
      const openDisclosures=[...disclosures].filter(([,detail])=>detail.open).map(([key])=>key);
      state.directoryReturn={page:location.href,href:link.href,query:query.value,top:link.getBoundingClientRect().top,
        openDisclosures,entry:window.S2SNativeHandoff?.begin(link.href,event)};
    }else if(!directoryReturn)return;
    try{history.replaceState(state,'');}catch{}
  });

  const activation=window.navigation?.activation;
  const fromIndex=activation?.from?.index;
  const goingForward=fromIndex>=0&&fromIndex<=activation.entry?.index;
  const saved=history.state?.directoryReturn;
  const backForward=performance.getEntriesByType('navigation')[0]?.type==='back_forward';
  const revisiting=saved?.page===location.href&&backForward;
  const guideQuery=history.state?.s2sHomeSearchReturn?.directoryQuery;
  const restoredGuideQuery=backForward&&typeof guideQuery==='string'?guideQuery:undefined;
  const returning=revisiting&&
    (window.navigation?!goingForward:window.S2SNativeHandoff?.returnedFrom(saved.entry));
  if(returning){
    const restoration=new AbortController();
    const {signal}=restoration;
    const stop=()=>restoration.abort();
    const stillReturning=()=>location.href===saved.page&&history.state?.directoryReturn?.href===saved.href;
    for(const type of ['wheel','keydown','touchstart','touchmove','pointerdown']){
      window.addEventListener(type,event=>{if(event.isTrusted)stop();},{capture:true,passive:true,signal});
    }
    window.addEventListener('pagehide',stop,{once:true,signal});
    window.addEventListener('pageshow',event=>{
      if(event.persisted){stop();return;}
      requestAnimationFrame(()=>{
        if(signal.aborted)return;
        if(document.activeElement!==document.body||!stillReturning()){stop();return;}
        const link=[...document.querySelectorAll(handoffs)].find(link=>link.href===saved.href&&!link.closest('[hidden]'));
        if(!link){stop();return;}
        for(const key of saved.openDisclosures||[]){
          const detail=disclosures.get(key);
          if(detail)detail.open=true;
        }
        function restorePosition(){
          const bounds=link.getBoundingClientRect();
          const headerBottom=Math.max(0,document.querySelector('.site-header')?.getBoundingClientRect().bottom||0);
          if(saved.top>=headerBottom&&saved.top+bounds.height<=innerHeight){
            scrollBy({top:bounds.top-saved.top,behavior:'instant'});
          }else link.scrollIntoView({block:'center',behavior:'instant'});
        }
        link.focus({preventScroll:true});
        restorePosition();

        // WebKit can restore history scroll after the opener has already been positioned.
        const restoredScroll=scrollY;
        window.addEventListener('scroll',()=>{
          if(signal.aborted)return;
          if(document.activeElement!==link||!stillReturning()||link.closest('[hidden]')){stop();return;}
          if(Math.abs(scrollY-restoredScroll)<1)return;
          stop();
          restorePosition();
        },{passive:true,signal});
        setTimeout(stop,250);
      });
    },{once:true,signal});
  }

  form.addEventListener('submit',event=>event.preventDefault());
  query.addEventListener('input',()=>filter());
  group.addEventListener('change',()=>filter());
  allGroups?.addEventListener('click',()=>{group.value='';filter();query.focus();});
  form.addEventListener('reset',event=>{event.preventDefault();query.value='';group.value='';filter();query.focus();});
  window.addEventListener('popstate',()=>{
    if(displayedSearch!==location.search){read();filter(false);}
  });
  read(revisiting?saved.query:restoredGuideQuery);filter(false);form.hidden=false;
  document.documentElement.removeAttribute('data-page-enhancement');
  const jumps=document.querySelector('.directory-groups');
  if(jumps)jumps.hidden=true;
})();
