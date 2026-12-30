'use strict';

const $ = selector => document.querySelector(selector);
let base = '/';
const icon = name => `<svg aria-hidden="true"><use href="${base}icons.svg#${name}"></use></svg>`;
const esc = value => String(value ?? '').replaceAll('&','&amp;').replaceAll('<','&lt;')
  .replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'","&#39;");
const portals = {
  8101:['outpatient','门诊部','stethoscope','模拟复诊，查看既往住院资料'],
  8102:['emergency','急诊部','ambulance','急诊回放，记录截至离开急诊'],
  8103:['inpatient','住院部','bed','住院回放，仅含已结束的住院']
};
const mounted = Object.values(portals).find(([id])=>location.pathname.split('/')[1]===id);
const preview = !mounted && !portals[location.port];
const previewPortal = Object.values(portals).find(portal=>
  portal[0]===new URLSearchParams(location.search).get('portal'));
const [site,title,,source] = mounted || (preview ? (previewPortal || portals[8103]) : portals[location.port]);
base = mounted ? '/'+site+'/' : '/';
const labels = {labs:'检验结果',orders:'用药医嘱',administrations:'给药记录',history:'住院史',
  team:'照护团队',teaching:'教学检验项目',counts:'执行统计'};
const operations = {login:'登录',board:'查看队列',detail:'查看详情',complete:'确认任务',audit:'审计查询',
  logout:'退出',owner_disable:'管理员停用',owner_enable:'管理员启用',owner_assign:'管理员分配',owner_revoke:'管理员撤权'};
const main = $('main');
const header = $('header');
const timeFormat = new Intl.DateTimeFormat('zh-CN',{month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hour12:false});
const time = value => timeFormat.format(new Date(value));
const taskState = done => done ? '已完成' : '待核对';
const status = done => `<span class="${done?'done':'pending'}">${taskState(done)}</span>`;
const actionLabel = (img,text) => icon(img)+esc(text);
const tool = (id,img,text) => `<button type="button" id="${id}">${actionLabel(img,text)}</button>`;
const field = (img,input,action='') => `<div class="input">${icon(img)}${input}${action}</div>`;
const empty = text => `<div class="empty" role="status">${icon('inbox')}<span>${esc(text)}</span></div>`;
const chartEmpty = () => `<div class="chart-empty">${icon('clipboard-list')}<strong>选择就诊记录</strong><p>从左侧队列选择一例，查看诊疗资料并完成核对</p></div>`;
const sex = c => c.sex ? ({M:'男',F:'女'}[c.sex] || '未知') : '';
const age = c => c.age != null ? '锚定年龄 '+c.age+' 岁' : c.band;
const demographics = c => [sex(c),age(c)].filter(Boolean).join(' ');
const bio = c => [c.patient,demographics(c),c.date].filter(Boolean).join('  ');
const pageSize = 50;
let me, timer, request, selected;
let filter = 'all';
let entries = [];
document.title = title + '工作台 · 齐华模拟医院';
document.body.className = site;
$('nav').innerHTML = Object.entries(portals).map(([port,[id,label,img]]) =>
  `<a href="${mounted?'/'+id+'/':preview?'/?portal='+id:'http://'+location.hostname+':'+port+'/'}" ${site===id?'aria-current="page"':''}>${icon(img)}${label}</a>`).join('');
$('#source').textContent = source;

