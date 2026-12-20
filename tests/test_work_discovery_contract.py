"""Shared discovery selectors, literal query transfer, exports and URL history."""
import unittest

from test_site_search import run_stub


class WorkDiscoveryContractTests(unittest.TestCase):
    def test_displayed_primary_counts_share_the_approved_selection(self):
        result = run_stub(r'''
run('initialize()');
const expected=plain(run('w4DiscoveryGroups(workRouteRows())'));
const counts=JSON.parse(fs.readFileSync(path.join(root,'data/editorial-release.json'),'utf8')).counts;
const label=counts.named_listings+' named listings · '+counts.networks_programs+' networks and programs';
assert.equal(expected.named.length,counts.named_listings);assert.equal(expected.programs.length,counts.networks_programs);assert.equal(expected.primary.length,counts.work_routes);
assert.deepEqual(plain(run('storyWorkRows().map(r=>r.id)')),expected.primary.map(r=>r.id));
assert.deepEqual(plain(run('w4RouteGroups(workRouteRows()).primary.map(r=>r.id).sort()')),expected.primary.map(r=>r.id).sort());
assert.equal(run("siteSearchPages().find(page=>page.id==='work').meta"),label);
run("state.workQuery='Sage';state.workKind='named'");
assert.equal(run("siteSearchView('').flatMap(group=>group.items).find(item=>item.id==='work').meta"),label,'Suggested scope ignores prior filters');
for(const company of data.companies){const id=JSON.stringify(company.id);assert.deepEqual(plain(run(`workRouteSummary(${id}).primary.map(r=>r.id).sort()`)),plain(run(`w4DiscoveryGroups(workRoutesFor(${id})).primary.map(r=>r.id).sort()`)),company.id);}
assert.equal(run('new Set(storyWorkRows().map(r=>r.company_id)).size'),counts.providers);
assert.equal(run('workRouteRows().length'),counts.records,'All recorded research remains reachable');
for(const row of expected.closed.filter(route=>route.route_kind==='other_record'&&!['historical','closed','contributions','paused','no_route','inquiry','information'].includes(route.status)))assert.ok(!expected.primary.some(primary=>primary.id===row.id),row.id+' informational record cannot count as primary');
''')
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_literal_search_and_semantic_filters(self):
        result = run_stub(r'''
run('initialize()');
for(const query of ['C++','C#','café','cafe\u0301','研究','Python','remote','medical']){
 const expected=plain(run(`selectWorkRoutes(workRouteRows(),{q:${JSON.stringify(query)}}).map(r=>r.id)`));
 assert.equal(run(`siteSearchWorkCount(${JSON.stringify(query)})`),expected.length,query);
 const globals=plain(run(`siteSearch(${JSON.stringify(query)},{limit:500}).filter(x=>x.type==='work').map(x=>x.id)`));
 assert.ok(globals.every(id=>expected.includes(id)),query+' global results must be in destination selection');
 const action=plain(run(`siteSearchView(${JSON.stringify(query)})`)).flatMap(group=>group.items).find(item=>item.action==='work');
 if(expected.length){assert.equal(action.query,query);assert.equal(new URLSearchParams(action.href.split('?')[1]).get('q'),query);}
}
const fixture={company_id:'mercor',role:'C++ C# café 研究',status:'listed',pay_label:'$32–90 / hour equivalent',pay_basis:'per_completed_task',numeric_pay:true,pay_terms:{unit:'task',hourly_comparable:false},route_kind:'named_listing',engagement_type:'employment',arrangements:['remote','onsite']};
run(`globalThis.discoveryFixture=${JSON.stringify(fixture)}`);
for(const q of ['C++','C#','CAFÉ','cafe\u0301','研究'])assert.equal(run(`selectWorkRoutes([discoveryFixture],{q:${JSON.stringify(q)}}).length`),1,q);
assert.equal(run(`selectWorkRoutes([discoveryFixture],{q:'C++',type:'employment',arrangement:'onsite',pay:'task'}).length`),1);
assert.equal(run(`selectWorkRoutes([discoveryFixture],{pay:'hourly'}).length`),0,'Task equivalents are not actual hourly pay');
assert.equal(run(`selectWorkRoutes([discoveryFixture],{type:'contract'}).length`),0,'Pay never infers engagement');
assert.equal(run(`w4HourlyRange(discoveryFixture)`),null);
for(const id of ['terac.work.ml-scenarios','afterquery.work.people-programs-lead']){const destination=plain(run(`w4Destination(workRouteRows().find(r=>r.id===${JSON.stringify(id)}))`));assert.equal(destination.label,'Browse current company careers');assert.notEqual(destination.url,run(`workRouteRows().find(r=>r.id===${JSON.stringify(id)}).url`));}
const sageFront=run("workCard(workRouteRows().find(r=>r.id==='appen.work.sage-media'))").split('<details class="w4-details">')[0];assert.ok(sageFront.includes('Qualification tests and identity verification'));
const g2iFront=run("workCard(workRouteRows().find(r=>r.id==='g2i.work.senior-swe-training'))").split('<details class="w4-details">')[0];assert.ok(g2iFront.includes('Location sources conflict.'));
const summary=plain(run('summarizeWorkResults(workRouteRows())'));
const counts=JSON.parse(fs.readFileSync(path.join(root,'data/editorial-release.json'),'utf8')).counts;
assert.equal(summary.named,counts.named_listings);assert.equal(summary.programs,counts.networks_programs);
assert.equal(summary.careers,counts.career_pages);assert.equal(summary.outside,counts.other_company_jobs);
assert.equal(summary.total,counts.records);
assert.equal(summary.named+summary.programs+summary.careers+summary.outside+summary.other+summary.archived,summary.total);
assert.equal(run("w4FreshnessLabel(workRouteRows().find(r=>r.id==='appen.work.sage-media'))"),'Terms checked 8 Nov 2026');
run(`discoveryFixture.editorial_review={classified_on:'2099-01-01',receipts:[{id:'retrieval',approved:false,scope:'retrieval',result:'readable',checked_on:'2099-01-01'}]}`);
assert.equal(run('w4TermsReviewDate(discoveryFixture)'),null,'Classification/retrieval never refreshes terms');
''')
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_reconciled_work_appears_in_its_supported_pay_and_availability_filters(self):
        result = run_stub(r'''
run('initialize()');
const ids = criteria => plain(run(`selectWorkRoutes(workRouteRows(),${JSON.stringify(criteria)}).map(r=>r.id)`));
const named = ids({kind:'named'});
const past = ids({kind:'closed'});
const yearly = ids({type:'employment',pay:'yearly',arrangement:'onsite'});
const outside = ids({kind:'outside'});
const hourly = ids({kind:'named',type:'contract',pay:'hourly',arrangement:'remote'});
for(const slug of [
  'growth-associate','gtm-operations-lead','head-of-growth',
  'marketing-lead','recruiter','sales-operations-associate','senior-software-engineer-security-infrastructure','technical-recruiter'
]){
  const id = 'afterquery.work.' + slug;
  assert.ok(yearly.includes(id), id);
  assert.ok(!past.includes(id), id);
}
const engagement = 'afterquery.work.engagement-manager';
assert.ok(outside.includes(engagement));
assert.ok(!yearly.includes(engagement), 'Conflicting annual salary and OTE cannot enter the yearly filter');
assert.ok(named.includes('afterquery.work.senior-software-engineer-security-infrastructure'));
assert.ok(hourly.includes('g2i.work.senior-swe-training-7c54f48a'));
assert.ok(!hourly.includes('g2i.work.senior-swe-training'));
assert.ok(past.includes('g2i.work.senior-swe-training'));
const boards = ids({kind:'boards'});
assert.ok(boards.includes('appen.work.company-careers'));
assert.ok(!boards.includes('appen.work.us-job-board'));
assert.ok(past.includes('appen.work.us-job-board'));
const shopping = 'terac.work.ai-evaluator-shopping-assistant';
assert.ok(!hourly.includes(shopping));
assert.ok(past.includes(shopping));
const range = plain(run(`w4HourlyRange(workRouteRows().find(r=>r.id===${JSON.stringify(shopping)}))`));
assert.deepEqual(range, {currency:'$',low:30,high:30,open:false});
for(const id of ['afterquery.work.people-programs-lead', 'terac.work.rl-environment-creation',
                 'afterquery.work.business-operations-generalist','afterquery.work.corporate-counsel',
                 'afterquery.work.quality-control-lead','afterquery.work.research-program-manager',
                 'ooak.work.data-quality-specialist']){
  assert.ok(!outside.includes(id), id);
  assert.ok(past.includes(id), id);
  assert.ok(!named.includes(id), id);
}
''')
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_complete_url_contract_and_stale_writer_cancellation(self):
        result = run_stub(r'''
run('initialize()');
const value={q:'C++ C# café 研究 /?&=+%',kind:'named',type:'employment',pay:'hourly',arrangement:'onsite',sort:'checked'};
const hash=run(`workHashFor(${JSON.stringify(value)})`);
assert.deepEqual(plain(run(`workCriteriaFromHash(${JSON.stringify(hash)})`)),value);
for(const bad of ['#work?q=%E0%A4%A&kind=bogus&type=__proto__&pay=all&sort=unknown','#work?q=%FF%ZZ'])assert.doesNotThrow(()=>run(`workCriteriaFromHash(${JSON.stringify(bad)})`));
for(const arrangement of ['US listing evidence','unknown']){const hash='#work?arrangement='+encodeURIComponent(arrangement);assert.equal(run(`workCriteriaFromHash(${JSON.stringify(hash)}).arrangement`),'');assert.equal(run(`workHashFor({arrangement:${JSON.stringify(arrangement)}})`),'#work');location.hash=hash;run('syncWorkRoute()');assert.equal(run('state.workEligibility'),'');assert.equal(run('filteredWork().length'),window.WORK_ROUTES.routes.length);assert.equal(location.hash,'#work');}
let pending=[];context.setTimeout=callback=>{pending.push(callback);return pending.length};context.clearTimeout=()=>{};
location.hash='#work';history.state={stsEntryKey:'work-a'};run('syncWorkRoute()');
run(`state.workQuery='C++';state.workKind='named';queueWorkRoute()`);
const delayed=pending.at(-1);
location.hash='#companies';history.state={stsEntryKey:'companies-b'};run('cancelWorkRouteWrite()');delayed();
assert.equal(location.hash,'#companies','Late typing never rewrites the new route');
location.hash='#work';history.state={stsEntryKey:'work-a'};run('syncWorkRoute(true)');
assert.equal(run('state.workQuery'),'C++');assert.equal(run('state.workKind'),'named');
assert.equal(location.hash,'#work?q=C%2B%2B&kind=named');
location.hash='#work';history.state={stsEntryKey:'work-new'};run('syncWorkRoute(false)');
assert.equal(run('state.workQuery'),'','A new bare work link starts unfiltered');
assert.equal(run('state.workKind'),'');
''')
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_exports_share_visible_selected_results(self):
        result = run_stub(r'''
(async()=>{
run('initialize()');
const taskus=plain(run("currentCompanyResult('taskus')"));
const taskusObservation=plain(run("financialObservationFor('taskus')"));
const taskusSource='https://www.taskus.com/press-release/taskus-announces-fiscal-third-quarter-2026-results/';
assert.equal(taskus.id,taskusObservation.id);
assert.equal(taskus.id,'refresh.taskus.9m-2026-group-revenue');
assert.equal(taskus.value,929868000);assert.equal(taskus.period,'9M 2026');assert.equal(taskus.scope,'company');
assert.equal(taskus.scope_label,'Whole company');assert.equal(taskus.source_urls,taskusSource);
assert.equal(taskus.currency,'USD');assert.equal(taskusObservation.measure,'period_revenue');
assert.deepEqual(taskusObservation.period,{type:'year_to_date',label:'9M 2026',year:2026,start:'2026-01-01',end:'2026-09-30'});
assert.deepEqual(taskusObservation.source_ids,['refresh.source.taskus-q3-2026']);
const taskusH1=plain(run("window.BUSINESS_HEALTH.observations.find(row=>row.id==='refresh.taskus.h1-2026-group-revenue')"));
assert.equal(taskusH1.value,615121000);assert.equal(taskusH1.scope,'company');
assert.deepEqual(taskusH1.period,{type:'half_year',label:'H1 2026',year:2026,start:'2026-01-01',end:'2026-06-30'});
assert.deepEqual(taskusH1.source_ids,['taskus.source.q22026']);
assert.equal(taskusH1.evidence_checked_on,'2026-10-28','The new selected result preserves the separately dated H1 record');
location.hash='#work?q=Surge&kind=named';run('syncWorkRoute()');
const count=run('filteredWork().length');run('exportWorkCsv()');
const csv=await downloadedBlob.text();assert.ok(count>0,'Export regression fixture must contain real rows');
assert.equal(csv.trim().split(/\r?\n/).length,count+1);assert.ok(csv.includes('opportunity_kind'));assert.ok(csv.includes('search_query')&&csv.includes('Surge'));
assert.ok(csv.includes('terms_review_scope')&&csv.includes('original_application_url')&&csv.includes('assessment'));
location.hash='#work?q=Sage&kind=closed';run('syncWorkRoute();exportWorkCsv()');const sageCsv=await downloadedBlob.text();
for(const value of ['Up to $15 / hour','US residence','MacBook Pro','Qualification tests and identity verification','2026-11-08','key_terms'])assert.ok(sageCsv.includes(value),value+' must remain in the Sage export');
run('state.query="taskus";exportCsv()');const companyCsv=await downloadedBlob.text();
const companyLines=companyCsv.replace(/^\ufeff/,'').trim().split(/\r?\n/);
assert.equal(companyLines.length,2,'The selected-company export contains exactly one TaskUs row');
const cells=line=>[...line.matchAll(/"((?:[^"]|"")*)"(?:,|$)/g)].map(match=>match[1].replaceAll('""','"'));
const companyHeaders=cells(companyLines[0]),companyValues=cells(companyLines[1]);
assert.equal(companyValues.length,companyHeaders.length);
const exported=Object.fromEntries(companyHeaders.map((name,index)=>[name,companyValues[index]]));
assert.equal(exported.company_id,'taskus');assert.equal(exported.financial_value,'929868000');
assert.equal(exported.metric_period,'9M 2026');assert.equal(exported.metric_scope,'company');
assert.equal(exported.scope_label,'Whole company');assert.equal(exported.currency,'USD');
assert.equal(exported.financial_record_id,'refresh.taskus.9m-2026-group-revenue');
assert.equal(exported.financial_source_urls,taskusSource);
})().catch(error=>{console.error(error);process.exitCode=1});
''')
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == '__main__':
    unittest.main()
