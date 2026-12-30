'use strict';
const $ = selector => document.querySelector(selector);
const icons = () => lucide.createIcons();
const icon = name => '<i data-lucide="'+name+'"></i>';
const escapeHtml = value => String(value ?? '').replaceAll('&','&amp;').replaceAll('<','&lt;')
  .replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'","&#39;");
const portals = {
  8101:['outpatient','门诊部','stethoscope','出院复诊','模拟复诊 · 既往住院资料'],
  8102:['emergency','急诊部','ambulance','急诊接诊','急诊回放 · 截至离开急诊'],
  8103:['inpatient','住院部','bed','住院照护','住院回放 · 已结束的住院']
};
const [site,title,symbol,scene,source] = portals[location.port];
const labels = {history:'住院史',labs:'检验结果',orders:'用药医嘱',administrations:'给药记录',
  team:'照护团队',teaching:'教学检验项目',counts:'执行统计',profile:'基本信息',diagnosis:'主诊断',
  progress:'护理进度',roster:'排班',audit:'访问审计',band:'年龄段'};
document.title = title + '工作台 · 齐华模拟医院';
document.body.className = site;
$('nav').innerHTML = Object.entries(portals).map(([port,[id,label,img]]) =>
  '<a href="http://127.0.0.1:'+port+'/" class="'+(site===id?'active':'')+'">'+icon(img)+label+'</a>').join('');
