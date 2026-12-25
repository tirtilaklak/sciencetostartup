"""Global search: ranking, reachability, escaping and the search dialog, run on the real data in the JS logic stub."""
import ast
import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run_stub(checks):
    """Run checks after the JS logic stub has loaded every page script with the real data."""
    tree = ast.parse((ROOT / "tests/js_logic.py").read_text())
    stub = next(ast.literal_eval(node.value) for node in tree.body if isinstance(node, ast.Assign) and any(isinstance(target, ast.Name) and target.id == "STUB" for target in node.targets))
    return subprocess.run([shutil.which("node") or "/opt/homebrew/bin/node", "-", str(ROOT / "data/canonical.json"), str(ROOT)], input=stub.split("(async()=>{", 1)[0] + checks, text=True, cwd=ROOT, capture_output=True)


class SiteSearchTests(unittest.TestCase):
    def test_navigation_labels_and_work_search_actions_have_one_clear_destination(self):
        result = run_stub(r'''
run('initialize()');
const view=q=>plain(run(`siteSearchView(${JSON.stringify(q)})`));
assert.equal(view('home')[0].items[0].href,'/');
assert.equal(view('overview')[0].items[0].name,'Market overview');
assert.equal(view('overview')[0].items[0].href,'#market');
assert.equal(view('companies')[0].items[0].href,'/companies/');
assert.equal(view('historical company comparisons')[0].items[0].href,'#companies');
const jobs=view('remote jobs');
assert.equal(jobs.filter(g=>g.label==='Paid work').length,1);
assert.equal(jobs[0].items[0].href,'/work/?q=remote+jobs');
assert.equal(jobs.flatMap(g=>g.items).filter(item=>item.type==='action').length,1);
assert.equal(view('jobs')[0].items[0].href,'/work/');
assert.equal(view('jobs')[0].items[0].name,'Browse paid work');
assert.ok(!view('jobs').flatMap(g=>g.items).some(item=>item.id==='work'));
assert.equal(view('remote')[0].items[0].href,'#work?q=remote');
assert.equal(view('notfoundzzq jobs')[0].items[0].href,'/work/?q=notfoundzzq+jobs');
''')
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_exact_identifiers_and_work_intent_use_whole_queries(self):
        checks = r'''
const assert=require('node:assert/strict');
const {identifier,identifiers,isWorkQuery,normalize,workTerms,workUrl}=globalThis.S2SSearch;
assert.deepEqual(identifiers(['2203.02155v1','arXiv:2203.02155v1','https://arxiv.org/pdf/2203.02155v1.pdf?source=guide']),['arxiv:2203.02155v1']);
assert.equal(identifier('https://doi.org/10.48550/arXiv.2203.02155'),'doi:10.48550/arxiv.2203.02155');
assert.equal(identifier('/research/papers/paper.arxiv.2203.02155v1/'),'record:paper.arxiv.2203.02155v1');
assert.equal(identifier('2203.02155 and human feedback'),'');
assert.equal(identifier('https://arxiv.org@elsewhere.example/pdf/2203.02155v1'),'');
const titles=new Set(['Software Engineer - RL Environments'].map(normalize));
assert.equal(isWorkQuery('Software Engineer - RL Environments',titles),true);
assert.equal(isWorkQuery('software engineer',titles),false);
assert.equal(isWorkQuery('RLHF  jobs',titles),true);
assert.equal(isWorkQuery('RLHF papers about jobs',titles),false);
assert.equal(workTerms('RLHF  jobs'),'RLHF');
assert.equal(workUrl('RLHF  jobs'),'/work/?q=RLHF++jobs');
'''
        result = subprocess.run([shutil.which("node") or "/opt/homebrew/bin/node", "-"],
                                input=(ROOT / "web/search-core.js").read_text() + checks, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_native_current_companies_keep_the_research_report_in_page_results(self):
        checks = r'''
run('initialize()');
const records=[
 {title:'Feedback',summary:'Research',url:'/research/feedback/',kind:'research',keywords:'human feedback'},
 {title:'Human data research',summary:'Research',url:'/research/',kind:'research',keywords:'human feedback'},
 {title:'State of AI Data Labs and Human Feedback',summary:'Research report',url:'/research/state-of-ai-data-labs/',kind:'report',keywords:'human feedback'},
 {title:'Lionbridge',summary:'Model evaluation and human feedback',url:'/company/org.lionbridge/',kind:'company',keywords:'human feedback'}
];
run(`window.SEARCH_INDEX={researchSearchEntries:${JSON.stringify(records)}};siteSearchEntries=null`);
const matches=plain(run(`siteSearch('human feedback',{types:['company','page']})`));
const company=matches.find(row=>row.href==='/company/org.lionbridge/');
assert.equal(company?.type,'company','Native current-company profiles belong with companies');
assert.ok(matches.some(row=>row.type==='page'&&row.href==='/research/state-of-ai-data-labs/'),'Current companies must not displace the report from the three page results');
run('globalThis.assignedNative=null;location.assign=href=>globalThis.assignedNative=href');
run(`siteSearchChoose(${JSON.stringify(company)})`);
assert.equal(run('assignedNative'),'/company/org.lionbridge/','A native company result keeps its real profile URL');
'''
        result = run_stub(checks)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_publisher_pages_join_the_results_without_replacing_any(self):
        checks = r'''
run('initialize()');
const page=(title,url,aliases=[])=>({title,url,summary:'Summary',kind:'site',aliases});
const research=['Software agents','Software repair','Software tests'].map((title,i)=>({title,summary:'Research',url:`/research/${i}/`,kind:'research'}));
const sitePages=[page('AI implementation','/consulting/',['Consulting']),page('Software','/consulting/software/'),page('Contact','/contact/')];
run(`window.SEARCH_INDEX={researchSearchEntries:${JSON.stringify(research)},sitePages:${JSON.stringify(sitePages)}};siteSearchEntries=null`);
const hrefs=q=>plain(run(`siteSearch(${JSON.stringify(q)},{types:['page']})`)).map(row=>row.href);
assert.equal(hrefs('consulting')[0],'/consulting/');
assert.equal(hrefs('contact')[0],'/contact/');
assert.ok(hrefs('contact').includes('#about'),'The About view keeps its place');
assert.deepEqual(hrefs('software'),['/consulting/software/','/research/2/','/research/0/','/research/1/'],'All three research results stay');
// Only an exact name puts the pages before the other groups.
const first=q=>plain(run(`siteSearch(${JSON.stringify(q)})`))[0].type;
const exactFirst=first('consulting'),partFirst=first('managed');
run(`window.SEARCH_INDEX.sitePages.push(${JSON.stringify(page('Managed services','/consulting/managed/'))});window.SEARCH_INDEX.researchSearchEntries.push(${JSON.stringify({title:'A long title for managed teams',summary:'Research',url:'/research/3/',kind:'research'})});siteSearchEntries=null`);
assert.equal(exactFirst,'page');
assert.equal(first('managed'),partFirst);
// An index saved before this release has no publisher pages.
run(`window.SEARCH_INDEX={researchSearchEntries:${JSON.stringify(research)}};siteSearchEntries=null`);
assert.equal(hrefs('software').length,3);
'''
        result = run_stub(checks)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_a_company_named_beside_everyday_words_leads_its_paid_work(self):
        checks = r'''
run('initialize()');
const search=q=>plain(run(`siteSearch(${JSON.stringify(q)})`));
for(const q of ['Mercor pay','how much does Mercor pay']){
 const rows=search(q);
 assert.equal(rows[0].href,'#company/mercor',q);
 const work=rows.filter(row=>row.type==='work');
 assert.ok(work.length&&work.every(row=>row.company==='mercor'),q);
 assert.ok(rows[0].rank<6,'An exact company name is not called a close match');
}
const outlier=search('outlier pay')[0];
assert.equal(outlier.id,'scale_ai');
assert.ok(outlier.meta.startsWith('Also known as Outlier'));
// A question that names a company but asks for no work lists the company alone.
assert.ok(search('is Mercor legit').every(row=>row.type!=='work'));
assert.equal(search('is Mercor legit')[0].id,'mercor');
// A misspelled name is still a close match, and other close matches stay.
const slip=search('snorkle');
assert.equal(slip[0].id,'snorkel_ai');
assert.ok(slip.length>1&&slip.every(row=>row.rank===6));
assert.equal(search('zzqx pay').length,0);
'''
        result = run_stub(checks)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_browse_actions_start_with_all_results(self):
        checks = r'''
run('initialize()');
context.Event=class{constructor(type,init={}){this.type=type;this.bubbles=Boolean(init.bubbles);this.isTrusted=false;}};
node('work-search').dispatchEvent=function(event){event.target=this;this.callbacks[event.type]?.(event);};
const allRemote=run(`state.workQuery='remote';filteredWork().length`);
run(`state.workQuery='';state.workGroup='Contributor bounties';state.workPay='monthly';state.workEligibility='onsite'`);
const action=plain(run(`siteSearchView('remote')`)).flatMap(g=>g.items).find(i=>i.action==='work');
assert.ok(action,'Global search must still offer all listings when earlier Work filters hide them');
assert.ok(action.name.includes(String(allRemote)),'The global listing count ignores page filters');
assert.equal(run('state.workGroup'),'Contributor bounties','Counting must not change the active filters');
run(`siteSearchChoose(${JSON.stringify(action)})`);
assert.equal(run('filteredWork().length'),allRemote,'Opening all matches clears the earlier filters');
for(const key of ['workGroup','workPay','workEligibility'])assert.equal(run('state.'+key),'');
run(`state.query='zzqx';state.category=Object.keys(MODEL_GROUPS)[0];renderDirectory()`);
const fallback=plain(run(`siteSearchView('zzqx')`)).flatMap(g=>g.items);
run(`siteSearchChoose(${JSON.stringify(fallback.find(i=>i.href==='#companies'))})`);
assert.equal(run('filtered().length'),data.companies.length,'Browse all companies clears an earlier company search');
run(`state.workQuery='zzqx';state.workPay='monthly';renderWork()`);
run(`siteSearchChoose(${JSON.stringify(fallback.find(i=>i.href==='#work'))})`);
assert.equal(run('filteredWork().length'),window.WORK_ROUTES.routes.length,'See all paid work clears an earlier work search');
'''
        result = run_stub(checks)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_every_company_listing_product_and_page_is_findable(self):
        checks = r'''
run('initialize()');
const search=(q,opts={})=>plain(run(`siteSearch(${JSON.stringify(q)},${JSON.stringify(opts)})`));
const view=q=>plain(run(`siteSearchView(${JSON.stringify(q)})`)).flatMap(g=>g.items);
assert.equal(search('').length,0,'An empty query lists nothing');
assert.equal(search('  ').length,0);
// Aliases and brands lead to their company.
for(const [q,id] of [['outlier','scale_ai'],['Remotasks','scale_ai'],['mindrift','toloka'],['alignerr','labelbox'],['DataAnnotation','surge_ai'],['apx','appen'],['Scale AI','scale_ai'],['scale-ai','scale_ai']]){
 const first=search(q)[0];assert.equal(first?.type,'company',q);assert.equal(first.id,id,q);
}
assert.ok(search('outlier')[0].meta.startsWith('Also known as Outlier'),'Alias matches say which name matched');
// Pages answer by name and by plain words.
for(const [q,id] of [['corrections','corrections'],['contact','about'],['musa ozdem','about'],['csv','downloads'],['vs','compare'],['jobs','work'],['method','method'],['grades','labels'],['neolab','venture']]){
 const first=search(q)[0];assert.equal(first?.type,'page',q);assert.equal(first.id,id,q);assert.equal(first.href,'#'+id,q);
}
// One slip still finds the company.
for(const [q,id] of [['mecor','mercor'],['lablebox','labelbox'],['scael','scale_ai']])assert.equal(search(q)[0]?.id,id,q);
// Every company: Enter opens it after at most four letters of its name, and two letters list it in the top five.
let letters=0;
for(const c of data.companies){
 let n=1;while(n<=4&&view(c.name.slice(0,n))[0]?.href!=='#company/'+c.id)n++;
 assert.ok(n<=4,c.name+' needs more than four letters');letters+=n;
 assert.ok(search(c.name.slice(0,2)).filter(r=>r.type==='company').slice(0,5).some(r=>r.id===c.id),c.name+' not in the top five for two letters');
}
// Every listing and product is indexed and found by its own name.
const index=plain(run('siteSearchIndex().map(e=>({type:e.type,id:e.id,name:e.name}))'));
const routes=window.WORK_ROUTES.routes,products=index.filter(e=>e.type==='product');
assert.equal(index.filter(e=>e.type==='work').length,routes.length);
assert.equal(index.filter(e=>e.type==='company').length,data.companies.length);
assert.ok(products.length>=150,'Products are indexed');
for(const r of routes)assert.ok(search(r.role,{types:['work'],limit:200}).some(x=>x.id===r.id),'listing not found by its role: '+r.id);
for(const p of products)assert.ok(search(p.name,{types:['product'],limit:200}).some(x=>x.id===p.id),'product not found by its name: '+p.id);
// Work listings link to the company's work tab; generic filter words offer the full Paid work search first.
assert.ok(search('statistics',{types:['work']}).every(r=>/^#company\/[a-z0-9_-]+\/work$/.test(r.href)));
const remote=view('remote')[0];assert.equal(remote.action,'work');assert.equal(remote.query,'remote');
run(`state.workQuery='remote'`);assert.ok(remote.name.includes(String(run('filteredWork().length'))),'Listing count matches the Paid work page');run(`state.workQuery=''`);
// Results stay grouped by type, and text is escaped before highlighting.
const types=search('ai').map(r=>r.type);assert.equal(types.join(),types.filter((t,i)=>i===0||t!==types[i-1]).flatMap(t=>types.filter(x=>x===t)).join());
assert.equal(run(`siteSearchMark('Scale AI',['sc'])`),'<mark>Sc</mark>ale AI');
assert.ok(!run(`siteSearchMark('<img src=x onerror=alert(1)>',['img'])`).includes('<img'),'Highlighting escapes markup');
console.log(JSON.stringify({companies:data.companies.length,average_letters_until_enter_opens_company:+(letters/data.companies.length).toFixed(2),listings:routes.length,products:products.length,browser_verified:false}));
'''
        result = run_stub(checks)
        self.assertEqual(result.returncode, 0, result.stderr)
        print(result.stdout.strip())

    def test_results_list_is_not_a_tab_stop(self):
        # The field owns the keyboard (a combobox). A scrolling list without tabindex="-1" becomes a Tab stop
        # where the arrow keys only scroll and Enter does nothing.
        template = (ROOT / "web/index.html").read_text()
        field = re.search(r'<input id="site-search-input"[^>]*>', template).group()
        listbox = re.search(r'<div id="site-search-results"[^>]*>', template).group()
        for attribute in ('role="combobox"', 'aria-controls="site-search-results"', 'aria-expanded="false"', 'aria-autocomplete="list"'):
            self.assertIn(attribute, field)
        for attribute in ('role="listbox"', 'tabindex="-1"', 'aria-label="Search results"', "hidden"):
            self.assertIn(attribute, listbox)

    def test_search_dialog_keyboard(self):
        checks = r'''
Object.defineProperty(location,'href',{get:()=>`https://example.test/explore/${location.hash}`});
run('initialize()');
// A little more DOM than the stub has: options read back from the rendered list, synthetic input events.
context.Event=class{constructor(type,init={}){this.type=type;this.bubbles=Boolean(init.bubbles);this.isTrusted=false;}};
node('work-search').dispatchEvent=function(event){event.target=this;this.callbacks[event.type]?.(event);};
node('site-search-input').select=()=>{};
const options=new Map();
const option=id=>{if(!options.has(id)){const classes=new Set(),el={id,classes,setAttribute(k,v){this[k]=v;},scrollIntoView(){},classList:{toggle:(c,on)=>on?classes.add(c):classes.delete(c),remove:c=>classes.delete(c)}};options.set(id,el);}return options.get(id);};
const rendered=()=>[...node('site-search-results').innerHTML.matchAll(/<div class="[^"]*" id="(site-search-option-\d+)" role="option"/g)].map(m=>m[1]);
const anyAll=document.querySelectorAll;
document.querySelectorAll=s=>s==='#site-search-results [role=option]'?rendered().map(option):anyAll(s);
const dialog=node('site-search'),input=node('site-search-input'),opener=node('site-search-open'),list=node('site-search-results');
dialog.contains=element=>[dialog,input,list,node('site-search-close')].includes(element)||[...options.values()].includes(element);
const items=()=>plain(run('siteSearchItems'));
const type=q=>{input.value=q;input.callbacks.input({type:'input',target:input});options.clear();};
const press=(key,extra={})=>{let prevented=false;input.callbacks.keydown({key,target:input,isComposing:false,preventDefault(){prevented=true;},...extra});return prevented;};
const active=()=>input['aria-activedescendant'];
const selected=()=>rendered().filter(id=>option(id)['aria-selected']==='true');
const open=()=>{dialog.open=false;opener.callbacks.click();};
const closeEvent=()=>dialog.callbacks.close();

// Opening shows suggestions: one option per item, numbered in order, and the field says the list is open.
open();
assert.equal(dialog.open,true);assert.equal(opener['aria-expanded'],'true');
const suggested=items();
assert.ok(suggested.length>=4,'Search opens with suggestions');
assert.deepEqual(rendered(),suggested.map((_,i)=>'site-search-option-'+i),'One option per item, in order');
assert.equal(input['aria-expanded'],'true');assert.equal(list.hidden,false);assert.equal(active(),undefined);
assert.equal(node('site-search-message').textContent,'Type a name or a role. Press Enter to open the first result.');
// Enter on an empty field opens nothing and keeps the dialog open.
const before=location.hash;
assert.equal(press('Enter'),true);assert.equal(location.hash,before);assert.equal(dialog.open,true);
// A typed query lists its matches; the arrows move through them and wrap at both ends.
type('mercor');
const results=items(),n=results.length;
assert.equal(results[0].href,'#company/mercor');assert.ok(n>=2,'Enough options to wrap');
assert.equal(rendered().length,n);assert.equal(input['aria-expanded'],'true');assert.equal(active(),undefined);
assert.equal(press('ArrowUp'),true);assert.equal(active(),'site-search-option-'+(n-1),'ArrowUp from the field starts at the last option');
assert.deepEqual(selected(),['site-search-option-'+(n-1)]);assert.ok(option('site-search-option-'+(n-1)).classes.has('is-active'));
press('ArrowDown');assert.equal(active(),'site-search-option-0','ArrowDown wraps from the last option to the first');
assert.deepEqual(selected(),['site-search-option-0']);assert.ok(!option('site-search-option-'+(n-1)).classes.has('is-active'));
press('ArrowDown');assert.equal(active(),'site-search-option-1');
press('ArrowUp');press('ArrowUp');assert.equal(active(),'site-search-option-'+(n-1),'ArrowUp wraps from the first option to the last');
press('ArrowDown');assert.equal(active(),'site-search-option-0');
// Typing again starts over with no active option.
type('mercor');assert.equal(active(),undefined);assert.equal(selected().length,0);
// Enter while composing text (an input method editor) is left alone.
assert.equal(press('Enter',{isComposing:true}),false);assert.equal(dialog.open,true);
// Enter opens the active option and closes the dialog; closing hands the expanded state back to the button.
press('ArrowDown');press('ArrowDown');const second=results[1];
assert.equal(press('Enter'),true);assert.equal(dialog.open,false);assert.equal(location.hash,second.href);
closeEvent();assert.equal(opener['aria-expanded'],'false');
// With no active option, Enter opens the first result.
open();type('labelbox');assert.equal(press('Enter'),true);assert.equal(location.hash,'#company/labelbox');assert.equal(dialog.open,false);
// Escape clears a typed query and keeps the dialog open; on an empty field it is left to the dialog, which closes.
open();type('scale');assert.ok(items().length>0);
assert.equal(press('Escape'),true);assert.equal(input.value,'');assert.equal(dialog.open,true);
assert.equal(rendered().length,suggested.length,'Clearing the query brings back the suggestions');
assert.equal(node('site-search-message').textContent,'Type a name or a role. Press Enter to open the first result.');
assert.equal(press('Escape'),false,'Escape on an empty field is not taken from the dialog');
// No match: the message says so, and the list offers ways to browse instead.
type('zzqxv');assert.ok(node('site-search-message').textContent.startsWith('No match for'));
assert.ok(items().length>0&&items().every(i=>i.rank===undefined));assert.equal(input['aria-expanded'],'true');
// "See all N listings" sets up the Paid work page before it hands over the query.
type('remote');const all=items().findIndex(i=>i.action==='work');assert.ok(all>=0,'Paid work action offered');
run(`globalThis.workSetupSaw=null;PAGE_SETUP.work=[()=>{globalThis.workSetupSaw=document.getElementById('work-search').value;}]`);
node('work-search').value='';run(`state.workQuery=''`);
for(let i=0;i<=all;i++)press('ArrowDown');assert.equal(active(),'site-search-option-'+all);
assert.equal(press('Enter'),true);
assert.equal(run('workSetupSaw'),'','The Paid work page is set up before its search field is filled');
assert.equal(run('PAGE_SETUP.work.length'),0);
assert.equal(node('work-search').value,'remote');assert.equal(run('state.workQuery'),'remote');
assert.equal(location.hash,'#work?q=remote');assert.equal(dialog.open,false);
// The overview's business group links set up the company list before they set its group field.
const key=run('Object.keys(MODEL_GROUPS)[0]');
run(`globalThis.listSetupSaw=null;PAGE_SETUP.companies=[()=>{globalThis.listSetupSaw=document.getElementById('category').value;}]`);
node('category').value='';
const link={tagName:'A',dataset:{categoryJump:key},closest:()=>null,matches:()=>false};
for(const handler of documentCallbacks.click||[])handler({target:{closest:s=>s==='[data-category-jump]'?link:null,matches:()=>false},button:0,defaultPrevented:false});
assert.equal(run('listSetupSaw'),'','The company list is set up before its group field is set');
assert.equal(node('category').value,key);assert.equal(run('state.category'),key);
console.log(JSON.stringify({suggestions:suggested.length,mercor_results:n,browser_verified:false}));
'''
        result = run_stub(checks)
        self.assertEqual(result.returncode, 0, result.stderr)
        print(result.stdout.strip())


if __name__ == "__main__":
    unittest.main()