// Superseded requests must never repopulate a closed chart or a shared terminal.
function cancel(){
  request?.abort();
  request = null;
}
async function api(path,data){
  cancel();
  const controller = request = new AbortController();
  const options = data===undefined ? {} : {
    method:'POST',headers:{'Content-Type':'application/json','X-Hospital':site},body:JSON.stringify(data)
  };
  const response = await fetch('/'+site+'/'+path,{...options,signal:controller.signal});
  if(request!==controller) throw new DOMException('Cancelled','AbortError');
  if(!response.ok) throw response.status;
  const result = await response.json();
  if(request!==controller) throw new DOMException('Cancelled','AbortError');
  request = null;
  if(me || path==='board'){
    clearTimeout(timer);
    timer = setTimeout(()=>login('会话已超时，请重新登录'),20*60*1000);
  }
  return result;
}
function fail(error){
  if(error?.name==='AbortError') return;
  login(error===401?'会话已结束，请重新登录':error===403?'当前权限已变更，请重新登录':'服务暂不可用，请稍后重试');
}
function login(message=''){
  clearTimeout(timer);
  cancel();
  me = selected = null;
  entries = [];
  filter = 'all';
  $('#person').replaceChildren();
  header.hidden = $('footer').hidden = true;
  main.className = 'signin';
  main.innerHTML = `<div class="login-head">
      ${$('.logo').outerHTML}<span>患者诊疗轨迹系统</span>
    </div>
    <div class="access">
      <form>
        <h2>登录${title}工作台</h2>
        <p class="login-intro">使用当班职工账号继续</p>
        ${$('nav').outerHTML}
        <label for="login">工号</label>
        ${field('user-round','<input id="login" autocomplete="username" autocapitalize="none" spellcheck="false" placeholder="请输入工号" required maxlength="64" autofocus>')}
        <label for="password">个人口令</label>
        ${field('lock-keyhole','<input id="password" type="password" autocomplete="current-password" placeholder="请输入个人口令" required maxlength="128">',
          tool('eye','eye','显示口令'))}
        <p class="error" role="alert">${esc(message)}</p>
        <button class="primary">进入工作台${icon('arrow-right')}</button>
        <p class="timeout">${icon('clock-3')}仅限当班人员 · 闲置 20 分钟后退出</p>
      </form>
      <small>${icon('shield-check')}本机模拟教学 · 访问留痕</small>
    </div>`;
  $('#eye').onclick = e=>{
    const show = $('#password').type==='password';
    $('#password').type = show?'text':'password';
    e.currentTarget.innerHTML = show?actionLabel('eye-off','隐藏口令'):actionLabel('eye','显示口令');
  };
  $('form').onsubmit = async e=>{
    e.preventDefault();
    $('.primary').disabled = true;
    $('.error').textContent = '';
    try{
      await api('login',{login:$('#login').value.trim(),password:$('#password').value});
    }catch(error){
      if(error?.name==='AbortError') return;
      $('.primary').disabled = false;
      $('.error').textContent = error===401?'请核对部门、工号、口令和当班状态':'连接失败，请稍后再试';
      $('#password').value = '';
      $('#password').focus();
      return;
    }
    board().catch(fail);
  };
}

