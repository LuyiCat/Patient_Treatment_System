// Local UI preview only. It serves synthetic cases and never connects to the teaching database.
import http from 'node:http';
import { readFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), 'static');
const sites = ['outpatient','emergency','inpatient'];
const config = {
  outpatient:{unit:'心内科门诊',prefix:'O',action:'完成复诊核对',simulated:true,diagnosis:true},
  emergency:{unit:'急诊医学科',prefix:'E',action:'完成急诊核对',simulated:false,diagnosis:false},
  inpatient:{unit:'综合内科',prefix:'I',action:'完成诊疗复核',simulated:false,diagnosis:true}
};
const diagnoses = ['充血性心力衰竭','2 型糖尿病伴高血糖','慢性心力衰竭急性加重','2 型糖尿病伴周围循环并发症','急性左心功能不全','2 型糖尿病伴肾病'];
const present = Object.fromEntries(sites.map(site=>[site,true]));
const cases = Object.fromEntries(sites.map(site=>[site,Array.from({length:12},(_,i)=>{
  const cfg = config[site];
  const diagnosis = diagnoses[i%diagnoses.length];
  return {
    id:`${site}-${i}`,ticket:`${cfg.prefix}-${String(i+21).padStart(3,'0')}`,done:i%4===3,
    patient:`P-${1048+i*17}`,sex:i%2?'M':'F',age:59+(i*7)%27,date:`2100-03-${String(18-Math.floor(i/2)).padStart(2,'0')}`,
    simulated:cfg.simulated,...(cfg.diagnosis?{diagnosis,icd:diagnosis.includes('糖尿病')?'E11.9':'I50.9'}:{})
  };
})]));

const labs = [
  ['2100-03-18 08:42','脑利钠肽前体','2860','pg/mL',true],
  ['2100-03-18 08:42','肌钙蛋白 T','0.018','ng/mL',false],
  ['2100-03-18 08:42','血钾','3.4','mmol/L',true],
  ['2100-03-18 08:42','血钠','136','mmol/L',false],
  ['2100-03-18 08:42','肌酐','112','μmol/L',true],
  ['2100-03-18 08:42','尿素氮','9.8','mmol/L',true],
  ['2100-03-18 08:42','血红蛋白','128','g/L',false],
  ['2100-03-18 08:42','白细胞计数','7.2','10^9/L',false],
  ['2100-03-17 16:20','脑利钠肽前体','3120','pg/mL',true],
  ['2100-03-17 16:20','血钾','3.6','mmol/L',false],
  ['2100-03-17 16:20','肌酐','108','μmol/L',true],
  ['2100-03-17 16:20','血红蛋白','130','g/L',false]
].map(([time,name,result,unit,flag])=>({time,name,result,unit,flag}));
const history = [
  {date:'2099-11-02',end:'2099-11-12',service:'心血管内科',code:'I50.9',diagnosis:'充血性心力衰竭'},
  {date:'2099-04-16',end:'2099-04-23',service:'综合内科',code:'I11.0',diagnosis:'高血压性心脏病伴心力衰竭'}
];
const orders = [
  {time:'2100-03-18 09:00',name:'呋塞米注射液',result:'20 mg',unit:'静脉注射'},
  {time:'2100-03-18 09:00',name:'氯化钾缓释片',result:'1 g',unit:'口服'},
  {time:'2100-03-17 09:00',name:'呋塞米片',result:'20 mg',unit:'口服'}
];
const assets = new Map([
  ['/','index.html'],['/index.html','index.html'],['/app.js','app.js'],['/style.css','style.css'],
  ['/icons.svg','icons.svg'],['/campus.webp','campus.webp']
]);
const mime = {'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.css':'text/css; charset=utf-8','.svg':'image/svg+xml','.webp':'image/webp'};

function json(res,data,status=200){
  res.writeHead(status,{'Content-Type':'application/json; charset=utf-8','Cache-Control':'no-store'});
  res.end(JSON.stringify(data));
}
async function body(req){
  let text = '';
  for await (const chunk of req) text += chunk;
  try{return JSON.parse(text||'{}')}catch{return {}}
}
function board(site){
  const cfg = config[site];
  return {
    name:'林医生',job:'主治医生',unit:cfg.unit,duty:'分管病例复核与带教',manager:'周主任',
    actions:[cfg.action],fields:['profile','diagnosis','history','labs','orders','administrations','team'],
    until:new Date(Date.now()+8*60*60*1000).toISOString(),cases:cases[site]
  };
}
function detail(site,c){
  return {
    ...c,labs,history,team:[{name:'林医生',job:'主治医生',done:c.done},{name:'许护士',job:'责任护士',done:true}],
    administrations:orders.map(item=>({...item,result:'已执行',unit:'20 mg'})),
    ...(site==='emergency'?{}:{orders})
  };
}
function args(){
  const values = {host:'127.0.0.1',port:7100};
  const argv = process.argv.slice(2);
  for(let i=0;i<argv.length;i++){
    const [key,inline] = argv[i].split('=',2);
    if(key==='--host'||key==='--port'){
      const value = inline ?? argv[++i];
      if(key==='--host') values.host = value;
      else values.port = Number(value);
    }
  }
  if(!values.host||!Number.isInteger(values.port)||values.port<1||values.port>65535) throw new Error('Invalid host or port');
  return values;
}

const server = http.createServer(async(req,res)=>{
  try{
    const url = new URL(req.url,'http://preview.local');
    const pathname = url.pathname;
    if(pathname==='/favicon.ico'){res.writeHead(204);res.end();return;}
    if(assets.has(pathname)){
      const file = assets.get(pathname);
      const content = await readFile(path.join(root,file));
      res.writeHead(200,{'Content-Type':mime[path.extname(file)],'Cache-Control':'no-store'});
      res.end(content);
      return;
    }
    const session = pathname.match(/^\/(outpatient|emergency|inpatient)\/(session|board|login|logout)$/);
    if(session){
      const [,site,operation] = session;
      if(operation==='session'){json(res,{present:present[site]});return;}
      if(operation==='login'){
        const credentials = await body(req);
        present[site] = Boolean(credentials.login&&credentials.password);
        json(res,{},present[site]?200:401);
        return;
      }
      if(operation==='logout'){present[site] = false;json(res,{});return;}
      if(!present[site]){json(res,{},401);return;}
      json(res,board(site));
      return;
    }
    const match = pathname.match(/^\/(outpatient|emergency|inpatient)\/cases\/([^/]+)(\/complete)?$/);
    if(match){
      const [,site,id,complete] = match;
      const item = cases[site].find(c=>c.id===id);
      if(!item||!present[site]){json(res,{},item?401:404);return;}
      if(complete){await body(req);item.done = true;json(res,{done:true});return;}
      json(res,detail(site,item));
      return;
    }
    json(res,{},404);
  }catch(error){
    console.error(error);
    json(res,{},500);
  }
});
const {host,port} = args();
server.listen(port,host,()=>console.log(`齐华模拟医院 UI 预览：http://${host}:${port}`));
for(const signal of ['SIGINT','SIGTERM']) process.on(signal,()=>server.close(()=>process.exit(0)));
