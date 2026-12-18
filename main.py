import base64
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Voice of Wind | A Dance of Fire and Ice", page_icon="🔥", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
.stApp { background: radial-gradient(ellipse at 50% 0%, #14243b 0%, #080d18 58%, #050811 100%); color: #edf5ff; }
header, footer {visibility:hidden;}
.block-container {max-width: 1120px; padding-top: 1.5rem; padding-bottom: 1rem;}
h1 {text-align:center; letter-spacing:-1.5px; font-weight:800;}
.sub {text-align:center;color:#91a6c4;margin-top:-8px;margin-bottom:20px;}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>🔥 VOICE OF WIND ❄️</h1><div class='sub'>A single-song rhythm map · Listen, feel the beat, and guide the planets.</div>", unsafe_allow_html=True)

# GitHub 저장소에 assets/Voice Of Wind.mp3로 넣은 음원을 자동으로 불러옵니다.
audio_path = Path(__file__).parent / "assets" / "Voice Of Wind.mp3"

if not audio_path.is_file():
    st.error(
        "게임 음원 파일을 찾을 수 없습니다. "
        "GitHub 저장소에 assets/Voice Of Wind.mp3 경로로 "
        "Voice Of Wind.mp3 파일을 업로드해 주세요."
    )
    st.stop()

audio_bytes = audio_path.read_bytes()

audio_b64 = base64.b64encode(audio_bytes).decode("ascii")

# Audio analysis of the supplied track: beat-tracker timestamps (seconds).
BEATS = [1.997,2.601,3.251,3.855,4.505,5.108,5.759,6.362,6.966,7.616,8.266,8.87,9.474,10.077,10.728,11.378,11.981,12.585,13.235,13.839,14.489,15.093,15.697,16.347,16.997,17.601,18.251,18.855,19.505,20.108,20.712,21.362,22.013,22.616,23.22,23.87,24.474,25.078,25.728,26.331,26.982,27.585,28.235,28.839,29.443,30.093,30.743,31.347,31.951,32.601,33.205,33.855,34.458,35.109,35.712,36.362,36.966,37.616,38.22,38.87,39.474,40.124,40.728,41.332,41.982,42.632,43.236,43.886,44.489,45.093,45.743,46.393,46.997,47.601,48.205,48.855,49.459,50.109,50.712,51.363,51.966,52.616,53.22,53.87,54.474,55.078,55.728,56.378,56.982,57.632,58.236,58.886,59.49,60.093,60.743,61.347,61.997,62.601,63.251,63.855,64.505,65.109,65.712,66.363,66.966,67.617,68.22,68.87,69.474,70.124,70.728,71.378,71.982,72.632,73.236,73.839,74.49,75.093,75.743,76.347,76.997,77.601,78.251,78.855,79.459,80.109,80.713,81.363,82.013,82.617,83.22,83.87,84.474,85.124,85.728,86.378,86.982,87.586,88.236,88.886,89.49,90.093,90.744,91.347,91.997,92.601,93.251,93.855,94.505,95.109,95.713,96.363,96.967,97.617,98.22,98.871,99.474,100.124,100.728,101.378,101.982,102.632,103.236,103.886,104.49,105.094,105.744,106.394,106.998,107.601,108.251,108.855,109.505,110.109,110.713,111.363,111.967,112.617,113.22,113.871,114.474,115.125,115.728,116.378,116.982,117.632,118.236,118.886,119.49,120.094,120.744,121.347,121.998,122.601,123.205,123.855,124.505,125.109,125.759,126.363,127.013,127.617,128.267,128.871,129.474,130.078,130.728,131.332,131.982,132.586,133.19,133.84,134.49,135.094,135.697,136.348,136.998,137.601,138.252,138.855,139.459,140.063,140.713,141.363,141.967,142.617,143.221,143.871,144.475,145.078,145.728,146.379,146.982,147.632,148.236,148.886,149.49,150.094,150.744,151.394,151.998,152.602,153.252,153.855,154.506,155.109,155.713,156.363,156.967,157.617,158.221,158.871,159.475,160.125,160.729,161.379,161.982,162.633,163.236,163.886,164.49,165.094,165.744,166.348,166.998,167.602,168.252,168.856,169.506,170.109,170.713,171.363,171.967,172.617,173.221,173.871,174.475,175.125,175.729,176.379,176.982,177.633,178.236,178.887,179.49,180.094,180.744,181.348,181.998,182.602,183.252,183.856,184.506,185.156,185.76,186.363,187.014,187.617,188.221,188.871,189.475,190.125,190.729,191.379,191.983,192.633,193.236,193.887,194.49,195.094,195.744,196.348,196.998,197.602,198.252,198.856,199.506,200.11,200.76,201.363,201.967,202.617,203.221,203.871,204.475,205.125,205.729,206.379,206.983,207.633,208.237,208.887,209.49,210.141,210.744,211.348,211.998,212.602,213.252,213.902,214.506,215.11,215.713,216.364,216.967,217.617,218.221,218.871,219.475,220.125,220.729,221.379,221.983,222.633,223.237,223.887,224.491,225.094,225.744,226.395,226.998,227.602,228.252,228.856,229.46,230.11,230.76,231.364,231.967,232.571,233.221,233.871,234.475,235.125,235.729,236.379,236.983,237.633,238.237,238.887,239.491,240.094,240.744,241.348,241.998,242.602,243.252,243.856,244.506,245.11,245.714,246.364,246.967,247.618,248.221,248.871,249.475,250.125,250.729,251.379,251.983,252.587,253.19,253.794,254.398,255.002,255.605,256.209,256.813,257.416,258.02,258.624]

# Turns are placed on strong accents in the supplied track (four-beat phrase analysis).
TURN_STEPS = [1,5,9,13,17,21,25,29,33,37,41,45,49,53,58,61,65,67,69,73,77,82,85,89,93,97,101,105,109,113,117,121,123,127,129,134,138,141,147,149,153,155,157,161,166,170,173,178,181,185,189,191,196,201,205,209,213,217,221,226,229,233,237,243,245,249,253,257,261,265,270,273,277,283,286,291,295,297,301,303,305,309,313,316,321,323,326,329,333,335,341,345,349,353,355,361,365,367,369,373,377,383,388,393,396,401,406,408]

beat_json = __import__("json").dumps(BEATS, separators=(",", ":"))
turn_json = __import__("json").dumps(TURN_STEPS, separators=(",", ":"))
html = r"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{box-sizing:border-box} body{margin:0;background:transparent;color:#eaf3ff;font-family:Inter,system-ui,sans-serif}
.shell{width:100%;max-width:980px;margin:auto}.top{display:flex;justify-content:space-between;align-items:center;gap:12px;margin:4px 2px 10px;flex-wrap:wrap}
.stats{display:flex;gap:18px;color:#8fa6c5;font-size:13px}.stats b{color:#fff;font-size:17px;margin-left:5px}
button{border:0;border-radius:12px;padding:12px 20px;background:linear-gradient(100deg,#ff557c,#35bdf4);color:#07111f;font-weight:800;font-size:14px;cursor:pointer}
button:disabled{opacity:.5;cursor:not-allowed}.stage{position:relative;border:1px solid #243751;border-radius:18px;overflow:hidden;background:radial-gradient(ellipse at center,#14243b,#080e1a 72%);box-shadow:0 18px 50px #0008}
canvas{display:block;width:100%;height:auto;aspect-ratio:16/9;touch-action:manipulation}
.overlay{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;flex-direction:column;gap:12px;background:#07101dcc;text-align:center;padding:20px}
.overlay h2{font-size:clamp(22px,4vw,36px);margin:0}.overlay p{color:#a9bad0;margin:0;line-height:1.6;font-size:14px}
.hint{text-align:center;color:#8195b0;font-size:12px;margin:12px 0 2px}.bar{height:5px;background:#17253a;border-radius:10px;margin-top:12px;overflow:hidden}.fill{height:100%;width:0;background:linear-gradient(90deg,#ff557c,#40c8ff)}
#feedback{font-weight:800;font-size:14px;min-height:20px;color:#55d5ff}
</style></head><body>
<div class="shell">
 <div class="top"><div class="stats"><span>SCORE <b id="score">0</b></span><span>COMBO <b id="combo">0</b></span><span>STEP <b id="step">0 / 396</b></span></div><div id="feedback">준비 완료</div></div>
 <div class="stage"><canvas id="game" width="960" height="540"></canvas>
  <div class="overlay" id="cover"><h2>VOICE OF WIND</h2><p>아무 키나 누르면 시작합니다.<br>카운트다운은 음원의 무음 구간에 맞춰 진행됩니다.</p><button id="start">아무 키나 눌러 시작</button></div>
 </div>
 <div class="bar"><div class="fill" id="progress"></div></div>
 <div class="hint">SPACE / CLICK · 박자 판정 ±150ms · › 속도 변화 구간 · ↱ 방향 전환</div>
 <audio id="music" preload="auto" src="data:audio/mpeg;base64,%%AUDIO%%"></audio>
</div>
<script>
const RAW_BEATS = %%BEATS%%;
let BEATS = RAW_BEATS;
const audio=document.getElementById('music'), canvas=document.getElementById('game'), ctx=canvas.getContext('2d');
const cover=document.getElementById('cover'), startBtn=document.getElementById('start');
const scoreEl=document.getElementById('score'),comboEl=document.getElementById('combo'),stepEl=document.getElementById('step'),feedback=document.getElementById('feedback'),progress=document.getElementById('progress');
const R=34;
let COUNT=BEATS.length-1;
const RAW_TURNS = %%TURNS%%;
let TURN_SET = new Set(RAW_TURNS);
let nodes=[], dirs=[], step=0, score=0, combo=0, best=0, state='ready', camera={x:0,y:0}, particles=[], missMarks=[], lastFrame=0;
let currentAngle=0, targetAngle=0, angleDelta=0, pivot={x:0,y:0}, segmentStartTime=0, pivotTween=null, hitWindow=.15;
let countdownFrame=0, countdownStart=0, countdownDuration=BEATS[0]*1000;
const SPEED_UP_SET = new Set([32,96,160,224,288,352]);
const TURN_SIDE = [1,1,-1,1,-1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,1,-1,-1,1,-1,1,-1];
const TILE = 64, GAP = 64;
let tileKinds = [];
function buildMap(){
  // 원본 오디오의 모든 박자를 그대로 유지: 느린 타일/박자 합치기 없음.
  BEATS=RAW_BEATS.slice();
  COUNT=BEATS.length-1;
  const turnNodes=RAW_TURNS.filter(i=>Number.isInteger(i)&&i>0&&i<COUNT);
  TURN_SET=new Set(turnNodes);
  tileKinds=Array(COUNT).fill('normal');
  for(const i of SPEED_UP_SET) if(i>0&&i<COUNT) tileKinds[i]='fast';

  nodes=[{x:0,y:0}];dirs=[];
  let dir=0,turnNumber=0;
  const visited=new Set(['0,0']);
  const turnSides={};
  for(let i=0;i<COUNT;i++){
    // i번 타일이 회전 타일이면, 그 타일에 도착한 뒤 다음 변의 방향을 바꾼다.
    if(TURN_SET.has(i)){
      const preferred=TURN_SIDE[turnNumber%TURN_SIDE.length];
      let chosenDir=null, chosenSide=preferred;
      for(const side of [preferred,-preferred]){
        const nd=(dir+side+4)%4;
        const v=[[1,0],[0,1],[-1,0],[0,-1]][nd];
        const prev=nodes[i], key=(prev.x+v[0]*GAP)+','+(prev.y+v[1]*GAP);
        if(!visited.has(key)){chosenDir=nd;chosenSide=side;break;}
      }
      if(chosenDir!==null)dir=chosenDir;
      turnSides[i]=chosenSide;
      turnNumber++;
    }
    dirs.push(dir);
    const v=[[1,0],[0,1],[-1,0],[0,-1]][dir],prev=nodes[i];
    const next={x:prev.x+v[0]*GAP,y:prev.y+v[1]*GAP};
    visited.add(next.x+','+next.y);
    nodes.push(next);
  }
  // 표시용 회전 방향도 경로 생성 결과에서 가져와 실제 방향 변경과 일치시킨다.
  window.turnSides=turnSides;
}
function norm(a){while(a<=-Math.PI)a+=Math.PI*2;while(a>Math.PI)a-=Math.PI*2;return a}
function angleTo(a,b){return Math.atan2(b.y-a.y,b.x-a.x)}
function ease(t){return .5-.5*Math.cos(Math.PI*Math.max(0,Math.min(1,t)))}
function segmentAngles(index){
  const p=nodes[index], prev=nodes[Math.max(0,index-1)], next=nodes[index+1];
  const from=index===0?angleTo(p,next)+Math.PI:angleTo(p,prev);
  const to=angleTo(p,next);
  let d=norm(to-from);
  if(Math.abs(Math.abs(d)-Math.PI)<.001)d=-Math.PI;
  return {from,to,delta:d};
}
function prepareStartView(){
  step=0;score=0;combo=0;best=0;particles=[];missMarks=[];pivotTween=null;
  pivot={...nodes[0]};camera={x:nodes[0].x,y:nodes[0].y};
  const a=segmentAngles(0);currentAngle=a.from;targetAngle=a.to;angleDelta=a.delta;
  segmentStartTime=BEATS[0];
  scoreEl.textContent='0';comboEl.textContent='0';stepEl.textContent='0 / '+COUNT;
  progress.style.width='0%';
}
function reset(){
  prepareStartView();
  scoreEl.textContent='0';comboEl.textContent='0';stepEl.textContent='0 / '+COUNT;
  progress.style.width='0%';feedback.textContent='음악을 듣고 박자에 맞춰 입력하세요';state='playing';
}
function planetPos(now){
  const start=segmentStartTime, end=BEATS[Math.min(step+1,BEATS.length-1)];
  const span=Math.max(.001,end-start);
  const t=Math.max(0,Math.min(1,(now-start)/span));
  const a=currentAngle+angleDelta*ease(t);
  return {x:pivot.x+Math.cos(a)*GAP,y:pivot.y+Math.sin(a)*GAP,a,t};
}
function advance(now){
  const moving=planetPos(now);
  const oldPivot={...pivot};
  const reached={...nodes[step+1]};
  const targetBeat=BEATS[step+1];
  const settleMs=Math.max(0,Math.min(160,(targetBeat-now)*1000));
  pivotTween=settleMs>0?{from:{x:moving.x,y:moving.y},to:reached,start:performance.now(),duration:settleMs}:null;
  pivot=reached;
  step++;
  if(step>=COUNT){
    state='won';audio.pause();feedback.textContent='MAP CLEAR!';
    cover.style.display='flex';
    cover.innerHTML='<h2>MAP CLEAR ✨</h2><p>Voice Of Wind를 완주했습니다.<br>점수 '+score.toLocaleString()+' · 최고 콤보 '+best+'</p><button id="again">PLAY AGAIN</button>';
    document.getElementById('again').onclick=restart;return;
  }
  // 입력이 박자보다 빠르면 행성이 타일 중심까지 부드럽게 도착한 뒤 다음 궤도를 시작한다.
  segmentStartTime=Math.max(targetBeat,now+settleMs/1000);
  currentAngle=angleTo(pivot,oldPivot);
  const next=nodes[step+1];targetAngle=angleTo(pivot,next);angleDelta=norm(targetAngle-currentAngle);
  if(Math.abs(Math.abs(angleDelta)-Math.PI)<.001)angleDelta=-Math.PI;
  stepEl.textContent=step+' / '+COUNT;
}
function restart(){
  cancelAnimationFrame(countdownFrame);audio.pause();audio.currentTime=0;state='ready';prepareStartView();
  cover.style.display='flex';
  cover.innerHTML='<h2>VOICE OF WIND</h2><p>아무 키나 누르면 시작합니다.<br>카운트다운은 음원의 무음 구간에 맞춰 진행됩니다.</p><button id="start">아무 키나 눌러 시작</button>';
  document.getElementById('start').onclick=startGame;feedback.textContent='준비 완료';progress.style.width='0%';
}
function markWrongClick(event){
  if(!event)return;
  const rect=canvas.getBoundingClientRect();
  const sx=canvas.width/rect.width, sy=canvas.height/rect.height;
  const cx=(event.clientX-rect.left)*sx, cy=(event.clientY-rect.top)*sy;
  const scale=Math.min(1.05,Math.max(.52,Math.min(960/760,540/620)));
  const wx=(cx-480+camera.x*scale)/scale;
  const wy=(cy-270+camera.y*scale)/scale;
  missMarks.push({x:wx,y:wy,life:1});
  if(missMarks.length>30)missMarks.shift();
}
function input(event){
  if(state!=='playing')return;
  const now=audio.currentTime, target=BEATS[step+1];
  const diff=now-target;
  if(Math.abs(diff)<=hitWindow){
    score+=100+Math.min(combo,100)*5;combo++;best=Math.max(best,combo);
    scoreEl.textContent=score.toLocaleString();comboEl.textContent=combo;
    feedback.textContent=Math.abs(diff)<.065?'PERFECT':'GREAT';feedback.style.color=Math.abs(diff)<.065?'#65e6b2':'#f7d56b';
    const p=planetPos(now);burst(p.x,p.y,'#4bd2ff');
    advance(now);
  }else if(diff>hitWindow){
    markWrongClick(event);
    state='failed';audio.pause();combo=0;feedback.textContent='MISS — 다시 도전해 보세요';feedback.style.color='#ff6b87';
    const percent=Math.max(0,Math.min(100,Math.round(step/COUNT*100)));
    cover.style.display='flex';cover.innerHTML='<h2>GAME OVER</h2><p>진행률 <strong style="color:#55d5ff;font-size:30px">'+percent+'%</strong><br>점수 '+score.toLocaleString()+' · 최고 콤보 '+best+'<br>다시 도전해 보세요.</p><button id="again">RESTART</button>';document.getElementById('again').onclick=restart;
  }else{
    markWrongClick(event);
    feedback.textContent='READY';feedback.style.color='#8ca6c8';
  }
}
function startGame(){
  if(state==='countdown'||state==='playing')return;
  cancelAnimationFrame(countdownFrame);
  prepareStartView();
  audio.pause();audio.currentTime=0;state='countdown';countdownStart=performance.now();
  countdownDuration=Math.max(1500,BEATS[0]*1000);
  cover.style.display='flex';
  cover.innerHTML='<h2 id="countNum" style="font-size:clamp(64px,12vw,112px);color:#55d5ff">3</h2><p>GET READY</p>';
  // 재생은 사용자 입력 이벤트 안에서 시작한다. 곡의 무음 도입부가 카운트다운과 겹친다.
  audio.play().then(()=>{
    const tick=(now)=>{
      if(state!=='countdown')return;
      const elapsed=now-countdownStart, remain=countdownDuration-elapsed;
      const count=Math.max(1,Math.ceil(remain/(countdownDuration/3)));
      const num=document.getElementById('countNum');
      if(num)num.textContent=remain>0?String(count):'GO!';
      if(remain<=0){
        reset();cover.style.display='none';
        // 오디오 재생 시점과 첫 분석 박자(BEATS[0])를 그대로 맞춘다.
        return;
      }
      countdownFrame=requestAnimationFrame(tick);
    };
    countdownFrame=requestAnimationFrame(tick);
  }).catch(()=>{
    state='ready';audio.pause();audio.currentTime=0;cover.style.display='flex';
    cover.innerHTML='<h2>VOICE OF WIND</h2><p>오디오 재생을 허용한 뒤 아무 키나 눌러 시작하세요.</p><button id="start">다시 시작</button>';
    document.getElementById('start').onclick=startGame;
  });
}
startBtn.onclick=startGame;
window.addEventListener('keydown',e=>{
  if(state==='ready'){if(e.code==='Tab')return;e.preventDefault();startGame();return;}
  if(state==='countdown'){e.preventDefault();return;}
  if(e.code==='Space'){e.preventDefault();input();}
});
canvas.addEventListener('pointerdown',e=>input(e));
function burst(x,y,color){for(let i=0;i<12;i++){const a=Math.random()*Math.PI*2,s=1+Math.random()*3;particles.push({x,y,vx:Math.cos(a)*s,vy:Math.sin(a)*s,life:1,color})}}
function drawTile(p,idx){
  const isTurn=TURN_SET.has(idx);
  const kind=tileKinds[idx]||'normal';
  const palette={normal:['#eaf1ff','#8297b8'],turn:['#fff0ad','#d69b25'],fast:['#baf5ff','#16a6c6']};
  const pair=palette[isTurn?'turn':kind], fill=pair[0], edge=pair[1];
  const variant=idx%6;
  ctx.save();ctx.translate(p.x,p.y);
  ctx.fillStyle=idx<step?'#d8e0e9':fill;
  ctx.strokeStyle=edge;ctx.lineWidth=isTurn?3:2;
  ctx.shadowColor=idx===step+1?edge:'transparent';ctx.shadowBlur=idx===step+1?18:0;
  ctx.beginPath();ctx.roundRect(-TILE/2+1,-TILE/2+1,TILE-2,TILE-2,isTurn?12:variant%2?18:5);ctx.fill();ctx.stroke();
  ctx.shadowBlur=0;
  ctx.globalAlpha=idx<step?.32:.72;
  ctx.strokeStyle=edge;ctx.fillStyle=edge;ctx.lineWidth=2;
  if(isTurn){
    const side=(window.turnSides&&window.turnSides[idx])||1;
    const glyph=side===1?'↱':'↰';
    ctx.font='900 27px Inter, sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';
    ctx.fillText(glyph,0,1);
    ctx.beginPath();ctx.arc(0,0,22,Math.PI*.15,Math.PI*.85);ctx.stroke();
  }else if(kind==='fast'){
    ctx.font='900 23px Inter, sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText('››',0,0);
    ctx.beginPath();ctx.moveTo(-21,19);ctx.lineTo(21,19);ctx.stroke();
  }else{
    // 일반 타일도 여섯 가지 패턴으로 변주해 길의 리듬감을 살린다.
    if(variant===0){ctx.beginPath();ctx.arc(0,0,7,0,Math.PI*2);ctx.fill();ctx.beginPath();ctx.arc(0,0,18,0,Math.PI*2);ctx.stroke();}
    else if(variant===1){ctx.beginPath();ctx.moveTo(-20,-12);ctx.lineTo(20,-12);ctx.moveTo(-20,0);ctx.lineTo(20,0);ctx.moveTo(-20,12);ctx.lineTo(20,12);ctx.stroke();}
    else if(variant===2){ctx.save();ctx.rotate(Math.PI/4);ctx.strokeRect(-12,-12,24,24);ctx.fillRect(-3,-3,6,6);ctx.restore();}
    else if(variant===3){ctx.beginPath();ctx.arc(0,0,15,0,Math.PI*2);ctx.stroke();ctx.beginPath();ctx.arc(0,0,4,0,Math.PI*2);ctx.fill();}
    else if(variant===4){ctx.beginPath();ctx.moveTo(-17,-17);ctx.lineTo(17,17);ctx.moveTo(17,-17);ctx.lineTo(-17,17);ctx.stroke();}
    else {ctx.beginPath();ctx.moveTo(-19,0);ctx.lineTo(0,-17);ctx.lineTo(19,0);ctx.lineTo(0,17);ctx.closePath();ctx.stroke();}
  }
  ctx.restore();
}
function render(ts){
  const now=audio.currentTime;
  const dt=lastFrame?Math.min(.05,(ts-lastFrame)/1000):1/60;lastFrame=ts;
  ctx.clearRect(0,0,960,540);
  const active=state==='playing'?planetPos(now):{x:pivot.x+Math.cos(currentAngle)*GAP,y:pivot.y+Math.sin(currentAngle)*GAP};
  let visualPivot=pivot;
  if(pivotTween){
    const t=Math.max(0,Math.min(1,(ts-pivotTween.start)/pivotTween.duration));
    const k=ease(t);
    visualPivot={x:pivotTween.from.x+(pivotTween.to.x-pivotTween.from.x)*k,y:pivotTween.from.y+(pivotTween.to.y-pivotTween.from.y)*k};
    if(t>=1)pivotTween=null;
  }
  const desired=visualPivot, follow=1-Math.exp(-7*dt);
  camera.x+=(desired.x-camera.x)*follow;camera.y+=(desired.y-camera.y)*follow;
  const scale=Math.min(1.05,Math.max(.52,Math.min(960/760,540/620)));
  ctx.save();ctx.translate(480-camera.x*scale,270-camera.y*scale);ctx.scale(scale,scale);
  ctx.beginPath();nodes.forEach((p,i)=>i?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y));ctx.strokeStyle='#d5e3f355';ctx.lineWidth=10;ctx.lineJoin='round';ctx.lineCap='round';ctx.stroke();
  for(let i=0;i<nodes.length;i++)drawTile(nodes[i],i);
  // 타일 중심으로 이동하는 행성도 보간해, 허용 판정 범위 안에서 일찍 입력해도 순간이동하지 않는다.
  ctx.beginPath();ctx.moveTo(visualPivot.x,visualPivot.y);ctx.lineTo(active.x,active.y);ctx.strokeStyle='#dcecff80';ctx.lineWidth=3;ctx.stroke();
  const red=step%2===0?visualPivot:active,blue=step%2===0?active:visualPivot;
  ctx.shadowBlur=20;ctx.shadowColor='#ff547c';ctx.beginPath();ctx.arc(red.x,red.y,12,0,Math.PI*2);ctx.fillStyle='#ff547c';ctx.fill();
  ctx.shadowColor='#4acbff';ctx.beginPath();ctx.arc(blue.x,blue.y,12,0,Math.PI*2);ctx.fillStyle='#4acbff';ctx.fill();ctx.shadowBlur=0;
  for(let i=particles.length-1;i>=0;i--){const q=particles[i];ctx.globalAlpha=q.life;ctx.fillStyle=q.color;ctx.beginPath();ctx.arc(q.x,q.y,3,0,Math.PI*2);ctx.fill();q.x+=q.vx;q.y+=q.vy;q.life-=.035;if(q.life<=0)particles.splice(i,1)}
  // 빗나간 클릭 위치에 작은 X 표시를 남긴다.
  ctx.globalAlpha=1;ctx.lineWidth=3;ctx.lineCap='round';
  for(const m of missMarks){
    ctx.strokeStyle='#ff5b78';ctx.beginPath();ctx.moveTo(m.x-6,m.y-6);ctx.lineTo(m.x+6,m.y+6);ctx.moveTo(m.x+6,m.y-6);ctx.lineTo(m.x-6,m.y+6);ctx.stroke();
  }
  ctx.restore();
  if(state==='playing'){
    const target=BEATS[step+1], remaining=target-now;
    if(remaining < -hitWindow)input();
    const pct=Math.max(0,Math.min(100,now/(BEATS[BEATS.length-1])*100));progress.style.width=pct+'%';
  }
  requestAnimationFrame(render);
}
buildMap();requestAnimationFrame(render);
</script></body></html>"""
html = html.replace("%%AUDIO%%", audio_b64).replace("%%BEATS%%", beat_json).replace("%%TURNS%%", turn_json)
components.html(html, height=690, scrolling=False)