async function board(keepId,notice=''){
  const query = $('#find')?.value || '';
  const offset = $('#list')?.scrollTop || 0;
  const rosterOpen = $('#roster')?.hidden===false;
  me = await api('board');
  selected = null;
  entries = [];
  header.hidden = $('footer').hidden = false;
  $('#person').innerHTML = `<details>
      <summary>${icon('user-round')}<strong>${esc(me.name)}</strong><span>${esc(me.job)}</span>${icon('chevron-down')}</summary>
      <div class="profile"><strong>${esc(me.unit)} · ${esc(me.job)}</strong>
        <p>${esc(me.duty)}</p>${me.manager?'<p>直属负责人　'+esc(me.manager)+'</p>':''}
        <p>当班至　${time(me.until)}</p></div>
    </details>${tool('logout','log-out','退出登录')}`;
  $('#logout').onclick = async ()=>{
    clearTimeout(timer);
    me = selected = null;
    entries = [];
    header.hidden = $('footer').hidden = true;
    $('#person').replaceChildren();
    main.innerHTML = '<p class="loading" role="status">正在退出…</p>';
    try{
      await api('logout',{});
      login();
    }catch(error){
      if(error?.name!=='AbortError') login('退出失败，请关闭当前浏览器会话');
    }
  };
  const audit = me.fields.includes('audit');
  const multi = me.roster && me.cases.length;
  const pending = me.cases.filter(c=>!c.done).length;
  main.className = 'board';
  main.innerHTML = `<div class="heading">
    <div class="heading-title"><h1>${esc(me.unit)}</h1>${me.cases.length?`<span class="workload">${me.cases.length} 例分管 · ${pending} 例待核对</span>`:''}</div>
    <div class="tools">
      <span class="shift">${icon('clock-3')}当班至 ${time(me.until)}</span>
      ${multi?tool('schedule','users-round','查看排班'):''}
      ${tool('refresh','refresh-cw','刷新工作台')}
    </div></div>
    <p id="notice" role="status">${esc(notice)}</p>
    <div id="area"></div>`;
  $('#refresh').onclick = ()=>board(selected).catch(fail);
  if(audit){
    const log = await api('audit');
    $('#area').innerHTML = `<h2>部门访问记录 <small>最近 ${log.length} 条</small></h2>
      ${table(['时间','工号','岗位','操作','结果'],log,r=>[time(r.time),r.login||'未识别',
      r.job||'未识别',operations[r.op]||r.op,r.allowed?'允许':'拒绝'])}`;
    return;
  }
  if(me.roster){
    $('#area').innerHTML = `<div id="roster" ${multi&&!rosterOpen?'hidden':''}>
      <h2>科室排班 <small>${me.roster.length} 人</small></h2>
      ${table(['职工','岗位','班次状态','分管例次'],me.roster,r=>[r.name,r.job,r.on?'当班':'离班',r.load])}</div>`;
  }
  if(!me.cases.length){
    if(!me.roster) $('#area').innerHTML = empty('本班暂无分管任务');
    return;
  }
  queue(query);
  if(multi){
    const toggleRoster = open=>{
      if(open) closeCase();
      $('#roster').hidden = !open;
      $('.work').hidden = open;
      $('#schedule').innerHTML = open?actionLabel('clipboard-list','返回队列'):actionLabel('users-round','查看排班');
    };
    toggleRoster(rosterOpen);
    $('#schedule').onclick = ()=>toggleRoster($('#roster').hidden);
  }
  $('#list').scrollTop = offset;
  if(keepId && entries.some(e=>e.c.id===keepId&&!e.node.hidden)) await show(keepId);
}

