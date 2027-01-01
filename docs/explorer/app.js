"use strict";
const D=window.LAB_DATA;
const $=id=>document.getElementById(id);
const node=(tag,txt,cls)=>{const e=document.createElement(tag);if(txt!==undefined&&txt!==null)e.textContent=txt;if(cls)e.className=cls;return e};
const put=(parent,...children)=>children.forEach(c=>parent.append(c));
const clear=id=>{const e=$(id);e.replaceChildren();return e};
const str=x=>String(x).replaceAll("_"," ");
const num=x=>Number(x).toLocaleString("en-US");
const money=x=>Number(x).toLocaleString("en-US",{style:"currency",currency:"USD",maximumFractionDigits:0});
const pct=x=>(x*100).toFixed(1)+"%";
const short=s=>s?s.slice(0,12)+"…":"—";
const badge=x=>{const y=String(x);const cl=y==="PASS"||y==="ADEQUATE"||y==="EXECUTED"||y==="CLOSED_IN_SIMULATION"?"pass":y==="FAIL"?"fail":/UNKNOWN|EXCEPTION|REOPENED|NOT_ASSESSED|PARTIAL/.test(y)?"unknown":"";return node("span",str(y),"badge "+cl)};
const p=(s,cls)=>node("p",s,cls);
const code=s=>node("code",s);
const row=(...children)=>{const r=node("div",null,"rowline");put(r,...children);return r};
function details(label,children){const d=node("details",null,"detail");put(d,node("summary",label),...children);return d}
function cell(tr,...children){const td=node("td");put(td,...children);tr.append(td);return td}
function select(id,options,value,fn){const e=clear(id);for(const [v,t] of options){const o=node("option",t);o.value=v;e.append(o)}e.value=value;e.addEventListener("change",()=>fn(e.value));fn(value)}
function metric(v,t){const e=node("div",null,"metric");put(e,node("div",v,"metric-val"),node("div",t,"metric-label"));return e}
const local=D.benchmark[0];
put($("metrics"),metric(local.score.correct_claims+"/"+local.score.claims,"Control results · authored labels"),metric(local.score.correct_decisions+"/"+local.score.cases,"Risk recommendations · authored labels"),metric(local.maintenance.filter(r=>r.pass).length+"/"+local.maintenance.length,"Accelerated maintenance drills"),metric(D.scale.rows.filter(r=>r.match).length+"/"+D.scale.rows.length,"Scaled runs · two local engines"));
function riskPanel(target,d){
  const e=node("div",null,"risk-block"),a=node("div"),b=node("div");
  put(a,node("div","Assumed state · "+str(d.assumed_state),"risk-state"),node("div",money(d.current.mean_annual_loss),"money"),node("div","Illustrative mean annual loss · USD","risk-label"),p(d.scenario,"sub"));
  function bar(label,value,mark){
    const holder=node("div",null,"bar-row"),labels=node("div",null,"bar-label"),track=node("div",null,"bar"),fill=node("div",null,"bar-fill"+(value>mark?" hot":"")),line=node("div",null,"marker");
    fill.style.width=Math.min(100,Math.max(0,value*100))+"%";line.style.left=(mark*100)+"%";
    track.setAttribute("role","img");track.setAttribute("aria-label",label+" "+pct(value)+", appetite "+pct(mark));
    put(labels,node("span",label),node("strong",pct(value)));put(track,fill,line);put(holder,labels,track);return holder;
  }
  const lim=d.appetite.max_exceedance_probability;
  put(b,p("Probability of annual loss above "+money(d.appetite.annual_loss_threshold),"meta"),
    bar("Current",d.current.p_exceed_appetite,lim),bar("Assumed post-treatment",d.assumed_post_treatment.p_exceed_appetite,lim),
    p("White marker: appetite "+pct(lim)+" · assumed annual treatment cost "+money(d.annualized_treatment_cost),"meta"),
    details("Loss exceedance curve & assumptions",[...d.current.exceedance_curve.map(x=>row(node("span",money(x.loss),"meta"),node("span",pct(x.probability),"meta"))),p("Conditional probability inputs: "+d.conditional_probability.map(pct).join(" / "),"meta"),p(d.approval,"meta"),code(d.decision_id)]));
  const dec=node("div",null,"decision");put(dec,node("strong",str(d.recommendation)),p("Advisory only · approval not granted"));
  put(e,a,b,dec);target.append(e);
}
function drawCase(id){
  const c=D.cases.find(v=>v.id===id);
  $("case-scope").textContent=c.id+" · "+c.scope;$("case-description").textContent=c.description;
  $("case-period").textContent=c.period.map(x=>x.slice(0,10)).join(" → ")+" · as of "+c.as_of.slice(0,10);
  const obs=clear("observations"),ctl=clear("controls"),claims=clear("claims");
  for(const r of c.receipts){
    for(const ev of r.evidence){
      const item=node("div",null,"control-item");
      const crit=node("div",null,"criterion-list");
      Object.entries(ev.criteria||{}).forEach(([k,v])=>crit.append(node("span",str(k)+(v?" ✓":" —"),v?"":"no")));
      put(item,row(node("span",ev.source.toUpperCase(),"source-title"),badge(ev.status)),p(ev.reason||"","meta"),
        crit,details("Inspect normalized observations",[code(ev.digest||"No source digest"),node("pre",JSON.stringify(ev.normalized_rows||[],null,2))]));obs.append(item);
    }
    const m=D.controls.find(x=>x.id===r.control_id);const item=node("div",null,"control-item");
    put(item,row(node("span",r.control_id+" · v"+r.control_version,"source-title"),badge(r.result)),node("strong",m.title),p(r.reason),
      details("Test assertion & subject results",[p(m.assertion),...r.subjects.map(s=>row(node("span",s.subject+" · "+s.reason,"meta"),badge(s.outcome))),code(r.receipt_id)]));
    ctl.append(item);
  }
  riskPanel(clear("risk"),c.decision);
  $("claim-count").textContent=c.eligible+" eligible claims → "+c.unique+" unique receipts";
  for(const [id,scope,status,reason,receipt,mapping,implementation,procedure] of c.claims){
    const tr=node("tr");cell(tr,node("strong",id),p(D.claim_statements[id]),p(scope,"meta"));cell(tr,badge(status),p(reason));
    cell(tr,node("span",receipt?receipt+" · receipt linked":"No eligible receipt"),p([mapping,implementation,procedure].filter(Boolean).join(" / ")||"No reviewed mapping","meta"));
    claims.append(tr);
  }
}
select("case-select",D.cases.map(c=>[c.id,c.id+" · "+c.description]),"F04",drawCase);
// Welcome links select the existing fixture before following the native #trace anchor.
for(const id of ["F01","F04","F06","F05"]){
  $("guide-"+id.toLowerCase()).addEventListener("click",()=>{$("case-select").value=id;drawCase(id)});
}