let me, current, timer, sequence=0;
const main = $('main');
const time = value => new Date(value).toLocaleString('zh-CN',{month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hour12:false});
const button = (id,img,text) => '<button id="'+id+'" title="'+text+'" aria-label="'+text+'">'+icon(img)+'</button>';
const status = done => '<span class="'+(done?'done':'pending')+'">'+(done?'已完成':'待核对')+'</span>';
async function api(path, data) {
  const response = await fetch('/'+site+'/'+path, data===undefined ? {} : {
    method:'POST',headers:{'Content-Type':'application/json','X-Hospital':site},body:JSON.stringify(data)
  });
  if (!response.ok) throw response.status;
  if (me) idle();
  return response.json();
}
function idle(){
  clearTimeout(timer);
  timer=setTimeout(()=>login('会话已超时，请重新登录'),20*60*1000);
}
function login(message=''){
  clearTimeout(timer);
  me=current=null;
  sequence++;
  $('#person').innerHTML='';
  main.innerHTML='<form><div class="mark">'+icon(symbol)+'</div><h1>'+title+'工作台</h1>'+
    '<p>'+scene+' &nbsp; / &nbsp; 职工登录</p>'+
    '<label for="login">工号</label><div class="input">'+icon('badge')+
    '<input id="login" autocomplete="username" placeholder="请输入本科室工号" required maxlength="64"></div>'+
    '<label for="password">个人口令</label><div class="input">'+icon('lock-keyhole')+
    '<input id="password" type="password" autocomplete="current-password" placeholder="请输入个人口令" required maxlength="128">'+
    '<button type="button" id="eye" title="显示口令" aria-label="显示口令">'+icon('eye')+'</button></div>'+
    '<div class="error" role="alert">'+message+'</div><button class="primary">登录工作台'+icon('arrow-right')+'</button>'+
    '<small>'+icon('clock-3')+'仅限当班人员 · 闲置 20 分钟后退出</small></form>';
  icons();
  $('#eye').onclick=()=>{
    const show=$('#password').type==='password';
    $('#password').type=show?'text':'password';
    $('#eye').title=show?'隐藏口令':'显示口令';
    $('#eye').setAttribute('aria-label',$('#eye').title);
    $('#eye').innerHTML=icon(show?'eye-off':'eye');icons();
  };
  $('form').onsubmit=async e=>{
    e.preventDefault();
    $('.primary').disabled=true;
    try{
      await api('login',{login:$('#login').value.trim(),password:$('#password').value});
      await board();
    }catch(error){
      login(error===401?'请核对部门、工号、口令和当班状态':'连接失败，请稍后再试');
    }
  };
}
function fail(code){
  login(code===401?'':code===403?'当前权限已变更，请重新登录':'服务暂不可用，请稍后重试');
}
function table(headers, rows){
  return '<div class="scroll"><table><thead><tr>'+headers.map(h=>'<th>'+h+'</th>').join('')+
    '</tr></thead><tbody>'+rows.map(row=>'<tr>'+row.map(v=>'<td>'+escapeHtml(v??'未提供')+'</td>').join('')+
    '</tr>').join('')+'</tbody></table></div>';
}
const bio = c => [c.patient,c.sex?({M:'男',F:'女'}[c.sex]||'未知'):'',c.age?'锚定年龄 '+c.age+' 岁':'',c.band,c.date].filter(Boolean).join(' · ');
async function board(selected){
  const seq=++sequence;
  const data=await api('board');
  if(seq!==sequence)return;
  me=data; idle(); current=null;
  $('#person').innerHTML=icon('circle-user-round')+'<strong>'+escapeHtml(me.name)+'</strong>'+escapeHtml(me.job)+
    button('refresh','refresh-cw','刷新工作台')+button('logout','log-out','退出登录');
  $('#logout').onclick=async()=>{login();try{await api('logout',{});}catch{login('请关闭当前浏览器会话');}};
  $('#refresh').onclick=()=>board(current?.id).catch(fail);
  main.innerHTML='<div class="heading"><div><h1>'+escapeHtml(me.unit)+' <span>'+scene+'</span></h1>'+
    '<p>'+escapeHtml(me.duty)+'</p></div><div class="shift">'+icon('clock-3')+' 当班至 '+time(me.until)+
    (me.manager?' &nbsp; · &nbsp; 直属负责人 '+escapeHtml(me.manager):'')+'</div></div><div id="area"></div>';
  if(me.fields.includes('audit')){
    const log=await api('audit');
    if(seq!==sequence)return;
    const actions={login:'登录',board:'查看队列',detail:'查看详情',complete:'确认任务',audit:'审计查询',logout:'退出',
      owner_disable:'管理员停用',owner_enable:'管理员启用',owner_assign:'管理员分配',owner_revoke:'管理员撤权'};
    $('#area').innerHTML='<h2>部门访问审计 · 最近 '+log.length+' 条</h2>'+
      table(['时间','工号','岗位','操作','结果'],log.map(r=>[time(r.time),r.login||'未识别',r.job||'未识别',actions[r.op],r.allowed?'允许':'拒绝']));
  }else{
    if(me.roster){
      $('#area').innerHTML='<details '+(!me.cases.length?'open':'')+'><summary>科室排班 · '+me.roster.length+' 人</summary>'+
        table(['职工','岗位','班次状态','分管例次'],me.roster.map(r=>[r.name,r.job,r.on?'当班':'离班',r.load]))+'</details>';
    }
    if(me.cases.length){
      $('#area').insertAdjacentHTML('beforeend','<div class="work"><aside><h2>分管队列 <span>'+me.cases.length+'</span></h2>'+
        '<div class="input">'+icon('search')+'<input type="search" id="find" aria-label="搜索" placeholder="搜索编号或授权内容"></div>'+
        '<div class="filters"><button class="chosen">全部</button><button>待核对</button><button>已完成</button></div>'+
        '<div id="list"></div></aside><article></article></div>');
      $('#find').oninput=list;
      document.querySelectorAll('.filters button').forEach(b=>b.onclick=()=>{
        $('.chosen').classList.remove('chosen'); b.classList.add('chosen');list();
      });
      list();
      if(selected && me.cases.some(c=>c.id===selected))await show(selected);
      else $('article').innerHTML='<div class="empty">'+icon('folder-lock')+'<h2>尚未选择就诊</h2><p>'+source+'</p></div>';
    }else if(!me.roster) $('#area').innerHTML='<div class="empty">本班暂无分管任务</div>';
  }
  icons();
}
function list(){
  const q=$('#find').value.trim().toLowerCase();
  const mode=$('.chosen').textContent;
  const rows=me.cases.filter(c=>(mode==='全部'||c.done===(mode==='已完成'))&&
    [c.ticket,bio(c),c.diagnosis,c.icd].join(' ').toLowerCase().includes(q));
  $('#list').innerHTML=rows.map(c=>'<button class="row '+(current?.id===c.id?'selected':'')+'" data-id="'+c.id+'"><b>'+
    escapeHtml(c.ticket)+'</b>'+status(c.done)+'<small>'+escapeHtml(bio(c)||source)+'</small></button>').join('')||'<p>没有匹配的记录</p>';
  document.querySelectorAll('.row').forEach(b=>b.onclick=()=>show(b.dataset.id).catch(fail));
}
async function show(id){
  const seq=++sequence;
  $('article').innerHTML='<p>正在核对授权…</p>';
  const c=await api('cases/'+id);
  if(seq!==sequence)return;
  current=c;
  list();
  const tabs=['history','labs','orders','administrations','team','teaching','counts'].filter(k=>c[k]);
  $('article').innerHTML='<div class="detailhead"><div><small>'+source+'</small><h2>'+escapeHtml(c.ticket)+' '+status(c.done)+
    '</h2><p>'+escapeHtml(bio(c))+'</p></div><button id="complete" class="primary" '+(c.done?'disabled':'')+'>'+
    icon('check-check')+escapeHtml(c.done?'已确认':me.actions[0])+'</button></div>'+
    (c.diagnosis?'<div class="diagnosis"><small>'+(c.simulated?'上次住院':'本次住院')+'主诊断 · '+escapeHtml(c.icd)+
    '</small><h3>'+escapeHtml(c.diagnosis)+'</h3></div>':'')+
    '<div class="tabs">'+tabs.map(k=>'<button data-key="'+k+'">'+labels[k]+(Array.isArray(c[k])?' '+c[k].length:'')+'</button>').join('')+
    '</div><section></section><small class="limit">'+icon('lock-keyhole')+escapeHtml(me.job)+' · '+escapeHtml(me.duty)+'</small>';
  $('#complete').onclick=async e=>{
    if(!confirm('确认已完成本次模拟任务？'))return;
    e.currentTarget.disabled=true;
    try{await api('cases/'+id+'/complete',{task:me.actions[0]});await board(id);}
    catch(error){if(error===409)board(id).catch(fail);else fail(error);}
  };
  document.querySelectorAll('.tabs button').forEach(b=>b.onclick=()=>{
    $('.tabs .active')?.classList.remove('active');b.classList.add('active');render(b.dataset.key,c);
  });
  if(tabs.length)$('.tabs button').click();
  else $('section').innerHTML='<p>当前岗位及就诊时段内无更多可见记录</p>';
  icons();
  if(innerWidth<760)$('article').scrollIntoView({block:'start'});
}
function render(k,c){
  const rows=c[k];let html='';
  if(k==='history')html=table(['入院','出院','科室','主诊断'],rows.map(r=>[r.date,r.end,r.service,r.code+' · '+r.diagnosis]));
  else if(k==='team')html=table(['成员','岗位','任务进度'],rows.map(r=>[r.name,r.job,r.done?'已完成':'待核对']));
  else if(k==='teaching')html=table(['检验项目','来源标记'],rows.map(r=>[r.name,r.flag?'异常':'未标异常']));
  else if(k==='counts')html='<h3>给药记录 '+rows.count+' 条</h3>';
  else html=table(['时间',k==='labs'?'检验项目':'药品',({labs:'数值',orders:'剂量',administrations:'执行状态'})[k],
    k==='orders'?'途径':'单位'],rows.map(r=>[r.time,r.name,(r.result||'未提供')+(r.flag?' · 异常':''),r.unit||'—']));
  $('section').innerHTML=rows.length===0?'<p>无可见记录</p>':html;
}
window.addEventListener('pagehide',()=>login());
window.addEventListener('pageshow',e=>{if(e.persisted)board().catch(fail);});
api('session').then(r=>r.present?board():login()).catch(fail);