function queue(query){
  const has = key=>me.cases.some(c=>c[key]!=null);
  const patient = has('patient'), profile = has('sex')||has('age')||has('band');
  const date = has('date'), diagnosis = has('diagnosis');
  const row = c=>`<button class="row" data-id="${esc(c.id)}">
    <span class="row-main"><b>${esc(c.ticket)}</b>${patient?'<span class="patient">'+esc(c.patient)+'</span>':''}</span>
    ${status(c.done)}
    ${profile||date?'<span class="bio">'+esc([demographics(c),c.date].filter(Boolean).join(' · '))+'</span>':''}
    ${diagnosis?'<span class="diag">'+esc(c.diagnosis||'未提供诊断')+'</span>':''}</button>`;
  $('#area').insertAdjacentHTML('beforeend',`<div class="work">
    <aside>
      <div class="queue-head">
        <div class="queue-title"><h2>分管队列</h2><small id="queue-count"></small></div>
        ${field('search',`<input type="search" id="find" aria-label="搜索分管队列"
          placeholder="${diagnosis?'搜索编号、患者或诊断':'搜索编号'}" value="${esc(query)}">`)}
        <div class="filters" role="group" aria-label="核对状态">
          <button data-mode="all">全部 <span></span></button>
          <button data-mode="pending">待核对 <span></span></button>
          <button data-mode="done">已完成 <span></span></button>
        </div>
      </div>
      <div id="list">
        ${me.cases.map(row).join('')}
        <div id="no-result" hidden>${empty('没有匹配的记录')}<button id="reset">清除筛选</button></div>
      </div>
    </aside><article>${chartEmpty()}</article>
  </div>`);
  entries = Array.from(document.querySelectorAll('.row'),(node,i)=>{
    const c = me.cases[i];
    return {node,c,index:[c.ticket,bio(c),c.diagnosis,c.icd].join(' ').toLowerCase()};
  });
  $('#list').onclick = e=>{
    const row = e.target.closest('.row');
    if(row && row.dataset.id!==selected) show(row.dataset.id).catch(fail);
  };
  $('#find').oninput = list;
  $('.filters').onclick = e=>{
    const button = e.target.closest('button');
    if(button){filter = button.dataset.mode;list();}
  };
  $('#reset').onclick = ()=>{
    $('#find').value = '';
    filter = 'all';
    list();
    $('#find').focus();
  };
  list();
}
function list(){
  const q = $('#find').value.trim().toLowerCase();
  const counts = {all:0,pending:0,done:0};
  for(const {c,node,index} of entries){
    const mode = c.done?'done':'pending';
    const match = index.includes(q);
    if(match){counts.all++;counts[mode]++;}
    const hide = !match || (filter!=='all' && filter!==mode);
    if(hide!==node.hidden) node.hidden = hide;
    if(hide && c.id===selected) closeCase();
  }
  document.querySelectorAll('.filters button').forEach(b=>{
    const mode = b.dataset.mode;
    b.setAttribute('aria-pressed',mode===filter);
    b.querySelector('span').textContent = counts[mode];
  });
  $('#queue-count').textContent = counts.all+' 例';
  $('#no-result').hidden = counts[filter]>0;
  $('#list').scrollTop = 0;
}
function closeCase(){
  if(!selected || $('.work')?.inert) return;
  cancel();
  selected = null;
  const row = $('.selected');
  row?.classList.remove('selected');
  row?.removeAttribute('aria-current');
  $('.work').classList.remove('has-case');
  $('article').hidden = false;
  $('article').innerHTML = chartEmpty();
  if(!row?.hidden) row?.focus({preventScroll:true});
}
async function show(id){
  const row = entries.find(e=>e.c.id===id).node;
  const article = $('article');
  selected = id;
  $('.selected')?.removeAttribute('aria-current');
  $('.selected')?.classList.remove('selected');
  row.classList.add('selected');
  row.setAttribute('aria-current','true');
  $('.work').classList.add('has-case');
  $('#notice').textContent = '';
  article.hidden = false;
  article.innerHTML = '<p class="loading" role="status">正在读取诊疗记录…</p>';
  row.scrollIntoView({block:'nearest'});
  const c = await api('cases/'+id);
  if(selected!==id) return;
  const tabs = Object.keys(labels).filter(k=>c[k]);
  const action = me.actions[0];
  article.innerHTML = `<div class="detailhead">
      ${tool('back','arrow-left','返回队列')}
      <h2>${esc(c.ticket)}</h2>${status(c.done)}
      <button id="complete" class="primary" ${c.done?'disabled':''}>
        ${icon(c.done?'circle-check':'check')}${esc(c.done?'已确认':action)}
      </button>
    </div>
    ${bio(c)?'<p class="meta">'+esc(bio(c))+'</p>':''}
    ${c.diagnosis?`<div class="diagnosis"><span>${c.simulated?'上次住院':'本次住院'}主诊断</span>
      <strong>${esc(c.diagnosis)}</strong><span class="icd">${esc(c.icd)}</span></div>`:''}
    ${tabs.length?`<div class="tabs">${tabs.map(k=>
      `<button data-key="${k}" aria-pressed="false">${labels[k]}${Array.isArray(c[k])?'<span>'+c[k].length+'</span>':''}</button>`).join('')}</div>`:''}
    <section></section>`;
  article.scrollTop = 0;
  $('#back').onclick = closeCase;
  $('#complete').onclick = async e=>{
    if(!confirm(`${c.ticket}　${action}\n确认已完成本次模拟任务？`)) return;
    e.currentTarget.disabled = true;
    e.currentTarget.textContent = '正在提交…';
    $('.work').inert = true;
    $('#refresh').disabled = true;
    if($('#schedule')) $('#schedule').disabled = true;
    try{
      await api('cases/'+id+'/complete',{task:action});
      await board(null,c.ticket+' 已完成核对');
    }catch(error){
      if(error===409) board(null,c.ticket+' 已核对，队列已刷新').catch(fail);
      else fail(error);
    }
  };
  if(!tabs.length){
    $('section').innerHTML = empty('当前岗位及就诊时段内无更多可见记录');
    return;
  }
  const buttons = Array.from(document.querySelectorAll('.tabs button'));
  buttons.forEach(b=>b.onclick=()=>{
    if(b.classList.contains('active')) return;
    for(const item of buttons){
      item.classList.toggle('active',item===b);
      item.setAttribute('aria-pressed',item===b);
    }
    render(b.dataset.key,c);
  });
  const first = buttons.find(b=>c[b.dataset.key].length!==0) || buttons[0];
  first.click();
}

