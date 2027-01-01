// Offline DOM-contract test. Not a browser, layout, or accessibility test.
const fs = require("node:fs"), vm = require("node:vm"), path = require("node:path"), assert = require("node:assert/strict");
const dir=path.join(__dirname,"../docs/explorer");
class Element {
 constructor(tag){this.tagName=tag;this.children=[];this.style={};this.attrs={};this.listeners={};this.textContent="";this.value="";}
 append(...items){this.children.push(...items)}
 replaceChildren(){this.children=[];this.textContent=""}
 setAttribute(k,v){this.attrs[k]=v}
 addEventListener(k,v){this.listeners[k]=v}
 change(v){this.value=v;this.listeners.change();}
 get text(){return this.textContent+this.children.map(c=>c.text).join(" ");}
}
const ids=new Map([...fs.readFileSync(path.join(dir,"index.html"),"utf8").matchAll(/\bid="([^"]+)"/g)].map(m=>[m[1],new Element(m[1])]));
const get=id=>{assert(ids.has(id), "HTML is missing "+id);return ids.get(id)};
const ctx=vm.createContext({window:{},document:{createElement:tag=>new Element(tag),getElementById:get}});
for(const f of ["data.js","app.js"])vm.runInContext(fs.readFileSync(path.join(dir,f),"utf8"),ctx,{filename:f});
const data=ctx.window.LAB_DATA;
assert.match(get("case-scope").text,/F04/);
assert.match(get("risk").text,/RECOMMEND TREATMENT/);
for(const c of data.cases){
 get("case-select").change(c.id);
 assert.match(get("case-scope").text,new RegExp(c.id));
 assert.equal(get("claims").children.length,10);
 assert.equal(get("controls").children.length,2);
 assert.ok(get("risk").text.includes(c.decision.recommendation.replaceAll("_"," ")));
}
for(const n of [50,500,5000,25000]){
 get("population").change(String(n));
 assert.equal(get("scale-rows").children.length,6);
 assert.match(get("scale-summary").text,/6\/6 matched/);
}
for(const c of data.ibmi){
 get("ibmi-select").change(c.case);
 assert.ok(get("ibmi-control").text.includes(c.receipt.result));
 assert.ok(get("ibmi-risk").text.includes(c.decision.recommendation.replaceAll("_"," ")));
}
assert.equal(get("nova-cases").children.length,5);
assert.equal(get("timeline").children.length,4);
console.log("Explorer DOM contract: 20 assurance cases, 4 population selections, 8 IBM i cases, 5 peer rows, 4 review events.");
assert.equal(get("challenge-rows").children.length,15);
assert.equal(get("analytic-rows").children.length,4);
for(const v of data.sensitivity.variants){get("sensitivity-select").change(v.id);assert.ok(get("sensitivity-result").text.includes(v.recommendation.replaceAll("_"," ")));}
assert.match(get("field-readiness").text,/NOT RUN/);
console.log("Explorer assurance: 15 defensive challenges, 4 analytic checks, 5 sensitivity scenarios, field readiness.");
for(const id of ["F01","F04","F06","F05"]){
  get("guide-"+id.toLowerCase()).listeners.click();
  assert.equal(get("case-select").value,id);
  assert.match(get("case-scope").text,new RegExp(id));
  const c=data.cases.find(c=>c.id===id);
  assert.ok(get("risk").text.includes(c.decision.recommendation.replaceAll("_"," ")));
}
console.log("Welcome guide: four linked cases update the selector and risk trace.");
