/* Site menus, global search and footer. Loaded after source-updates.js and before initialize(). */

// Global search over companies, business groups, products, paid work listings and pages.
// The index is built from the validated deferred search context on first use.
const SITE_SEARCH_GROUPS={company:['Companies',5],group:['Business groups',2],work:['Paid work',5],product:['Products',3],page:['Pages',3]};
const SITE_SEARCH_SUGGESTED=['scale_ai','mercor','surge_ai','labelbox'];
const SITE_SEARCH_HISTORY='s2sExploreSearchReturn';
const SITE_SEARCH_FRAGMENT_OWNER='s2sExploreSearchFragmentOwner';
let siteSearchEntries=null,siteSearchItems=[],siteSearchActive=-1,siteSearchStatusTimer=0,siteSearchGeneration=0,siteSearchReturn=null;
let siteSearchDocumentPosition=null;
const siteSearchFragmentDestinations=new Map();
let pendingSiteSearchFragment=null;
const siteSearchTools=globalThis.S2SSearch;
const siteSearchFold=v=>String(v??'').normalize('NFKD').replace(/\p{M}+/gu,'').toLowerCase();
const siteSearchWords=v=>siteSearchFold(Array.isArray(v)?v.join(' '):v).match(/[\p{L}\p{N}]+(?:\+\+|#)?/gu)||[];
// "Outlier (contributor brand)" is matched as "Outlier"; the note stays with it in the result.
function siteSearchAlias(value){const m=String(value).match(/^(.+?)\s*\((.+)\)$/);return m?{name:m[1],note:m[2]}:{name:String(value),note:''};}
function siteSearchPages(){
 const work=typeof w4DiscoveryGroups==='function'?w4DiscoveryGroups(workRouteRows()):{named:[],programs:[]};
 return [
  ['home','Home','','front page start','/'],
  ['market','Market overview','Revenue and growth charts','charts market overview','#market',['Market']],
  ['company-directory','Companies','Current company directory','index directory firms startups organizations organisations','/companies/'],
  ['companies','Historical company comparisons',`Compare ${DATA.companies.length} profiles`,'historical companies comparisons'],
  ['work','Paid work',`${w4Count(work.named.length,'named listing','named listings')} · ${w4Count(work.programs.length,'network or program','networks and programs')}`,'jobs gigs hiring careers contract contractor freelance hourly pay earn'],
  ['compare','Compare','Put up to three companies side by side','versus vs comparison'],
  ['method','Method','How each figure is checked and graded','methodology sources evidence research'],
  ['labels','What the labels mean','Evidence labels and confidence grades','grades confidence rubric'],
  ['about','About the publisher','Who publishes this guide, and the disclosure','contact publisher musa ozdem email disclosure removal privacy'],
  ['corrections','Request a correction','Tell us when a figure or listing is wrong','corrections error mistake wrong fix report'],
  ['downloads','Download the data','JSON, CSV and SQLite files','downloads csv json sqlite dataset export license reuse'],
  ['venture','The publisher’s proposed AI lab','The publisher’s proposal, separate from the research','venture neolab investor pitch proposal']
 ].map(([id,name,meta,keys,href,aliases=[]])=>({type:'page',id,name,meta,keys:keys.split(' '),aliases:aliases.map(siteSearchAlias),href:href||'#'+id})).concat(
  [...(window.SEARCH_INDEX?.researchSearchEntries||[]),...(window.SEARCH_INDEX?.sitePages||[])].map(entry=>({
   type:entry.kind==='company'?'company':'page',id:entry.url,name:entry.title,
   meta:(entry.kind==='paper'?(entry.recordKind==='paper_version'?'Paper version · ':'Paper · '):entry.kind==='company'?'Company profile · ':'')+entry.summary,
   keys:entry.keywords||[],aliases:(entry.aliases||[]).map(siteSearchAlias),
   href:entry.url.replace(/^\/explore\/(?=#)/,''),site:entry.kind==='site',recordKind:entry.recordKind,identifiers:siteSearchTools?.identifiers(entry.identifiers)||[]
  }))
 );
}
function siteSearchIndex(){
 if(typeof window.ensureSearchContext==='function'&&!window.SEARCH_INDEX)throw new Error('Global search context is not ready');
 if(siteSearchEntries)return siteSearchEntries;
 const rows=[],aliasesOf=c=>(c.aliases||[]).map(siteSearchAlias);
 for(const c of DATA.companies){const key=modelGroup(c.id);rows.push({type:'company',id:c.id,company:c.id,name:c.name,aliases:aliasesOf(c),ctx:[groupLabel(key),key],text:[c.description,modelFor(c.id),...(c.categories||[])],meta:groupLabel(key),href:'#company/'+c.id});}
 for(const [key,ids] of Object.entries(MODEL_GROUPS))rows.push({type:'group',id:groupSlug(key),name:groupLabel(key),aliases:[{name:key,note:''}],meta:`${ids.length} ${ids.length===1?'company':'companies'}`,href:'#companies/'+groupSlug(key)});
 for(const c of DATA.companies)for(const p of typeof profileProducts==='function'?profileProducts(c.id):[])rows.push({type:'product',id:c.id+'/'+p.name,company:c.id,product:p.name,name:p.name,aliases:[...(p.aliases||[]),typeof publicOfferingName==='function'?publicOfferingName(p.name):''].filter(Boolean).map(siteSearchAlias),ctx:[c.name],text:[p.description,p.kind],meta:'From '+c.name,href:`#company/${c.id}/products`});
 for(const r of typeof workRouteRows==='function'?workRouteRows():[]){const c=companies[r.company_id];if(!c)continue;
  const pay=typeof w4Pay==='function'?w4Pay(r):r.pay_label,place=typeof w4Location==='function'?w4Location(r):r.geography,status=typeof w4Status==='function'?w4Status(r):'';
  rows.push({type:'work',id:r.id,company:c.id,name:r.role,ctx:[c.name,...aliasesOf(c).map(a=>a.name),r.group,r.geography,r.pay_label],text:[r.summary,r.hours,...(r.requirements||[])],meta:[c.name,pay,place].filter(Boolean).join(' · '),badge:status,order:WORK_ROUTE_ORDER[r.status]??10,href:`#company/${c.id}/work`});}
 rows.push(...siteSearchPages());
 return siteSearchEntries=rows.map(row=>{
  const name=siteSearchWords(row.name),aliases=(row.aliases||[]).map(a=>siteSearchWords(a.name)).filter(w=>w.length),keys=siteSearchWords(row.keys||[]),core=[...name,...aliases.flat(),...keys,...siteSearchWords(row.ctx||[])];
  return Object.assign(row,{nameKey:name.join(' '),nameWords:name,aliasKeys:aliases.map(w=>w.join(' ')),labelWords:[...name,...aliases.flat(),...keys],keyWords:keys,coreWords:core,allWords:[...core,...siteSearchWords(row.text||[])]});
 });
}
// Lower is better: 0 exact name or alias, 1 name starts with the query, 2 an alias or page keyword starts with it,
// 3 every word starts a word of the name, 4 of the name, aliases or context, 5 of anything in the entry.
function siteSearchRank(e,tokens,key){
 const has=words=>tokens.every(t=>words.some(w=>w.startsWith(t)));
 if(e.nameKey===key||e.aliasKeys.includes(key))return 0;
 if(e.type==='company'&&tokens.length>1){
  const joined=tokens.join('');
  if(e.nameKey===joined||e.aliasKeys.includes(joined))return 0;
 }
 if(e.nameKey.startsWith(key))return 1;
 if(e.aliasKeys.some(k=>k.startsWith(key))||(e.keyWords.length&&has(e.keyWords)))return 2;
 if(has(e.nameWords))return 3;
 if(has(e.coreWords))return 4;
 return has(e.allWords)?5:-1;
}
const siteSearchStem=t=>t.length>3&&t.endsWith('s')?t.replace(/ies$/,'y').replace(/s$/,''):t;
function siteSearchDistance(a,b){const d=[...Array(a.length+1)].map((_,i)=>[i]);for(let j=1;j<=b.length;j++)d[0][j]=j;for(let i=1;i<=a.length;i++)for(let j=1;j<=b.length;j++){d[i][j]=Math.min(d[i-1][j]+1,d[i][j-1]+1,d[i-1][j-1]+(a[i-1]===b[j-1]?0:1));if(i>1&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])d[i][j]=Math.min(d[i][j],d[i-2][j-2]+1);}return d[a.length][b.length];}
// Typo tolerance, used only when nothing matches exactly: names and aliases, same first letter,
// one slip in a short word and two in a long one.
function siteSearchNear(t,words){if(t.length<3)return words.some(w=>w.startsWith(t));const max=t.length>6?2:1;return words.some(w=>w[0]===t[0]&&[t.length-1,t.length,t.length+1].some(n=>siteSearchDistance(t,w.slice(0,n))<=max));}
// "Mercor pay" names a company beside everyday words: the company leads, then its listings when the words ask for work.
function siteSearchNamed(query,entries){
 const rows=entries.filter(e=>e.type==='company'),found=siteSearchTools?.find?.(rows.map(row=>siteSearchTools.compile({name:row.name,aliases:row.aliases.map(a=>a.name),result:row})),query).company;
 if(!found)return null;
 const company=found.entry.row.result;
 return {label:found.label,hits:entries.filter(e=>e===company||found.work&&company.company&&e.type==='work'&&e.company===company.company).map(e=>[found.close?6:e===company?4:5,e])};
}
// siteSearch('outlier') -> [{type:'company',id:'scale_ai',...}, ...]: results in display order, grouped by type.
function siteSearch(query,opts={}){
 const o=typeof opts==='number'?{limit:opts}:opts||{},tokens=siteSearchWords(query);
 if(!tokens.length)return [];
 const index=siteSearchIndex(),entries=index.filter(e=>!o.types||o.types.includes(e.type)),identifier=siteSearchTools?.identifier(query);
 if(identifier&&index.some(e=>e.identifiers?.length)){
  const exact=entries.filter(e=>e.identifiers?.includes(identifier));
  exact.sort((a,b)=>Number(a.recordKind==='paper_version')-Number(b.recordKind==='paper_version'));
  return exact.slice(0,o.limit||SITE_SEARCH_GROUPS.page[1]).map(e=>({...e,rank:0,group:'Papers',total:exact.length}));
 }
 const key=tokens.join(' '),stems=tokens.map(siteSearchStem),workMatches=new Set(typeof selectWorkRoutes==='function'?selectWorkRoutes(workRouteRows(),{q:query}).map(row=>row.id):[]);
 // One or two letters match names, aliases and context only; descriptions join from three letters.
 const most=key.length<3?4:5;
 let hits=entries.map(e=>{let rank=siteSearchRank(e,tokens,key);if(e.type==='work')return [workMatches.has(e.id)?(rank<0?5:rank):-1,e];if(rank<0&&stems.join(' ')!==key&&siteSearchRank(e,stems,stems.join(' '))>=0)rank=5;return [rank,e];}).filter(([rank,e])=>rank>=0&&(e.type==='work'||rank<=most));
 const named=hits.length?null:siteSearchNamed(query,entries);
 if(!hits.length)hits=[...named?.hits||[],...entries.filter(e=>e.type!=='work'&&!named?.hits.some(hit=>hit[1]===e)&&tokens.every(t=>siteSearchNear(t,e.labelWords))).map(e=>[6,e])];
 // Groups follow their best match. On a tie the default order holds, except that listings lead
 // when only descriptions match (skill words such as "python" are usually a worker's search).
 const groups=Object.keys(SITE_SEARCH_GROUPS).map((type,order)=>{
  const rows=hits.filter(([,e])=>e.type===type).sort(([ra,a],[rb,b])=>ra-rb||(type==='work'?a.order-b.order||w4BestOrder(w4RouteById(a.id),w4RouteById(b.id)):a.name.length-b.name.length||a.name.localeCompare(b.name)));
  // Consulting, Contact and Privacy join the other pages without taking a place from them. Only an exact name moves the group up.
  const limit=o.limit||SITE_SEARCH_GROUPS[type][1],others=rows.filter(([,e])=>!e.site).slice(0,limit);
  return {type,order,best:(others.length&&rows[0][0]?others:rows)[0]?.[0],total:rows.length,rows:rows.filter((row,i)=>i<limit||others.includes(row))};
 }).filter(g=>g.total).sort((a,b)=>a.best-b.best||(a.best===5?(b.type==='work')-(a.type==='work'):0)||a.order-b.order);
 return groups.flatMap(g=>g.rows.map(([rank,e])=>{
  const has=words=>tokens.every(t=>words.some(w=>w.startsWith(t))),alias=e.type==='company'&&!has(e.nameWords)?(e.aliases||[]).find(a=>has(siteSearchWords(a.name))||a.name===named?.label):null;
  return {type:e.type,id:e.id,name:e.name,meta:alias?`Also known as ${alias.name}${alias.note?' ('+alias.note+')':''}`:e.meta,badge:e.badge||'',href:e.href,company:e.company||'',product:e.product||'',rank,group:SITE_SEARCH_GROUPS[e.type][0],total:g.total};
 }));
}
// Global search counts all matching routes, independent of earlier Paid work filters.
function siteSearchWorkCount(query){return typeof selectWorkRoutes==='function'?selectWorkRoutes(workRouteRows(),{q:query}).length:0;}
function siteSearchView(query){
 const tokens=siteSearchWords(query);
 if(!tokens.length){const pages=siteSearchPages();return [{label:'Suggested',items:[...SITE_SEARCH_SUGGESTED.filter(isCompanyId).map(id=>({type:'company',name:companies[id].name,meta:groupLabel(modelGroup(id)),href:'#company/'+id})),...['work','compare','method'].map(id=>pages.find(p=>p.id===id))]}];}
 const results=siteSearch(query),groups=[];
 for(const item of results){if(groups.at(-1)?.type!==item.type)groups.push({type:item.type,label:item.group,items:[]});groups.at(-1).items.push(item);}
 if(siteSearchTools?.identifier(query))return groups;
 const work=groups.find(g=>g.type==='work'),raw=String(query).slice(0,256),text=raw.trim(),matches=work?selectWorkRoutes(workRouteRows(),{q:raw}):[],count=matches.length;
 const workTitles=new Set((window.SEARCH_INDEX?.workTitles||[]).map(title=>siteSearchTools?.normalize(title)));
 const hourly=siteSearchTools?.hourlyWorkShortcut(raw);
 if(hourly||siteSearchTools?.isWorkQuery(raw,workTitles)){
  const browse=!siteSearchTools.workTerms(raw).trim();
  const pages=groups.find(g=>g.type==='page');
  if(pages){
   pages.items=pages.items.filter(item=>item.id!=='work');
   if(!pages.items.length)groups.splice(groups.indexOf(pages),1);
  }
  const action=hourly?{type:'action',name:hourly.name,meta:hourly.summary,href:hourly.href}:{
   type:'action',
   name:browse?'Browse paid work':`Search paid work for “${text}”`,
   href:siteSearchTools.workUrl(browse?'':raw)
  };
  if(work){
   work.items.unshift(action);
   groups.splice(groups.indexOf(work),1);
  }
  groups.unshift(work||{label:'Paid work',items:[action]});
 }else if(work&&count){
  const all={type:'action',action:'work',query:raw,name:`See all ${count} ${count===1?'match':'matches'} for “${text}”`,meta:workResultsLabel(summarizeWorkResults(matches)),href:workHashFor({q:raw})};
  if(work.items[0].rank>=4)work.items.unshift(all);else work.items.push(all);
 }
 const fullDirectory={type:'action',name:'Search the full company directory',meta:`Explore compares ${DATA.companies.length} historical profiles.`,href:'/companies/?'+new URLSearchParams({q:query})};
 const company=groups.find(g=>g.type==='company');
 if(company?.items.some(item=>item.rank===0&&item.href.startsWith('/company/')))company.items.push(fullDirectory);
 if(!groups.length)groups.push({label:'Try instead',items:[
  ...(window.SEARCH_INDEX?[fullDirectory]:[]),
  {type:'action',action:'companies',name:'Browse historical company profiles',meta:`Compare ${DATA.companies.length} companies`,href:'#companies'},
  {type:'action',action:'work',query:'',name:'See all paid work',meta:'Every listing, with filters',href:'#work'}
 ]});
 return groups;
}
function siteSearchMark(text,tokens){
 const value=publicText(String(text??''));let html='',last=0;
 if(tokens.length)for(const m of value.matchAll(/[\p{L}\p{N}\p{M}]+/gu)){
  const word=m[0],folded=siteSearchFold(word),token=tokens.filter(t=>folded.startsWith(t)).sort((a,b)=>b.length-a.length)[0];if(!token)continue;
  let end=0,length=0;for(const ch of word){if(length>=token.length)break;length+=siteSearchFold(ch).length;end+=ch.length;}
  html+=attr(value.slice(last,m.index))+'<mark>'+attr(word.slice(0,end))+'</mark>';last=m.index+end;
 }
 return html+attr(value.slice(last));
}
function siteSearchAnnounce(text){clearTimeout(siteSearchStatusTimer);siteSearchStatusTimer=setTimeout(()=>{$('site-search-status').textContent=text;},450);}
function siteSearchRender(){
 const input=$('site-search-input'),list=$('site-search-results'),query=input.value,tokens=siteSearchWords(query),groups=siteSearchView(query);
 siteSearchItems=groups.flatMap(g=>g.items);siteSearchActive=-1;let index=0;
 list.innerHTML=groups.map(g=>`<div class="site-search-group" role="group" aria-label="${attr(g.label)}"><div class="site-search-group-label" aria-hidden="true">${esc(g.label)}</div>${g.items.map(item=>{const i=index++;const native=typeof item.href==='string'&&item.href.startsWith('/')&&!item.href.startsWith('//'),tag=native?'a':'div';return `<${tag}${native?' href="'+attr(item.href)+'" tabindex="-1"':''} class="site-search-option${i||!tokens.length?'':' is-first'}" id="site-search-option-${i}" role="option" aria-selected="false" data-site-search-index="${i}"><span class="site-search-name">${siteSearchMark(item.name,item.type==='action'?[]:tokens)}${item.badge?` <span class="site-search-badge">${esc(item.badge)}</span>`:''}</span>${item.meta?`<span class="site-search-meta">${siteSearchMark(item.meta,item.type==='action'?[]:tokens)}</span>`:''}<kbd class="site-search-enter" aria-hidden="true">Enter</kbd></${tag}>`;}).join('')}</div>`).join('');
 list.hidden=!siteSearchItems.length;input.setAttribute('aria-expanded',String(siteSearchItems.length>0));input.removeAttribute('aria-activedescendant');
 const results=siteSearchItems.filter(i=>i.rank!==undefined).length,exact=siteSearchItems.some(i=>i.rank<6);
 const workAction=siteSearchItems[0]?.type==='action'&&siteSearchItems[0]?.href?.startsWith('/work/');
 const noMatch=siteSearchTools?.identifier(query)?'No matching research record':'No match';
 $('site-search-message').textContent=!tokens.length?'Type a name or a role. Press Enter to open the first result.':!results&&!workAction?`${noMatch} for “${query.trim()}”.`:exact||workAction?'':`No exact match for “${query.trim()}”. Showing close matches.`;
 if(tokens.length)siteSearchAnnounce(workAction?siteSearchItems[0].name:results?`${results} ${results===1?'result':'results'}. Top result: ${siteSearchItems[0].name}.`:'No results.');
 if(siteSearchReturn){
  const snapshot=siteSearchReturn;
  siteSearchReturn=null;
  const index=siteSearchItems.findIndex(item=>item.href===snapshot.href&&item.type===snapshot.type&&item.id===snapshot.id);
  if(index>=0)siteSearchSetActive(index);
  const option=index>=0&&snapshot.focus==='result'?$('site-search-option-'+index):null;
  (option||input).focus({preventScroll:true});
  list.scrollTop=snapshot.scrollTop;
 }
}
function siteSearchRequestRender(){
 const generation=++siteSearchGeneration,dialog=$('site-search');
 clearTimeout(siteSearchStatusTimer);$('site-search-status').textContent='';
 if(typeof window.ensureSearchContext!=='function'||window.SEARCH_INDEX){dialog.removeAttribute?.('aria-busy');siteSearchRender();return;}
 siteSearchItems=[];siteSearchActive=-1;$('site-search-results').innerHTML='';$('site-search-results').hidden=true;
 $('site-search-input').setAttribute('aria-expanded','false');$('site-search-input').removeAttribute('aria-activedescendant');
 dialog.setAttribute('aria-busy','true');$('site-search-message').textContent='Loading search…';
 window.ensureSearchContext().then(()=>{if(generation!==siteSearchGeneration||!dialog.open)return;dialog.removeAttribute('aria-busy');siteSearchEntries=null;siteSearchRender();}).catch(()=>{
  if(generation!==siteSearchGeneration||!dialog.open)return;dialog.removeAttribute('aria-busy');
  const query=$('site-search-input').value,params=query.trim()?'?'+new URLSearchParams({q:query}):'';
  const workHref=siteSearchTools?.hourlyWorkShortcut(query)?.href||'/work/'+params;
  $('site-search-message').innerHTML=`Search could not load. <button type="button" data-retry-site-search>Try again</button> or browse <a href="/companies/${attr(params)}">companies</a> and <a href="${attr(workHref)}">paid work</a>.`;
 });
}
function siteSearchSetActive(index){
 siteSearchActive=index;
 document.querySelectorAll('#site-search-results [role=option]').forEach((option,i)=>{const on=i===index;option.setAttribute('aria-selected',String(on));option.classList.toggle('is-active',on);option.classList.remove('is-first');if(on)option.scrollIntoView({block:'nearest'});});
 $('site-search-input').setAttribute('aria-activedescendant','site-search-option-'+index);
}
// Land on the exact product or listing card once the profile has rendered.
function siteSearchReveal(item){
 const product=item.type==='product';if(!product&&typeof w4FillRouteGroup==='function')w4FillRouteGroup('#profile-view',item.id);
 const card=[...document.querySelectorAll(product?'#profile-view [data-profile-product]':'#profile-view [data-work-route]')].find(el=>product?el.dataset.profileProduct===item.product:el.dataset.workRoute===item.id);
 if(!card)return;
 for(let el=card;el;el=el.parentElement)if(el.tagName==='DETAILS')el.open=true;
 const toggle=card.querySelector('.w4-compact-toggle');if(toggle)toggle.open=true;
 const target=card.querySelector('h3')||toggle?.querySelector('summary')||card;
 if(target.tagName!=='SUMMARY')target.setAttribute('tabindex','-1');
 target.focus({preventScroll:true});card.scrollIntoView({block:'start',behavior:'instant'});
 // Keep the card clear of the sticky header and profile tabs.
 const covered=Math.max(0,...['.topbar','#profile-view .profile-tabs'].map(s=>document.querySelector(s)?.getBoundingClientRect().bottom||0)),gap=card.getBoundingClientRect().top-covered-16;
 if(gap<0)window.scrollBy({top:gap,behavior:'instant'});
 card.classList.add('site-search-target');target.addEventListener('blur',()=>card.classList.remove('site-search-target'),{once:true});
}
function siteSearchSnapshot(item,event){
 const index=siteSearchItems.indexOf(item),option=index>=0?$('site-search-option-'+index):null;
 const resultFocus=option&&(document.activeElement===option||(option.tagName==='A'&&event?.pointerType==='touch'));
 if(index>=0&&index!==siteSearchActive)siteSearchSetActive(index);
 if(resultFocus)option.focus({preventScroll:true});
 return {query:$('site-search-input').value,href:item.href,type:item.type,id:item.id,focus:resultFocus?'result':'input',scrollTop:$('site-search-results').scrollTop};
}
function siteSearchSave(snapshot){
 try{history.replaceState({...history.state,[SITE_SEARCH_HISTORY]:snapshot},'');}catch{}
}
function siteSearchForget(){
 if(!history.state?.[SITE_SEARCH_HISTORY])return;
 siteSearchFragmentDestinations.delete(historyKey());
 const state={...history.state};delete state[SITE_SEARCH_HISTORY];
 try{history.replaceState(state,'');}catch{}
}
function siteSearchRememberFragment(){
 const owner=history.state?.[SITE_SEARCH_FRAGMENT_OWNER],entry=historyKey();
 if(owner?.source&&owner.entry===entry)siteSearchFragmentDestinations.set(owner.source,entry);
}
function siteSearchCommitFragment(){
 const pending=pendingSiteSearchFragment;
 pendingSiteSearchFragment=null;
 if(pending?.key&&!routeTraversal&&pending.key===explorePreviousKey&&pending.destination===location.href){
  const entry=historyKey();
  siteSearchFragmentDestinations.set(pending.key,entry);
  // Keep the committed pair on the result entry so a reload can recover it.
  try{history.replaceState({...history.state,[SITE_SEARCH_FRAGMENT_OWNER]:{source:pending.key,entry}},'');}catch{}
 }else{
  siteSearchRememberFragment();
 }
}
function siteSearchChoose(item,event){
 if(!item)return;
 if(typeof item.href==='string'&&item.href.startsWith('/')&&!item.href.startsWith('//')){
  siteSearchSave(siteSearchSnapshot(item,event));
  location.assign(item.href);return;
 }
 const result=item;
 // Set up the Paid work page first, so its search field listens before it receives the query.
 if(item.action==='work'){preparePage('work');applyWorkCriteria({q:item.query||''});item={...item,href:workHashFor({q:item.query||''})};renderWork();}
 if(item.action==='companies'){preparePage('companies');reset();}
 const sameRoute=location.hash===item.href;
 const snapshot=sameRoute?null:siteSearchSnapshot(result,event);
 siteSearchDocumentPosition=null;
 $('site-search').close();
 const reveal=item.type==='product'||item.type==='work'?()=>queueMicrotask(()=>{const pending=window.APP_ROUTE_READY;Promise.resolve(pending).then(()=>{if(location.hash===item.href&&pending===window.APP_ROUTE_READY)siteSearchReveal(item);}).catch(()=>{});}):null;
 if(sameRoute){siteSearchForget();if(item.action==='work')flushWorkRoute();route({type:'hashchange'});reveal?.();return;}
 if(reveal)window.addEventListener('hashchange',reveal,{once:true});
 keepEntryScroll();
 if(location.href){
  snapshot.destination=new URL(item.href,location.href).href;
  siteSearchSave(snapshot);
  pendingSiteSearchFragment={key:historyKey(),destination:snapshot.destination};
 }
 location.hash=item.href;
}
function siteSearchKey(event){
 if(event.isComposing)return;
 const n=siteSearchItems.length,down=event.key==='ArrowDown';
 if(down||event.key==='ArrowUp'){if(!n)return;event.preventDefault();siteSearchSetActive(siteSearchActive<0?(down?0:n-1):(siteSearchActive+(down?1:n-1))%n);}
 else if(event.key==='Enter'){event.preventDefault();siteSearchChoose(siteSearchItems[siteSearchActive]||(siteSearchWords(event.target.value).length?siteSearchItems[0]:null));}
 else if(event.key==='Escape'&&event.target.value){event.preventDefault();event.target.value='';siteSearchRequestRender();}
}
function siteSearchOpen(text,snapshot=null,documentPosition=null){
 const dialog=$('site-search'),input=$('site-search-input');
 if(dialog.open&&!snapshot)return;
 siteSearchReturn=snapshot;
 siteSearchDocumentPosition=documentPosition;
 if(typeof text==='string')input.value=text;
 if(!dialog.open)dialog.showModal();$('site-search-open').setAttribute('aria-expanded','true');
 input.focus();input.select();siteSearchRequestRender();
}
// Ctrl or Cmd+K opens search when a text field or another dialog does not own the keyboard.
function siteSearchTyping(el){return Boolean(el?.isContentEditable||el?.closest?.('textarea,select')||(el?.matches?.('input')&&!/^(?:checkbox|radio|button|submit|reset|range|color|file|image)$/.test(el.type)));}
function siteSearchHasDocumentFocus(active){return !active||active===document.body||active===document.documentElement;}
function siteSearchShortcut(event){
 if(event.defaultPrevented||event.isComposing||event.altKey)return;
 const command=(event.ctrlKey||event.metaKey)&&!event.shiftKey&&(String(event.key).toLowerCase()==='k'||event.code==='KeyK');
 if(!command)return;
 if(siteSearchTyping(event.target)||document.querySelector('dialog[open]'))return;
 const documentPosition=siteSearchHasDocumentFocus(document.activeElement)?{url:location.href,left:scrollX,top:scrollY}:null;
 event.preventDefault();siteSearchOpen(undefined,null,documentPosition);
}

function measureSiteHeader(header=document.querySelector('body > header.topbar')){
 if(!header)return;
 const root=document.documentElement;
 if(getComputedStyle(header).position==='sticky')root.style.setProperty('--header-height',header.getBoundingClientRect().height+'px');
 else root.style.removeProperty('--header-height');
}
function initSiteNav(){
 const button=$('site-search-open'),dialog=$('site-search'),input=$('site-search-input'),list=$('site-search-results');
 const header=document.querySelector('body > header.topbar');
 const menu=document.querySelector('body > header.topbar > .site-menu');
 if(header){
  const measure=()=>measureSiteHeader(header);
  if(typeof ResizeObserver==='function')new ResizeObserver(measure).observe(header);
  window.addEventListener('resize',measure);
  measure();
 }
 if(menu){
  menu.addEventListener('keydown',event=>{
   if(event.defaultPrevented||event.key!=='Escape'||!menu.open)return;
   event.preventDefault();menu.open=false;menu.querySelector('summary').focus();
  });
  document.addEventListener('click',event=>{
   // Search opened by shortcut can return focus to a link in the open Menu.
   if(menu.open&&!menu.contains(event.target)&&!dialog.contains(event.target))menu.open=false;
  });
 }
 button.setAttribute('aria-haspopup','dialog');
 button.setAttribute('aria-expanded','false');
 button.setAttribute('aria-keyshortcuts','Control+K Meta+K');
 button.addEventListener('click',event=>{
  if(event&&!normalSelfLinkActivation(event,button))return;
  event?.preventDefault();if(menu?.open)menu.open=false;
  button.focus({preventScroll:true});siteSearchOpen();
 });
 const dismiss=()=>{siteSearchForget();dialog.close();};
 $('site-search-close').addEventListener('click',dismiss);
 dialog.addEventListener('cancel',siteSearchForget);
 input.addEventListener('input',()=>{siteSearchReturn=null;siteSearchRequestRender();});
 input.addEventListener('keydown',siteSearchKey);
 // Options keep focus in the field; a click chooses one.
 list.addEventListener('mousedown',event=>{if(!event.ctrlKey&&!event.metaKey&&!event.shiftKey&&event.button===0)event.preventDefault();});
 list.addEventListener('click',event=>{const option=event.target.closest?.('[role=option]');if(!normalSelfLinkActivation(event,option))return;const item=siteSearchItems[Number(option.dataset.siteSearchIndex)];if(item?.href?.startsWith('/'))event.preventDefault();siteSearchChoose(item,event);});
 dialog.addEventListener('click',event=>{if(event.target===dialog)dismiss();});
 // Native focus restoration returns to the opener; a search opened on load can fall back to the header action.
 dialog.addEventListener('close',()=>{
  if(dialog.open)return;
  const position=siteSearchDocumentPosition;
  siteSearchDocumentPosition=null;
  siteSearchGeneration++;siteSearchReturn=null;clearTimeout(siteSearchStatusTimer);dialog.removeAttribute('aria-busy');button.setAttribute('aria-expanded','false');$('site-search-status').textContent='';
  const active=document.activeElement,insideDialog=dialog.contains(active);
  if(position?.url===location.href&&(siteSearchHasDocumentFocus(active)||insideDialog)){
   // Restore the Tab starting point as well as any focus left inside the closed dialog.
   const body=document.body,temporaryTabindex=!body.hasAttribute('tabindex');
   if(temporaryTabindex)body.setAttribute('tabindex','-1');
   body.focus({preventScroll:true});
   if(temporaryTabindex)body.removeAttribute('tabindex');
   if(scrollX!==position.left||scrollY!==position.top)window.scrollTo({left:position.left,top:position.top,behavior:'instant'});
  }else if(!active||active===document.body||insideDialog)button.focus();
 });
 dialog.addEventListener('click',event=>{
  if(!event.target.closest?.('[data-retry-site-search]'))return;
  siteSearchRequestRender();input.focus();
 });
 document.addEventListener('keydown',siteSearchShortcut);
 siteSearchRememberFragment();
 // Pair Search results at commit, before a delayed hashchange can be overtaken by Back.
 if(window.navigation)window.navigation.addEventListener('currententrychange',({navigationType})=>{
  if(navigationType==='push'||navigationType==='traverse')siteSearchCommitFragment();
 });
 else window.addEventListener('popstate',siteSearchCommitFragment);
 window.addEventListener('hashchange',event=>{
  if(event.newURL&&event.newURL!==location.href)return;
  const snapshot=history.state?.[SITE_SEARCH_HISTORY];
  if(snapshot?.destination&&routeTraversal&&explorePreviousKey&&siteSearchFragmentDestinations.get(historyKey())===explorePreviousKey){
   siteSearchOpen(snapshot.query,snapshot);
  }else if(dialog.open)dialog.close();
 });
 // Static pages link to /?search (or /?q=text): open search once, then drop the query from the address.
 const params=String(location.search||'');
 if(/[?&](?:search|q)(?:[=&]|$)/.test(params)){
  const match=params.match(/[?&](?:q|search)=([^&]*)/);let text='';try{text=match?decodeURIComponent(match[1].replace(/\+/g,' ')):'';}catch{}
  history.replaceState(history.state,'',location.pathname.replace(/^\/{2,}/,'/')+location.hash);siteSearchOpen(text);
 }else if(globalThis.performance?.getEntriesByType?.('navigation')?.[0]?.type==='back_forward'){
  const snapshot=history.state?.[SITE_SEARCH_HISTORY];
  const activation=window.navigation?.activation;
  if(typeof snapshot?.query==='string'&&(!snapshot.destination||!activation||activation.from?.index===activation.entry?.index+1))siteSearchOpen(snapshot.query,snapshot);
 }
}
