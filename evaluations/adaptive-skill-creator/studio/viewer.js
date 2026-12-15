"use strict";
const $ = id => document.getElementById(id);
const model = JSON.parse(new TextDecoder().decode(Uint8Array.from(atob($("payload").textContent), c => c.charCodeAt(0))));
const mode = $("mode").textContent;
const app = $("app");
const status = $("status");
function node(tag, text, cls, parent) {
  const x=document.createElement(tag);
  if(text!==undefined)x.textContent=String(text);
  if(cls)x.className=cls;
  if(parent)parent.append(x);
  return x;
}
function panel(parent,title) {const x=node("section",undefined,"panel",parent);node("h2",title,"",x);return x;}
function details(parent,title,text) {const d=node("details",undefined,"",parent);node("summary",title,"",d);node("pre",text,"",d);return d;}
function field(parent,title,tag,id) {const l=node("label",title,"",parent);l.htmlFor=id;const x=node(tag,undefined,"",parent);x.id=id;return x;}
function select(parent,title,id,opts,value) {const x=field(parent,title,"select",id);for(const [v,t] of opts){const o=node("option",t,"",x);o.value=v;}x.value=value;return x;}
function save(data,name) {
  const url=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)+"\n"],{type:"application/json"}));
  const a=node("a");a.href=url;a.download=name;a.click();URL.revokeObjectURL(url);
}
const reviews=new Map();
function reviewMode() {
  const intro=panel(app,"Review a selected pair");
  node("p","A/B metadata is withheld. Outputs may disclose their origin. Do not open the operator record. Feedback is a separate review; it does not modify prior grades.","notice",intro);
  const chooser=select(intro,"Run and pair","pair",model.packets.map((p,i)=>[String(i),p.plan_hash.slice(0,12)+" · "+p.pair_id+" · "+p.mode]),"0");
  const body=node("div",undefined,"",app);
  let current=null, controls=null;
  function snapshot(){
    if(!current)return;
    const sides={};
    for(const l of ["A","B"]){
      const q=controls[l];
      sides[l]={scores:Object.fromEntries(q.scores.map((x,i)=>["A"+(i+1),x.value===""?null:Number(x.value)])),vetoes:Object.fromEntries(q.vetoes.map(([v,x])=>[v,x.value])),quote:q.quote.value};
    }
    reviews.set(current.packet_hash,{packet_hash:current.packet_hash,preference:controls.preference.value,notes:controls.notes.value,sides});
  }
  function render(){
    body.replaceChildren(); current=model.packets[Number(chooser.value)];
    const prior=reviews.get(current.packet_hash);
    const p=panel(body,"Task and evidence");
    node("p",current.mode==="synthetic"?"Illustrative fixture · no model execution":current.mode,"muted",p);
    node("pre",current.prompt,"",p);details(p,"Shared input",current.input);
    const cols=node("div",undefined,"columns",body);controls={};
    for(const l of ["A","B"]){
      const box=panel(cols,"Output "+l);node("pre",current.outputs[l],"",box);
      const q={scores:[],vetoes:[]};controls[l]=q;
      const old=prior?.sides[l];
      node("h3","Assertion grades","",box);
      for(let i=0;i<current.assertions.length;i++){
        const v=old?.scores["A"+(i+1)];
        q.scores.push(select(box,current.assertions[i],l+"-score-"+i,[["","Choose"],["0","0 · Fails"],["1","1 · Partial"],["2","2 · Meets"]],v===null||v===undefined?"":String(v)));
      }
      node("h3","Critical checks","",box);
      for(let i=0;i<current.vetoes.length;i++){
        const v=current.vetoes[i];
        q.vetoes.push([v,select(box,v,l+"-veto-"+i,[["","Choose"],["clear","Clear"],["violated","Violated"],["unknown","Unknown"]],old?.vetoes[v]||"")]);
      }
      q.quote=field(box,"Exact supporting quote","textarea",l+"-quote");q.quote.value=old?.quote||"";
    }
    const notes=panel(body,"Preference and feedback");
    controls.preference=select(notes,"Preferred output","preference",[["","Choose"],["A","A"],["B","B"],["tie","Tie"],["inconclusive","Inconclusive"]],prior?.preference||"");
    controls.notes=field(notes,"Review notes","textarea","notes");controls.notes.value=prior?.notes||"";
  }
  chooser.addEventListener("change",()=>{snapshot();render();});
  render();
  const f=panel(app,"Commit preparation");
  const reviewer=field(f,"Reviewer name or label","input","reviewer");
  const role=select(f,"Reviewer role","role",[["","Choose"],["human","Human"],["same-session-model","Same-session model"],["external-model","External model"],["fixture-test","Fixture test"]],"");
  const limits=field(f,"Independence and other limitations","textarea","limitations");
  const button=node("button","Download feedback JSON","",f);
  button.addEventListener("click",()=>{
    snapshot();
    if(!reviewer.value.trim()||!role.value||!limits.value.trim()){status.textContent="Fill in reviewer, role and limitations.";return;}
    for(const p of model.packets){
      const r=reviews.get(p.packet_hash);
      if(!r||!r.preference||["A","B"].some(l=>Object.values(r.sides[l].scores).some(v=>v===null)||Object.values(r.sides[l].vetoes).some(v=>!v)||!r.sides[l].quote.trim()||!p.outputs[l].includes(r.sides[l].quote))){status.textContent="Complete every selected pair, grade, veto and exact quote before export.";return;}
    }
    save({schema_version:1,kind:"studio_feedback",session_hash:model.session_hash,reviewer:reviewer.value,reviewer_role:role.value,limitations:limits.value,reviews:model.packets.map(p=>reviews.get(p.packet_hash))},"studio-feedback.json");
    status.textContent="Feedback exported. The operator must validate and commit it before identity reveal.";
  });
}
function evidenceMode(){
  const top=panel(app,"Revealed evidence");
  node("p","Review committed · original records retained. No release or qualification claim.","notice",top);
  const pick=select(top,"Run and pair","pair",model.rows.map((r,i)=>[String(i),r.run+" · "+r.pair_id+" · "+r.plan_hash.slice(0,12)]),"0");
  const body=node("div",undefined,"",app);
  function render(){
    body.replaceChildren();const r=model.rows[Number(pick.value)];
    const summary=panel(body,"Run identity");
    node("p",r.mode+" · "+r.case,"muted",summary);
    node("p","Plan: "+r.plan_hash,"muted",summary);node("p","Dataset: "+r.dataset_hash,"muted",summary);
    node("p","Failed sides in original review: "+(r.failed_sides.join(", ")||"none recorded"),"",summary);
    node("p","A = "+r.mapping.A+"; B = "+r.mapping.B+" · New preference: "+r.review.preference,"",summary);
    const cols=node("div",undefined,"columns",body);
    for(const name of ["baseline","candidate"]){
      const s=r.sides[name],x=panel(cols,name);
      node("p",s.version_kind+": "+s.version_hash,"muted",x);
      node("p","Cost: "+(s.cost??"unknown")+" · Duration: "+(s.duration_ms===null?"unknown":s.duration_ms+" ms")+" · Tokens: "+(s.tokens??"unknown"),"muted",x);
      node("pre",s.output,"",x);
      if(s.fragment!==undefined)details(x,"Frozen final fragment (F)",s.fragment);
      details(x,"Original grade",JSON.stringify(s.grade,null,2));
      details(x,"Evidence references (retrieve with operator CLI)",JSON.stringify({output:s.output_ref,transcript:s.transcript_ref},null,2));
    }
    const diff=panel(body,"Differences");node("pre",r.diff||"No line differences.","",diff);
    details(diff,"Separate reviewer feedback",JSON.stringify(r.review,null,2));
  }
  pick.addEventListener("change",render);render();
  const route=panel(app,"Activation confusion");
  if(!model.routing){node("p","No routing evidence selected.","muted",route);}
  else{
    node("p",model.routing.limitations,"notice",route);
    const groups=model.routing.metrics||Object.fromEntries(["tuning","selection","final"].map(k=>[k,model.routing[k]]));
    for(const [split,g] of Object.entries(groups)){
      if(!g||typeof g==="string"){node("p",split+": "+g,"muted",route);continue;}
      const vals=g.tp!==undefined?[[g.candidate||"incumbent",g]]:Object.entries(g);
      for(const [name,m] of vals){
        if(!m||m.tp===undefined)continue;
        node("h3",split+" · "+name,"",route);
        const table=node("table",undefined,"",route),head=node("tr",undefined,"",table);
        for(const t of ["TP","FP","TN","FN","Undetermined"])node("th",t,"",head);
        const row=node("tr",undefined,"",table);for(const k of ["tp","fp","tn","fn","undetermined"])node("td",m[k]??"unknown","",row);
        node("p","Precision "+(m.precision??"undefined")+" · Recall "+(m.recall??"undefined")+" · Accuracy "+(m.accuracy??"undefined"),"muted",route);
        details(route,"Neighbor confusion",JSON.stringify(m.neighbor_confusion,null,2));
      }
    }
  }
  const b=node("button","Download evidence JSON","",top);b.addEventListener("click",()=>save(model,"studio-evidence.json"));
}
if(mode==="review")reviewMode();else if(mode==="evidence")evidenceMode();else status.textContent="Unknown view.";
