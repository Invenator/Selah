const fs=require('fs');
const src=fs.readFileSync(require('path').join(__dirname,'..','project','AndroidPrototype.dc.html'),'utf8');
const js=src.split(/data-props='[^']*'>/)[1].split('</script>')[0];
global.document={fonts:null};
class DCLogic{constructor(p){this.props=p;this.state={}} setState(o){this.state={...this.state,...o}}}
const Component=new Function('DCLogic','document','setTimeout', js+'\nreturn Component;')(DCLogic,global.document,()=>{});
function run(props, steps){
  const c=new Component(props); let v=c.renderVals();
  for(const s of steps){ const f=s(v); f&&f(); v=c.renderVals(); }
  return v;
}
let v=run({screen:'welcome'},[v=>v.begin, v=>v.go_past, v=>v.past[3].open, v=>v.openAa, v=>v.steps[4].pick, v=>v.appear[2].pick, v=>v.closeSheet, v=>v.back]);
console.log('after flow: view past?', v.dPast, 'reader', v.mReader, 'step', v.fs.body, 'dark bg', v.t.bg);
v=run({screen:'settings'},[v=>v.toggleReminder, v=>v.preContinue, v=>v.allow, v=>v.hourRows[3].pick, v=>v.minRows[4].pick, v=>v.apRows[3].pick]);
console.log('reminder', v.remOn, v.timeLabel, v.wheelOpen, v.apRows.map(r=>r.label));
v=run({screen:'today'},[v=>v.week[2].pick]);
console.log('today->reader', v.mReader, v.rd.title, v.rd.dateLabel);
v=run({screen:'today'},[v=>v.openMonth, v=>v.month[10].pick]);
console.log('month pick', v.mReader, v.rd.title, v.rd.dateLabel);
v=run({screen:'today', state:'error'},[v=>v.retry]);
console.log('retry', v.todayNormal);
v=run({screen:'settings'},[v=>v.toggleReminder, v=>v.preContinue, v=>v.deny]);
console.log('denied', v.remDenied, v.remOn);
v=run({screen:'reader',date:'18',from:'past'},[v=>v.go_past]);
console.log('tap current tab pops', v.mReader, v.dPast);
v=run({screen:'settings'},[v=>v.toggleReminder, v=>v.preContinue, v=>v.deny]);
console.log('android deny snack', v.snackOn, v.remOn);
v=run({screen:'settings', reminder:'on'},[v=>v.openTime, v=>v.tp.nums[9].pick, v=>v.tp.nums[6].pick, v=>v.tp.setPM, v=>v.tpOk]);
console.log('time', v.timeLabel, v.sTime);
v=run({screen:'reader', date:'18', from:'past', peek:'0.5'},[]);
console.log('peek', v.rTransform, v.dPast, v.backdrop);
v=run({screen:'reader', date:'18', from:'past', fontScale:'2'},[]);
console.log('font2', v.fs.body, v.fs.title, v.u.f11, v.u.f28, v.u.l20);
v=run({screen:'today'},[v=>v.openAa, v=>v.segSizes[4].pick]);
console.log('seg', v.fs.body, v.segSizes.map(s=>s.bg).join(','));