for(const e of D.review.events){
  const el=node("div",null,"timeline-item");put(el,row(badge(e.disposition),node("span",e.as_of.slice(0,10),"meta")),p(e.reason),p("Original condition: "+e.observed_condition,"meta"));$("timeline").append(el)
}
const re=$("reuse"),reuse=D.reuse;
put(re,node("div",reuse.source_requests+" → "+reuse.planned_collections,"reuse-val"),p("Reviewed collection plan. "+reuse.avoided_duplicate_asks+" duplicate asks avoided in the plan; no time savings measured."),
  details("Inspect consolidated requests",reuse.groups.map(g=>row(node("span",g.requests.join(" + "),"source-title"),node("span",g.context.audience,"meta")))),
  p("Changing the audience yields "+reuse.changed_audience_collections+" collections. Revising the contract without review yields "+reuse.changed_contract_collections+".","meta"));
for(const c of D.benchmark){
  const tr=node("tr");cell(tr,node("strong",c.name));cell(tr,badge(c.status));cell(tr,p(c.score?c.score.correct_claims+"/"+c.score.claims+" control labels; "+c.score.correct_decisions+"/"+c.score.cases+" recommendations"+(c.boundary?". "+c.boundary:"")+".":c.reason));$("comparison").append(tr);
}
for(const [n,s,t] of [["Eramba Community self-hosted","NOT_RUN","Free isolated edition trial remains pending. Import drafts and equivalent-workload protocol exist."],["NovaTrust reference evaluator","EXECUTED SUBSET","Pinned source subset; two common subjects and two missing/stale diagnostics agree. Not a deployment."]]){
 const tr=node("tr");cell(tr,node("strong",n));cell(tr,badge(s));cell(tr,p(t));$("comparison").append(tr)
}
for(const c of D.nova.cases){
 const tr=node("tr");cell(tr,node("strong",c.id),p(str(c.cohort)),p("Evidence: "+str(c.evidence)));cell(tr,c.expected?badge(c.expected):node("span","Excluded","meta"));cell(tr,badge(c.domain_owned));cell(tr,badge(c.novatrust));$("nova-cases").append(tr)
}
const nb=D.nova.novatrust_baseline,nr=D.nova.novatrust_retest;
$("nova-note").textContent="NovaTrust's own baseline: "+nb.PASS+" PASS / "+nb.FAIL+" FAIL / "+nb.UNKNOWN+" UNKNOWN. Retest: "+nr.PASS+" PASS / "+nr.FAIL+" FAIL / "+nr.UNKNOWN+" UNKNOWN. N05 excluded: no equivalent eligible population. No comparative efficiency measured.";
select("population",[...new Set(D.scale.rows.map(r=>r.population))].map(x=>[String(x),num(x)+" subjects per control population"]),"25000",value=>{
 const rows=D.scale.rows.filter(r=>r.population===Number(value));const sum=clear("scale-summary");
 put(sum,node("strong",rows.filter(r=>r.match).length+"/"+rows.length+" matched"),p("Oracles independently generate expected subject counts and failing IDs. Missing data abstains, not passes."));
 const tb=clear("scale-rows");for(const r of rows){
   const tr=node("tr");cell(tr,node("strong",str(r.variant)),p(r.backend));
   for(const name of ["AC-001","CM-001"]){const c=r.controls[name];cell(tr,badge(c.status),p(num(c.observed_subjects)+" observed · "+num(c.failed_subjects)+" failed"))}
   cell(tr,node("span",r.elapsed_seconds.toFixed(3)+" s"),p((r.python_traced_peak_bytes/1048576).toFixed(2)+" MiB traced","meta"));tb.append(tr)
 }
});
select("ibmi-select",D.ibmi.map(r=>[r.case,r.case+" · "+r.description]),"I07",id=>{
 const r=D.ibmi.find(x=>x.case===id),e=clear("ibmi-control");
 $("ibmi-description").textContent=r.description;
 put(e,row(node("span",D.ibmi_control.id+" · v"+D.ibmi_control.version,"source-title"),badge(r.receipt.result)),p(r.receipt.reason||""),p(D.ibmi_control.assertion,"sub"));
 for(const s of r.receipt.subjects||[])put(e,row(node("span",s.subject+" · "+(s.reason||""),"meta"),badge(s.result||s.outcome)));
 put(e,details("Receipt identifier",[code(r.receipt.receipt_id)]));
 riskPanel(clear("ibmi-risk"),r.decision);
});
$("contract-hash").textContent=D.contract_digest;$("bundle-hash").textContent=D.bundle_digest;
const challenges=D.challenges.cases;
put($("challenge-summary"),node("div",challenges.filter(c=>c.match).length+"/"+challenges.length,"reuse-val"),p("Matched authored defensive expectations; not adversarial certification or independent testing.","sub"));
const showOutcome=v=>Array.isArray(v)?v.join(" / "):String(v);
for(const c of challenges){const tr=node("tr");cell(tr,node("strong",c.id),p(c.challenge));cell(tr,node("span",showOutcome(c.expected)),p(showOutcome(c.observed)),badge(c.match?"PASS":"FAIL"));$("challenge-rows").append(tr)}
const analytic=D.sensitivity.analytic_checks;
put($("analytic-summary"),node("div",analytic.filter(c=>c.within_5_percent).length+"/"+analytic.length,"reuse-val"),p("Maximum relative difference: "+pct(Math.max(...analytic.map(c=>c.relative_error)))+" · diagnostic tolerance 5%.","sub"));
for(const c of analytic){const tr=node("tr");cell(tr,node("strong",str(c.state)));cell(tr,node("span",money(c.simulated_mean)));cell(tr,node("span",money(c.analytic_mean)));cell(tr,node("span",pct(c.relative_error)));$("analytic-rows").append(tr)}
select("sensitivity-select",D.sensitivity.variants.map(v=>[v.id,v.id+" · "+v.changed_assumption]),"S01",id=>{
 const v=D.sensitivity.variants.find(x=>x.id===id),e=clear("sensitivity-result"),g=node("div",null,"sensitivity-grid");
 put(g,metric(money(v.current_mean),"Current illustrative mean annual loss"),metric(money(v.post_treatment_mean),"Assumed post-treatment mean"),metric(money(v.net_benefit),"Expected avoided loss less annual treatment cost"),metric(pct(v.current_exceedance),"Current exceedance"),metric(pct(v.post_treatment_exceedance),"Post-treatment exceedance"),metric(pct(v.appetite),"Maximum exceedance probability"));
 put(e,g,node("div",str(v.recommendation),"decision"),p("All inputs are fictional. Recommendation is a rule-driven prompt for human review, not risk acceptance.","meta"));
});
put($("field-readiness"),row(node("strong","External field trial"),badge(D.field.external_product_results)),p(D.field.tasks+" opaque tasks · "+D.field.required_control_outcomes+" outcomes · "+D.field.required_risk_recommendations+" recommendations · "+D.field.maintenance_drills+" maintenance drills."),p("Unexecuted: operator time, independent review and comparative cost remain unmeasured.","meta"));
