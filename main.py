
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lewis Lab | Chemistry Game</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#101522;color:#f1f5f9;font-family:Arial,sans-serif}
header{padding:22px 6%;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #293348}
.logo{font-size:25px;font-weight:800;color:#70a9ff}
.logo span{color:white}
.score{background:#202c40;padding:12px 20px;border-radius:12px}
main{max-width:1150px;margin:35px auto;padding:0 20px}
h1{font-size:36px;margin-bottom:8px}
.sub{color:#94a3b8;margin-bottom:28px}
.layout{display:grid;grid-template-columns:270px 1fr;gap:20px}
.panel,.workspace{background:#1b2536;border:1px solid #303e55;border-radius:16px;padding:22px}
h2{font-size:18px;margin-top:0}
.level{padding:13px;background:#27354b;border-radius:10px;margin:9px 0;cursor:pointer;border:1px solid transparent}
.level.active{border-color:#70a9ff;background:#263e60}
.level small{display:block;color:#9cacc2;margin-top:5px}
.instructions{color:#9cacc2;font-size:13px;line-height:1.7;margin-top:22px}
.tools{display:flex;gap:10px;flex-wrap:wrap;margin:15px 0}
.atom-tool,.bond-tool,.action{border:0;border-radius:10px;padding:12px 18px;cursor:pointer;font-size:15px;font-weight:bold}
.atom-tool{background:#293950;color:white}
.atom-tool.selected,.bond-tool.selected{outline:2px solid #70a9ff;background:#345783}
.bond-tool{background:#293950;color:white}
.action{background:#4389ed;color:white}
.action.secondary{background:#35445b}
.action.danger{background:#9c414b}
.workspace-area{position:relative;height:390px;background:#111a29;border:1px solid #34435c;border-radius:12px;overflow:hidden;touch-action:manipulation}
#canvas{width:100%;height:100%;position:absolute;inset:0}
.atom{position:absolute;width:54px;height:54px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:bold;transform:translate(-50%,-50%);cursor:pointer;border:3px solid rgba(255,255,255,.2);z-index:2;user-select:none}
.atom.H{background:#dce7f5;color:#152238}
.atom.C{background:#64748b;color:white}
.atom.N{background:#428ce0;color:white}
.atom.O{background:#df5d68;color:white}
.atom.selected{outline:4px solid #facc15;outline-offset:4px}
#message{padding:14px;margin-top:15px;background:#26354b;border-radius:10px;color:#cbd5e1;min-height:45px}
.controls{display:flex;gap:10px;flex-wrap:wrap;margin-top:15px}
.progress{height:7px;background:#34445b;border-radius:10px;margin:15px 0;overflow:hidden}
#progressbar{height:100%;background:#63c99b;width:0%;transition:.3s}
#success{display:none;text-align:center;background:#163e34;padding:22px;border-radius:12px;margin-top:15px}
#success h2{color:#76e5b0}
#success p{color:#c5f5df}
.footer{text-align:center;color:#718096;padding:35px;font-size:13px}
@media(max-width:750px){.layout{grid-template-columns:1fr}header{padding:18px}h1{font-size:28px}.workspace-area{height:340px}.panel{order:2}}
</style>
</head>
<body>

<header>
<div class="logo">LEWIS <span>LAB.</span></div>
<div class="score">⭐ Score: <strong id="score">0</strong></div>
</header>

<main>
<h1>Build Your Molecule.</h1>
<p class="sub">A hands-on chemistry challenge. Construct molecules using atoms, bonds, and electrons.</p>

<div class="layout">

<aside class="panel">
<h2>MISSION SELECT</h2>
<div id="levels"></div>
<div class="progress"><div id="progressbar"></div></div>
<p class="instructions">
<strong>HOW TO PLAY</strong><br><br>
1. Select an atom from the atom menu.<br>
2. Click an empty space to place it.<br>
3. Select a bond type.<br>
4. Click two atoms to connect them.<br>
5. Complete the molecule and check your work.<br><br>
Right-click an atom to remove it.
</p>
</aside>

<section class="workspace">
<h2 id="mission">Mission 1: Water</h2>
<p id="formula" style="color:#70a9ff;font-size:24px;font-weight:bold">H₂O</p>
<p id="description" style="color:#9cacc2">Construct a water molecule.</p>

<h2>1. Select an atom</h2>
<div class="tools">
<button class="atom-tool" data-element="H">H Hydrogen</button>
<button class="atom-tool" data-element="C">C Carbon</button>
<button class="atom-tool" data-element="N">N Nitrogen</button>
<button class="atom-tool" data-element="O">O Oxygen</button>
</div>

<h2>2. Choose your bond</h2>
<div class="tools">
<button class="bond-tool selected" data-order="1">Single —</button>
<button class="bond-tool" data-order="2">Double ═</button>
<button class="bond-tool" data-order="3">Triple ≡</button>
</div>

<h2>3. Build your molecule</h2>
<div class="workspace-area" id="workspace">
<svg id="canvas"></svg>
</div>

<div class="controls">
<button class="action" onclick="checkMolecule()">CHECK MOLECULE</button>
<button class="action secondary" onclick="clearMolecule()">CLEAR</button>
<button class="action secondary" onclick="undo()">UNDO</button>
</div>

<div id="message">Select an atom to start building!</div>

<div id="success">
<h2>✓ Molecule Completed!</h2>
<p id="successText">Excellent work!</p>
<button class="action" onclick="nextLevel()">NEXT MISSION →</button>
</div>

</section>
</div>
</main>

<div class="footer">LEWIS LAB • Learn Chemistry Through Experimentation</div>

<script>
const missions = [
{name:"Water",formula:"H₂O",description:"Build water using two hydrogen atoms and one oxygen atom.",atoms:{H:2,O:1},bonds:[1,1]},
{name:"Carbon Dioxide",formula:"CO₂",description:"Build carbon dioxide using two double bonds.",atoms:{C:1,O:2},bonds:[2,2]},
{name:"Ammonia",formula:"NH₃",description:"Build ammonia using nitrogen and three hydrogen atoms.",atoms:{N:1,H:3},bonds:[1,1,1]},
{name:"Methane",formula:"CH₄",description:"Build methane using carbon and four hydrogen atoms.",atoms:{C:1,H:4},bonds:[1,1,1,1]},
{name:"Oxygen",formula:"O₂",description:"Build an oxygen molecule with a double bond.",atoms:{O:2},bonds:[2]}
];

const valence={H:1,C:4,N:3,O:2};
let current=0,score=0,atoms=[],bonds=[],selectedElement=null,selectedAtom=null,bondOrder=1,finished=false,history=[];

const workspace=document.getElementById("workspace");
const svg=document.getElementById("canvas");

function renderLevels(){
document.getElementById("levels").innerHTML=missions.map((m,i)=>`
<div class="level ${i===current?'active':''}" onclick="selectLevel(${i})">
<strong>${i+1}. ${m.name}</strong>
<small>${m.formula}</small>
</div>`).join("");
}

function selectLevel(i){
if(i>current)return;
current=i;
clearMolecule();
renderLevels();
updateMission();
}

function updateMission(){
let m=missions[current];
document.getElementById("mission").textContent=`Mission ${current+1}: ${m.name}`;
document.getElementById("formula").textContent=m.formula;
document.getElementById("description").textContent=m.description;
document.getElementById("progressbar").style.width=(current/missions.length*100)+"%";
}

document.querySelectorAll(".atom-tool").forEach(btn=>{
btn.onclick=()=>{
selectedElement=btn.dataset.element;
selectedAtom=null;
document.querySelectorAll(".atom-tool").forEach(b=>b.classList.remove("selected"));
btn.classList.add("selected");
document.querySelectorAll(".atom").forEach(a=>a.classList.remove("selected"));
message("Click an empty space to place "+selectedElement+".");
};
});

document.querySelectorAll(".bond-tool").forEach(btn=>{
btn.onclick=()=>{
bondOrder=Number(btn.dataset.order);
document.querySelectorAll(".bond-tool").forEach(b=>b.classList.remove("selected"));
btn.classList.add("selected");
message("Selected "+bondOrder+"-order bond. Click two atoms to connect them.");
};
});

function message(t){
document.getElementById("message").textContent=t;
}

function saveHistory(){
history.push(JSON.stringify({atoms,bonds}));
if(history.length>30)history.shift();
}

function undo(){
if(!history.length)return message("Nothing to undo.");
let old=JSON.parse(history.pop());
atoms=old.atoms;
bonds=old.bonds;
selectedAtom=null;
render();
}

function clearMolecule(){
atoms=[];
bonds=[];
history=[];
selectedAtom=null;
selectedElement=null;
finished=false;
document.getElementById("success").style.display="none";
document.querySelectorAll(".atom-tool").forEach(b=>b.classList.remove("selected"));
render();
message("Workspace cleared. Start building!");
}

function addAtom(x,y){
if(!selectedElement)return message("Choose an atom first.");
saveHistory();
atoms.push({element:selectedElement,x,y});
render();
message(selectedElement+" atom placed!");
}

function connect(a,b){
if(a===b)return;
if(bonds.some(x=>(x.a===a&&x.b===b)||(x.a===b&&x.b===a))){
return message("These atoms are already connected.");
}
saveHistory();
bonds.push({a,b,order:bondOrder});
selectedAtom=null;
render();
message("Bond created!");
}

function render(){
workspace.querySelectorAll(".atom").forEach(a=>a.remove());
svg.innerHTML="";
let w=workspace.clientWidth,h=workspace.clientHeight;
svg.setAttribute("viewBox",`0 0 ${w} ${h}`);

bonds.forEach(b=>{
let a=atoms[b.a],c=atoms[b.b];
let dx=c.x-a.x,dy=c.y-a.y;
let len=Math.hypot(dx,dy)||1;
let px=-dy/len*5,py=dx/len*5;

for(let i=0;i<b.order;i++){
let offset=(i-(b.order-1)/2);
let line=document.createElementNS("http://www.w3.org/2000/svg","line");
line.setAttribute("x1",a.x+px*offset);
line.setAttribute("y1",a.y+py*offset);
line.setAttribute("x2",c.x+px*offset);
line.setAttribute("y2",c.y+py*offset);
line.setAttribute("stroke","#f1f5f9");
line.setAttribute("stroke-width","3");
svg.appendChild(line);
}
});

atoms.forEach((a,i)=>{
let el=document.createElement("div");
el.className="atom "+a.element+(selectedAtom===i?" selected":"");
el.textContent=a.element;
el.style.left=(a.x/w*100)+"%";
el.style.top=(a.y/h*100)+"%";

let bonded=bonds.filter(b=>b.a===i||b.b===i).reduce((s,b)=>s+b.order,0);
let pairs=Math.max(0,Math.floor((valence[a.element]-bonded)/2));
el.title=a.element+" • "+bonded+" bonds • "+pairs+" lone pairs";

el.onclick=e=>{
e.stopPropagation();
if(selectedAtom!==null&&selectedAtom!==i){
connect(selectedAtom,i);
}else{
selectedAtom=i;
selectedElement=null;
document.querySelectorAll(".atom-tool").forEach(b=>b.classList.remove("selected"));
render();
message("Atom selected. Click another atom to connect it.");
}
};

el.oncontextmenu=e=>{
e.preventDefault();
saveHistory();
atoms.splice(i,1);
bonds=bonds.filter(b=>b.a!==i&&b.b!==i).map(b=>({
...b,a:b.a>i?b.a-1:b.a,b:b.b>i?b.b-1:b.b
}));
selectedAtom=null;
render();
message("Atom removed.");
};

workspace.appendChild(el);
});
}

workspace.addEventListener("click",e=>{
if(e.target!==workspace&&e.target!==svg)return;
if(!selectedElement)return;
let rect=workspace.getBoundingClientRect();
addAtom(e.clientX-rect.left,e.clientY-rect.top);
});

function checkMolecule(){
if(finished)return;
let m=missions[current];
let counts={};

atoms.forEach(a=>counts[a.element]=(counts[a.element]||0)+1);

if(JSON.stringify(Object.entries(counts).sort())!==JSON.stringify(Object.entries(m.atoms).sort())){
return message("Incorrect atoms! Check the required molecular formula.");
}

if(bonds.length!==m.bonds.length){
return message("Incorrect number of bonds. Keep building!");
}

if([...bonds.map(b=>b.order)].sort().join(",")!==[...m.bonds].sort().join(",")){
return message("Check your single, double, and triple bonds.");
}

for(let i=0;i<atoms.length;i++){
let total=bonds.filter(b=>b.a===i||b.b===i).reduce((s,b)=>s+b.order,0);
if(total!==valence[atoms[i].element]){
return message(atoms[i].element+" does not have the correct number of bonds.");
}
}

let visited=new Set();
function visit(i){
if(visited.has(i))return;
visited.add(i);
bonds.forEach(b=>{
if(b.a===i)visit(b.b);
if(b.b===i)visit(b.a);
});
}
if(atoms.length)visit(0);

if(visited.size!==atoms.length)return message("Every atom must be connected!");

finished=true;
score+=100;
document.getElementById("score").textContent=score;
document.getElementById("success").style.display="block";
document.getElementById("successText").textContent=`You successfully constructed ${m.name}! You earned 100 points.`;
message("Perfect! All bonding rules satisfied.");
}

function nextLevel(){
if(current<missions.length-1){
current++;
clearMolecule();
renderLevels();
updateMission();
}else{
document.getElementById("successText").textContent="You mastered all five molecules! Final score: "+score;
document.querySelector("#success h2").textContent="🏆 Chemistry Master!";
document.querySelector("#success button").textContent="PLAY AGAIN";
document.querySelector("#success button").onclick=()=>{
current=0;score=0;
document.getElementById("score").textContent=score;
document.querySelector("#success h2").textContent="✓ Molecule Completed!";
document.querySelector("#success button").onclick=nextLevel;
clearMolecule();renderLevels();updateMission();
};
}
}

window.addEventListener("resize",render);
renderLevels();
updateMission();
render();
</script>
</body>
</html>
