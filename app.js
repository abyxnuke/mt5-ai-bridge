const money=(v,c="")=>Number.isFinite(Number(v))?`${c} ${Number(v).toFixed(2)}`:"—";
async function refresh(){try{const r=await fetch("/api/status",{cache:"no-store"});const d=await r.json();if(!d.account){document.querySelector("#status").textContent="WAITING FOR MT5";return}
document.querySelector("#status").textContent="DATA RECEIVED";
document.querySelector("#balance").textContent=money(d.account.balance,d.account.currency);
document.querySelector("#equity").textContent=money(d.account.equity,d.account.currency);
document.querySelector("#profit").textContent=money(d.account.profit,d.account.currency);
document.querySelector("#currency").textContent=`Account ${d.account.login} • ${d.account.server}`;
document.querySelector("#updated").textContent="Updated "+new Date(d._received_at*1000).toLocaleString();
const rows=d.positions||[];document.querySelector("#positions").innerHTML=rows.length?rows.map(p=>`<tr><td>${esc(p.symbol)}</td><td>${esc(p.type)}</td><td>${p.volume}</td><td>${p.price_open}</td><td>${money(p.profit,d.account.currency)}</td></tr>`).join(""):'<tr><td colspan="5">No open positions</td></tr>';
}catch(e){document.querySelector("#status").textContent="API UNAVAILABLE"}}
function esc(s){return String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]))}
refresh();setInterval(refresh,5000);