function table(headers,rows,cells,mark=false){
  if(!rows.length) return empty('无可见记录');
  return `<div class="scroll" tabindex="0"><table><thead><tr>
    ${headers.map(h=>'<th scope="col">'+h+'</th>').join('')}
    </tr></thead><tbody>${rows.map(r=>`<tr${mark&&r.flag?' class="abnormal"':''}>
      ${cells(r).map(v=>'<td>'+esc(v??'未提供')+'</td>').join('')}</tr>`).join('')}
    </tbody></table></div>`;
}
function records(k,rows){
  if(k==='history') return table(['入院','出院','科室','主诊断'],rows,
    r=>[r.date,r.end,r.service,r.code+' · '+r.diagnosis]);
  if(k==='team') return table(['成员','岗位','任务进度'],rows,r=>[r.name,r.job,taskState(r.done)]);
  if(k==='teaching') return table(['检验项目','来源标记'],rows,r=>[r.name,r.flag?'异常':'未标异常'],true);
  const headers = {labs:['时间','检验项目','结果','单位','标记'],
    orders:['时间','药品','剂量','途径'],administrations:['时间','药品','执行状态','单位']};
  return table(headers[k],rows,r=>{
    const cells = [r.time,r.name,r.result,r.unit||'未提供'];
    if(k==='labs') cells.push(r.flag?'异常':'未标异常');
    return cells;
  },k==='labs');
}
function render(k,c){
  const section = $('section');
  section.className = k;
  const rows = c[k];
  if(k==='counts'){
    section.innerHTML = `<div class="count-summary"><strong>${esc(rows.count)}</strong><span>条给药记录</span></div>`;
    return;
  }
  const flagged = k==='labs'||k==='teaching' ? rows.filter(r=>r.flag) : null;
  if(!flagged && rows.length<=pageSize){
    section.innerHTML = records(k,rows);
    return;
  }
  section.innerHTML = `<div class="pager">
    ${flagged?`<label><input type="checkbox" id="flagged" ${flagged.length?'':'disabled'}>仅看异常 (${flagged.length})</label>`:''}
    <span id="range" aria-live="polite"></span>
    ${tool('prev','chevron-left','上一页')}${tool('next','chevron-right','下一页')}
    </div><div id="results"></div>`;
  let start = 0;
  function page(offset){
    start = offset;
    const data = $('#flagged')?.checked?flagged:rows;
    const end = Math.min(start+pageSize,data.length);
    $('#range').textContent = `${data.length?start+1:0}–${end} / ${data.length}`;
    $('#prev').disabled = !start;
    $('#next').disabled = end>=data.length;
    $('#prev').hidden = $('#next').hidden = data.length<=pageSize;
    $('#results').innerHTML = records(k,data.slice(start,end));
  }
  if(flagged) $('#flagged').onchange = ()=>page(0);
  $('#prev').onclick = ()=>page(start-pageSize);
  $('#next').onclick = ()=>page(start+pageSize);
  page(0);
}

document.addEventListener('click',e=>{
  const profile = $('details[open]');
  if(profile && !profile.contains(e.target)) profile.open = false;
});
document.addEventListener('keydown',e=>{
  if(e.key!=='Escape') return;
  if($('details[open]')) $('details').open = false;
  else if(e.target.tagName!=='INPUT') closeCase();
});
window.addEventListener('pagehide',()=>login());
window.addEventListener('pageshow',e=>{if(e.persisted)board().catch(fail);});
api('session').then(r=>r.present?board():login()).catch(fail);
