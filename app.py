import os
os.makedirs('templates', exist_ok=True)
os.makedirs('static', exist_ok=True)
if not os.path.exists('templates/login.html'):
    open('templates/login.html', 'w', encoding='utf-8').write(r'''<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Login.Me — Next-Gen ISP Cloud</title>
<style>
*{box-sizing:border-box;margin:0;padding:0;font-family:'Segoe UI',system-ui,sans-serif;}
body{background:#050b18;color:#fff;min-height:100vh;overflow:hidden;display:flex;align-items:center;justify-content:center;position:relative;}
canvas{position:fixed;inset:0;z-index:1;}
.wrap{position:relative;z-index:10;display:grid;grid-template-columns:1.1fr 0.9fr;gap:32px;max-width:920px;width:94%;align-items:center;}
.promo{padding:28px;border-radius:22px;background:rgba(15,23,42,0.55);backdrop-filter:blur(14px);border:1px solid rgba(56,189,248,0.25);box-shadow:0 25px 50px rgba(0,0,0,0.5);animation:float3d 5s ease-in-out infinite;}
@keyframes float3d{0%,100%{transform:perspective(900px) rotateY(-4deg) translateY(0);}50%{transform:perspective(900px) rotateY(4deg) translateY(-8px);}}
.badge{display:inline-block;background:linear-gradient(90deg,#2563eb,#06b6d4);padding:5px 14px;border-radius:99px;font-size:11px;font-weight:800;letter-spacing:1px;margin-bottom:14px;}
.promo h1{font-size:36px;font-weight:900;line-height:1.15;margin-bottom:10px;background:linear-gradient(90deg,#fff,#38bdf8);-webkit-background-clip:text;-webkit-text-fill-color:transparent;}
.promo p{font-size:13.5px;color:#cbd5e1;line-height:1.6;margin-bottom:16px;}
.pills{display:flex;flex-wrap:wrap;gap:8px;}
.pill{background:rgba(37,99,235,0.25);border:1px solid rgba(96,165,250,0.4);padding:5px 11px;border-radius:8px;font-size:11px;font-weight:700;color:#93c5fd;}
.login-box{background:#fff;color:#0f172a;padding:30px;border-radius:20px;box-shadow:0 25px 50px rgba(0,0,0,0.55);}
input{width:100%;padding:10px 12px;border:1px solid #cbd5e1;border-radius:9px;margin:5px 0 14px;font-size:14px;}
button{width:100%;padding:11px;border:none;border-radius:10px;background:linear-gradient(135deg,#2563eb,#1d4ed8);color:#fff;font-weight:800;font-size:14px;cursor:pointer;}
@media(max-width:768px){.wrap{grid-template-columns:1fr;}.promo{display:none;}}
</style></head>
<body><canvas id="bg3d"></canvas>
<div class="wrap">
    <div class="promo">
        <div class="badge">LOGIN.ME FIBER &amp; ISP CLOUD v2.0</div>
        <h1>Smart Billing. Zero Downtime.</h1>
        <p>Complete FTTH &amp; Broadband Automation powered by <strong>Muzammal.H</strong> — MikroTik Sync, 1-Click WhatsApp QR, Advance &amp; 1-Year Ledger.</p>
        <div class="pills"><span class="pill">Auto 1st-Month Billing</span><span class="pill">MikroTik PPPoE Sync</span><span class="pill">WhatsApp QR Alerts</span><span class="pill">1-Year User Ledger</span></div>
    </div>
    <div class="login-box">
        <div style="font-size:28px;font-weight:900;color:#1e3a8a;text-align:center;">Login<span style="color:#2563eb;">.Me</span></div>
        <div style="font-size:12px;color:#64748b;text-align:center;margin-bottom:18px;">{{ comp }} &bull; Control Panel</div>
        {% if err %}<div style="background:#ffe4e6;color:#be123c;padding:8px;border-radius:8px;font-size:12px;margin-bottom:12px;text-align:center;">{{ err }}</div>{% endif %}
        <form method="POST"><label style="font-size:12px;font-weight:700;">Username</label><input type="text" name="username" required>
        <label style="font-size:12px;font-weight:700;">Password</label><input type="password" name="password" required>
        <button type="submit">Sign In to Dashboard</button></form>
        <div style="margin-top:16px;text-align:center;font-size:11px;color:#64748b;">Created &amp; Powered by <strong style="color:#2563eb;">Muzammal.H</strong></div>
    </div>
</div>
<script>
const c=document.getElementById('bg3d'),x=c.getContext('2d');let w,h,pts=[];
function rs(){w=c.width=innerWidth;h=c.height=innerHeight;}rs();onresize=rs;
for(let i=0;i<75;i++)pts.push({x:Math.random()*w,y:Math.random()*h,vx:(Math.random()-.5)*1.2,vy:(Math.random()-.5)*1.2,z:Math.random()*2+1});
function draw(){x.fillStyle='rgba(5,11,24,0.25)';x.fillRect(0,0,w,h);pts.forEach((p,i)=>{p.x+=p.vx*p.z;p.y+=p.vy*p.z;if(p.x<0||p.x>w)p.vx*=-1;if(p.y<0||p.y>h)p.vy*=-1;x.fillStyle='#38bdf8';x.beginPath();x.arc(p.x,p.y,p.z*1.3,0,7);x.fill();for(let j=i+1;j<pts.length;j++){let d=Math.hypot(p.x-pts[j].x,p.y-pts[j].y);if(d<130){x.strokeStyle=`rgba(56,189,248,${1-d/130})`;x.beginPath();x.moveTo(p.x,p.y);x.lineTo(pts[j].x,pts[j].y);x.stroke();}}});requestAnimationFrame(draw);}draw();
</script></body></html>

''')
if not os.path.exists('templates/index.html'):
    open('templates/index.html', 'w', encoding='utf-8').write(r'''<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Login.Me ISP Manager v2.0</title><link rel="stylesheet" href="/static/style.css"><link rel="manifest" href="/static/manifest.json"></head>
<body>
<aside class="sidebar" id="sideNav">
    <div class="sb-brand"><div class="logo-box">Login.Me</div><div><div style="font-weight:800;font-size:14px;color:#fff;">ISP Manager</div><span class="badge-v">v2.0</span></div></div>
    <div class="sb-menu">
        <div class="sb-sec">Core Billing</div>
        <a href="/?filter=all" class="sb-item {{ 'active' if filter_type=='all' else '' }}"><span>Dashboard &amp; Users</span><span>{{ total_users }}</span></a>
        <a href="/?filter=defaulters" class="sb-item {{ 'active' if filter_type=='defaulters' else '' }}"><span>Pending Dues</span><span>{{ defaulters_count }}</span></a>
        <a href="/?filter=advance" class="sb-item {{ 'active' if filter_type=='advance' else '' }}"><span>Advance Credit</span><span>{{ advance_count }}</span></a>
        <a href="/?filter=promises" class="sb-item {{ 'active' if filter_type=='promises' else '' }}"><span>Promise Dates</span><span>{{ promises_count }}</span></a>
        <a href="/?filter=baddebt" class="sb-item {{ 'active' if filter_type=='baddebt' else '' }}" style="color:#fda4af;"><span>BadDebts</span><span>{{ bad_count }}</span></a>
        <a href="/?filter=expiring" class="sb-item {{ 'active' if filter_type=='expiring' else '' }}" style="color:#fbbf24;"><span>Expiring Soon (3d)</span></a>
        <button onclick="openMonthPending()" class="sb-item" style="color:#f472b6;"><span>1-Year Month History</span></button>
        <button onclick="openModal('managePkgModal')" class="sb-item"><span>Packages</span><span>{{ packages|length }}</span></button>
        <button onclick="openModal('manageAreaModal')" class="sb-item"><span>Cities &amp; Boxes</span><span>{{ areas|length }}</span></button>
        <div class="sb-sec">Operations &amp; Finance</div>
        <button onclick="openModal('officerModal')" class="sb-item"><span>Recovery Officers</span><span>{{ officers|length }}</span></button>
        <button onclick="openModal('dealerModal')" class="sb-item"><span>Dealers Ledger</span><span>{{ dealers|length }}</span></button>
        <button onclick="openModal('inquiryModal')" class="sb-item"><span>New Inquiries</span><span>{{ inquiries|length }}</span></button>
        <button onclick="openModal('complaintModal')" class="sb-item"><span>Complaints</span><span>{{ open_complaints }}</span></button>
        <button onclick="openModal('inventoryModal')" class="sb-item"><span>Inventory &amp; Stock</span><span>{{ inventory|length }}</span></button>
        <button onclick="openModal('posModal')" class="sb-item"><span>Point of Sale (POS)</span></button>
        <button onclick="openModal('expenseModal')" class="sb-item"><span>Expenses</span></button>
        <button onclick="openModal('rechargeModal')" class="sb-item"><span>Company Recharge</span></button>
        <button onclick="openModal('hrmModal')" class="sb-item"><span>HRM &amp; Salaries</span><span>{{ staff|length }}</span></button>
        <div class="sb-sec">System &amp; Backup</div>
        <button onclick="openModal('csvImportModal')" class="sb-item" style="color:#34d399;"><span>Import Users (CSV)</span></button>
        <a href="/export_csv" class="sb-item" style="color:#38bdf8;"><span>Export Users (Excel)</span></a>
        <a href="/download_db" class="sb-item" style="color:#a5b4fc;"><span>Backup Full DB (.db)</span></a>
        <button onclick="sendBulkDefaulters(this)" class="sb-item" style="color:#4ade80;"><span>Bulk Pending WA</span></button>
        <a href="/check" target="_blank" class="sb-item"><span>Customer Bill Portal</span></a>
        <button onclick="openModal('companyModal')" class="sb-item"><span>Company Profile</span></button>
        <button onclick="openModal('nasModal')" class="sb-item"><span>NAS / RADIUS</span><span>{{ nas_list|length }}</span></button>
        <button onclick="openModal('rightsModal')" class="sb-item"><span>Operator Rights</span><span>{{ app_users|length }}</span></button>
        <button onclick="openModal('settingsModal')" class="sb-item"><span>API &amp; MikroTik</span></button>
        <a href="/logout" class="sb-item" style="color:#f87171;"><span>Logout</span></a>
    </div>
    <div class="sb-foot">Created &amp; Powered by<br><strong style="color:#fff;">Muzammal.H</strong></div>
</aside>
<div class="main-wrap">
    <div class="topbar">
        <div style="display:flex;align-items:center;gap:10px;"><button onclick="document.getElementById('sideNav').classList.toggle('show')" class="btn btn-gray" style="padding:6px 10px;">Menu</button><span style="font-weight:700;font-size:15px;">{{ cfg.comp_name }}</span></div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;">
            <button onclick="openWhatsAppQR()" class="btn" style="background:#16a34a;padding:6px 12px;font-size:12px;">WhatsApp QR</button>
            <button onclick="checkLiveOnline()" class="btn btn-green" style="padding:6px 12px;font-size:12px;">Live Online</button>
            <button onclick="openModal('userModal')" class="btn btn-blue" style="padding:6px 12px;font-size:12px;">+ Add User</button>
            <a href="/logout" class="btn" style="background:#e11d48;padding:6px 12px;font-size:12px;">Logout</a>
        </div>
    </div>
    <div class="container">
        <div id="toastBox" style="display:{{ 'block' if msg_alert else 'none' }};background:#059669;color:#fff;padding:11px 15px;border-radius:10px;margin-bottom:16px;font-weight:600;font-size:13px;">{{ msg_alert }}</div>
        <div class="stats-grid">
            <div class="card"><div class="card-title blue">Active / Total</div><div class="card-val">{{ active_users }} / {{ total_users }}</div><div class="card-sub">1st Auto-Bill: {{ 'ON' if cfg.auto_bill_1st=='1' else 'OFF' }}</div></div>
            <div class="card"><div class="card-title red">Pending Dues</div><div class="card-val">Rs. {{ "{:,.0f}".format(total_balance) }}</div><div class="card-sub">{{ defaulters_count }} pending users</div></div>
            <div class="card"><div class="card-title green">Advance Credit</div><div class="card-val">Rs. {{ "{:,.0f}".format(total_advance) }}</div><div class="card-sub">{{ advance_count }} advance users</div></div>
            <div class="card"><div class="card-title green">Month Collection</div><div class="card-val">Rs. {{ "{:,.0f}".format(month_collection) }}</div><div class="card-sub">Today: Rs. {{ "{:,.0f}".format(today_collection) }}</div></div>
            <div class="card"><div class="card-title amber">Net Profit / BadDebt</div><div class="card-val">Rs. {{ "{:,.0f}".format(month_collection - month_expense) }}</div><div class="card-sub">BadDebts: Rs. {{ "{:,.0f}".format(total_bad) }}</div></div>
        </div>
        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(285px,1fr));gap:14px;margin-bottom:18px;">
            <div class="card" style="display:flex;align-items:center;gap:16px;">
                {% set pct = ((active_users / total_users)*100)|int if total_users > 0 else 0 %}
                <div style="width:80px;height:80px;border-radius:50%;background:conic-gradient(#10b981 0% {{ pct }}%, #f43f5e {{ pct }}% 100%);display:flex;align-items:center;justify-content:center;flex-shrink:0;"><div style="width:52px;height:52px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:13px;">{{ pct }}%</div></div>
                <div><div class="card-title blue">Connection Summary</div><div style="font-size:13px;font-weight:700;color:#059669;">&#9679; Active: {{ active_users }}</div><div style="font-size:13px;font-weight:700;color:#e11d48;">&#9679; Inactive: {{ total_users - active_users }}</div><div class="card-sub">Powered by Muzammal.H</div></div>
            </div>
            <div class="card"><div class="card-title green">Last 6-Month Collection Graph</div>
                <div style="display:flex;align-items:flex-end;gap:10px;height:82px;padding-top:10px;">
                    {% set mx = namespace(v=1) %}{% for m in m6_stats %}{% if m.col > mx.v %}{% set mx.v = m.col %}{% endif %}{% endfor %}
                    {% for m in m6_stats %}<div style="flex:1;text-align:center;"><div style="height:{{ ((m.col/mx.v)*56)|int + 6 }}px;background:linear-gradient(180deg,#10b981,#059669);border-radius:5px 5px 0 0;" title="Rs. {{ m.col }}"></div><div style="font-size:10px;color:#64748b;margin-top:3px;font-weight:700;">{{ m.lbl }}</div></div>{% endfor %}
                </div>
            </div>
            <div class="card"><div class="card-title blue">Package-Wise Users Graph</div>
                {% for pk in pkg_stats %}<div style="margin-top:5px;font-size:11.5px;display:flex;justify-content:space-between;"><span><strong>{{ pk.name }}</strong></span><span>{{ pk.cnt }} users</span></div><div style="height:7px;background:#e2e8f0;border-radius:5px;margin-top:2px;"><div style="width:{{ ((pk.cnt/total_users)*100)|int if total_users>0 else 0 }}%;height:100%;background:#2563eb;border-radius:5px;"></div></div>{% endfor %}
            </div>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px;"><button onclick="openModal('userModal')" class="btn btn-blue">+ Add User</button><button onclick="openModal('managePkgModal')" class="btn btn-green">+ Add Package</button><button onclick="openModal('manageAreaModal')" class="btn btn-indigo">+ Add City / Area</button><button onclick="openOffCash()" class="btn" style="background:#7c3aed;">Officer Cash Today</button><span id="syncBadge" style="margin-left:auto;font-size:12px;font-weight:700;padding:6px 12px;border-radius:8px;background:#d1fae5;color:#047857;">Online &amp; Synced</span></div><div class="tab-bar">
            <button class="tab-btn active" onclick="switchDashTab('tabUsers', this)">Users Directory ({{ users|length }})</button>
            <button class="tab-btn" onclick="switchDashTab('tabCols', this)">Recent Collections ({{ collections|length }})</button>
            <button class="tab-btn" onclick="switchDashTab('tabExps', this)">Expenses ({{ expenses|length }})</button>
            <a href="/generate_bills" onclick="return confirm('Generate monthly bills for all Active users?')" class="tab-btn" style="background:#d97706;color:#fff;text-decoration:none;">+ Generate Monthly Bills</a>
        </div>
        <div id="tabUsers" class="table-box" style="margin-bottom:20px;">
            <div class="table-head"><h3>Users Directory ({{ users|length }})</h3><input type="text" id="searchInput" onkeyup="filterTable()" placeholder="Search Name / City / Month / PPPoE..." class="search-box"></div>
            <div class="table-scroll"><table id="usersTable">
                <thead><tr><th>ID</th><th>Customer</th><th>PPPoE</th><th>Pkg</th><th>City/Area/Box</th><th>Expiry</th><th>Pending / Advance</th><th>Status</th><th>Actions</th></tr></thead>
                <tbody>{% for u in users %}<tr>
                    <td>#{{ u.id }}</td><td><strong>{{ u.full_name }}</strong><div style="font-size:11px;color:#64748b;">{{ u.phone }}</div></td>
                    <td style="color:#2563eb;font-family:monospace;">{{ u.pppoe_user }}</td><td><strong>{{ u.pkg_name or 'N/A' }}</strong><div style='font-size:11px;color:#2563eb;font-weight:700;'>Fee: Rs. {{ '{:,.0f}'.format(u.pkg_price or 0) }}/mo</div></td>
                    <td><strong>{{ u.city_name or '' }}</strong> - {{ u.area_name or '' }} ({{ u.box_name or '' }})</td>
                    <td><div>{{ u.expiry_date }}</div>{% if u.promise_date %}<div style="font-size:11px;color:#d97706;font-weight:700;">Promise: {{ u.promise_date }}</div>{% endif %}</td>
                    <td>{% if u.balance > 0 %}<div style="color:#e11d48;font-weight:700;">Pending: Rs. {{ "{:,.0f}".format(u.balance) }}</div>{% if u.pending_months %}<div style="font-size:10px;background:#ffe4e6;color:#be123c;padding:2px 5px;border-radius:4px;display:inline-block;">{{ u.pending_months }}</div>{% endif %}{% elif u.balance < 0 %}{% set adv = (u.balance * -1) %}{% set mos = (adv // u.pkg_price)|int if u.pkg_price else 0 %}<div style="color:#059669;font-weight:700;">Advance: Rs. {{ "{:,.0f}".format(adv) }}</div><div style="font-size:10px;background:#d1fae5;color:#047857;padding:2px 5px;border-radius:4px;display:inline-block;">~{{ mos }} Mo Ahead</div>{% else %}<span style="color:#059669;font-weight:700;">Clear</span>{% endif %}</td>
                    <td><span class="{{ 'pill-active' if u.status == 'Active' else 'pill-inactive' }}">{{ u.status }}</span></td>
                    <td style="white-space:nowrap;">
                        <button onclick="openCollect('{{ u.id }}','{{ u.full_name }}','{{ u.balance }}','{{ u.pkg_price or 0 }}')" style="background:#059669;color:#fff;border:none;padding:4px 7px;border-radius:5px;font-size:11px;cursor:pointer;">Collect</button>
                        <button onclick="openUserLedger('{{ u.id }}')" style="background:#0284c7;color:#fff;border:none;padding:4px 7px;border-radius:5px;font-size:11px;cursor:pointer;">History</button>
                        <a href="/print_bill/{{ u.id }}" target="_blank" style="background:#0f172a;color:#fff;padding:4px 7px;border-radius:5px;text-decoration:none;font-size:11px;">Bill</a>
                        <button onclick="openPromise('{{ u.id }}','{{ u.full_name }}','{{ u.promise_date }}','{{ u.promise_note }}')" style="background:#d97706;color:#fff;border:none;padding:4px 7px;border-radius:5px;font-size:11px;cursor:pointer;">Promise</button>
                        <button onclick="sendDirectWA(this,'{{ u.phone }}','{{ u.full_name }}','{{ u.pppoe_user }}','{{ u.balance }}','{{ u.pending_months }}','{{ u.expiry_date }}')" style="background:#16a34a;color:#fff;border:none;padding:4px 7px;border-radius:5px;font-size:11px;cursor:pointer;">WA</button>
                        <button onclick="openEditUser('{{ u.id }}','{{ u.full_name }}','{{ u.phone }}','{{ u.pppoe_user }}','{{ u.package_id }}','{{ u.area_id }}','{{ u.vlan }}','{{ u.expiry_date }}','{{ u.balance }}','{{ u.pending_months }}')" style="background:#4f46e5;color:#fff;border:none;padding:4px 7px;border-radius:5px;font-size:11px;cursor:pointer;">Edit</button>
                        <a href="/toggle_status/{{ u.id }}" class="toggle-link">On/Off</a>
                        <a href="/mark_baddebt/{{ u.id }}" onclick="return confirm('Mark as BadDebt?')" style="background:#fef3c7;color:#b45309;padding:4px 6px;border-radius:5px;text-decoration:none;font-size:11px;">BadDebt</a>
                        <a href="/delete_user/{{ u.id }}" onclick="return confirm('Delete?')" style="background:#ffe4e6;color:#be123c;padding:4px 6px;border-radius:5px;text-decoration:none;font-size:11px;">Del</a>
                    </td>
                </tr>{% else %}<tr><td colspan="9" style="text-align:center;padding:25px;color:#94a3b8;">No records.</td></tr>{% endfor %}</tbody>
            </table></div>
        </div>
        <div id="tabCols" class="table-box" style="display:none;margin-bottom:20px;"><div class="table-head"><h3>Recent Collections</h3></div><div class="table-scroll"><table>
            <thead><tr><th>Rec #</th><th>Date</th><th>Customer</th><th>Officer</th><th>Paid</th><th>Disc</th><th>Method</th><th>Actions</th></tr></thead>
            <tbody>{% for c in collections %}<tr><td><strong>#REC-{{ c.id }}</strong></td><td>{{ c.paid_date }}</td><td><strong>{{ c.full_name }}</strong> ({{ c.pppoe_user }})</td><td>{{ c.officer_name }}</td><td style="color:#059669;font-weight:700;">Rs. {{ "{:,.0f}".format(c.amount) }}</td><td>Rs. {{ "{:,.0f}".format(c.discount) }}</td><td>{{ c.method }}</td><td style="white-space:nowrap;"><a href="/print_receipt/{{ c.id }}" target="_blank" style="background:#0f172a;color:#fff;padding:4px 8px;border-radius:5px;text-decoration:none;font-size:11px;">Print Slip</a> <button onclick="sendDirectReceiptWA(this,'{{ c.phone }}','{{ c.full_name }}','{{ c.pppoe_user }}','{{ c.id }}','{{ c.amount }}','{{ c.discount }}','{{ c.rem_bal }}','{{ c.method }}','{{ c.paid_date }}')" style="background:#16a34a;color:#fff;border:none;padding:4px 8px;border-radius:5px;font-size:11px;cursor:pointer;">Send Receipt</button> <a href="/delete_collection/{{ c.id }}" onclick="return confirm('Delete?')" style="color:red;font-size:11px;">Del</a></td></tr>{% endfor %}</tbody>
        </table></div></div>
        <div id="tabExps" class="table-box" style="display:none;margin-bottom:20px;"><div class="table-head"><h3>Recent Expenses</h3></div><div class="table-scroll"><table>
            <thead><tr><th>Date</th><th>Title</th><th>Category</th><th>Amount</th></tr></thead>
            <tbody>{% for e in expenses %}<tr><td>{{ e.exp_date }}</td><td>{{ e.title }}</td><td>{{ e.category }}</td><td style="color:#e11d48;font-weight:700;">Rs. {{ e.amount }}</td></tr>{% endfor %}</tbody>
        </table></div></div>
    </div>
    <footer style="text-align:center;padding:16px;border-top:1px solid #e2e8f0;background:#fff;color:#64748b;font-size:12px;">&copy; 2026 <strong style="color:#1e3a8a;">Login.Me</strong> ISP Manager v2.0 &bull; Created &amp; Powered by <strong style="color:#2563eb;">Muzammal.H</strong></footer>
</div>
<div id="collectModal" class="modal"><div class="modal-card"><div class="modal-header"><h3 id="cTitle">Receive Payment</h3><button onclick="closeModal('collectModal')" class="btn btn-gray">X</button></div>
    <form action="/collect_payment" method="POST"><input type="hidden" name="user_id" id="cUserId"><input type="hidden" id="cPkgPrice">
        <div class="form-row form-group"><div><label>Advance Quick Select</label><select onchange="setAdvanceMonths(this.value)"><option value="0">Pending / Custom</option><option value="1">1 Month</option><option value="3">3 Months Adv</option><option value="6">6 Months Adv</option><option value="12">1 Year Adv</option></select></div>
        <div><label>Received By</label><select name="officer_name"><option value="Admin">Admin</option>{% for o in officers %}<option value="{{ o.name }}">{{ o.name }}</option>{% endfor %}</select></div></div>
        <div class="form-row form-group"><div><label>Amount (Rs.) *</label><input type="number" name="amount" id="cAmount" required></div><div><label>Discount</label><input type="number" name="discount" value="0"></div></div>
        <div class="form-row form-group"><div><label>Method</label><select name="method"><option value="Cash">Cash</option><option value="JazzCash">JazzCash</option><option value="EasyPaisa">EasyPaisa</option><option value="Bank">Bank</option></select></div><div><label>Note</label><input type="text" name="note" id="cNote"></div></div>
        <div class="modal-footer"><button type="button" onclick="closeModal('collectModal')" class="btn btn-gray">Cancel</button><button type="submit" class="btn btn-green">Save Payment</button></div>
    </form>
</div></div>
<div id="ledgerModal" class="modal"><div class="modal-card" style="max-width:560px;"><div class="modal-header"><h3 id="ldTitle">1-Year Customer History</h3><button onclick="closeModal('ledgerModal')" class="btn btn-gray">X</button></div><div id="ldSummary" style="background:#f8fafc;padding:10px;border-radius:8px;margin-bottom:10px;font-size:13px;"></div><div id="ldBody">Loading...</div></div></div>
<div id="monthPendModal" class="modal"><div class="modal-card" style="max-width:560px;"><div class="modal-header"><h3>Month-Wise Pending History (1 Year)</h3><button onclick="closeModal('monthPendModal')" class="btn btn-gray">X</button></div><div style="display:flex;gap:8px;margin-bottom:12px;"><input type="text" id="mpInput" value="Nov 2026"><button onclick="loadMonthPending()" class="btn btn-blue">Check</button></div><div id="mpBody">Loading...</div></div></div>
<div id="userModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>Add User</h3><button onclick="closeModal('userModal')" class="btn btn-gray">X</button></div>
    <form action="/add_user" method="POST"><div class="form-group"><label>Full Name *</label><input type="text" name="full_name" required></div><div class="form-row form-group"><div><label>Phone *</label><input type="text" name="phone" required></div><div><label>PPPoE *</label><input type="text" name="pppoe_user" required></div></div><div class="form-row form-group"><div><label>Package *</label><select name="package_id" required>{% for p in packages %}<option value="{{ p.id }}">{{ p.name }}</option>{% endfor %}</select></div><div><label>Location *</label><select name="area_id" required>{% for a in areas %}<option value="{{ a.id }}">{{ a.city_name }}-{{ a.area_name }}({{ a.box_name }})</option>{% endfor %}</select></div></div><div class="form-row form-group"><div><label>VLAN</label><input type="text" name="vlan" value="2143"></div><div><label>Expiry *</label><input type="date" name="expiry_date" required></div></div><div class="modal-footer"><button type="button" onclick="closeModal('userModal')" class="btn btn-gray">Cancel</button><button type="submit" class="btn btn-blue">Save</button></div></form>
</div></div>
<div id="editUserModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>Edit User</h3><button onclick="closeModal('editUserModal')" class="btn btn-gray">X</button></div>
    <form action="/edit_user" method="POST"><input type="hidden" name="user_id" id="eUserId"><div class="form-group"><label>Name *</label><input type="text" name="full_name" id="eName" required></div><div class="form-row form-group"><div><label>Phone *</label><input type="text" name="phone" id="ePhone" required></div><div><label>PPPoE *</label><input type="text" name="pppoe_user" id="ePppoe" required></div></div><div class="form-row form-group"><div><label>Package</label><select name="package_id" id="ePkg">{% for p in packages %}<option value="{{ p.id }}">{{ p.name }}</option>{% endfor %}</select></div><div><label>Location</label><select name="area_id" id="eArea">{% for a in areas %}<option value="{{ a.id }}">{{ a.city_name }}-{{ a.area_name }}({{ a.box_name }})</option>{% endfor %}</select></div></div><div class="form-row form-group"><div><label>VLAN</label><input type="text" name="vlan" id="eVlan"></div><div><label>Expiry</label><input type="date" name="expiry_date" id="eExp"></div></div><div class="form-row form-group"><div><label>Balance (- Adv)</label><input type="number" name="balance" id="eBal"></div><div><label>Pending Months</label><input type="text" name="pending_months" id="ePm"></div></div><div class="modal-footer"><button type="button" onclick="closeModal('editUserModal')" class="btn btn-gray">Cancel</button><button type="submit" class="btn btn-indigo">Update</button></div></form>
</div></div>
<div id="promiseModal" class="modal"><div class="modal-card"><div class="modal-header"><h3 id="pTitle">Set Promise</h3><button onclick="closeModal('promiseModal')" class="btn btn-gray">X</button></div><form action="/set_promise" method="POST"><input type="hidden" name="user_id" id="pUserId"><div class="form-group"><label>Date *</label><input type="date" name="promise_date" id="pDate" required></div><div class="form-group"><label>Reason</label><input type="text" name="promise_note" id="pNote"></div><div class="modal-footer"><button type="button" onclick="closeModal('promiseModal')" class="btn btn-gray">Cancel</button><button type="submit" class="btn" style="background:#d97706;">Save</button></div></form></div></div>
<div id="managePkgModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>Packages</h3><button onclick="closeModal('managePkgModal')" class="btn btn-gray">X</button></div><form action="/add_package" method="POST" style="margin-bottom:10px;"><div class="form-row form-group"><input type="text" name="name" placeholder="Name" required><input type="text" name="speed" placeholder="Speed" required></div><div class="form-row"><input type="number" name="price" placeholder="Price" required><button type="submit" class="btn btn-green">Add</button></div></form><table><thead><tr><th>Name</th><th>Speed</th><th>Price</th><th>Del</th></tr></thead><tbody>{% for p in packages %}<tr><td>{{ p.name }}</td><td>{{ p.speed }}</td><td>{{ p.price }}</td><td><a href="/delete_package/{{ p.id }}" style="color:red;">Del</a></td></tr>{% endfor %}</tbody></table></div></div>
<div id="manageAreaModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>Cities &amp; Boxes</h3><button onclick="closeModal('manageAreaModal')" class="btn btn-gray">X</button></div><form action="/add_area" method="POST" style="margin-bottom:10px;"><div class="form-row form-group"><input type="text" name="city_name" placeholder="City" required><input type="text" name="area_name" placeholder="Area" required></div><div class="form-row"><input type="text" name="box_name" placeholder="Box" required><button type="submit" class="btn btn-indigo">Add</button></div></form><table><thead><tr><th>City</th><th>Area</th><th>Box</th><th>Del</th></tr></thead><tbody>{% for a in areas %}<tr><td>{{ a.city_name }}</td><td>{{ a.area_name }}</td><td>{{ a.box_name }}</td><td><a href="/delete_area/{{ a.id }}" style="color:red;">Del</a></td></tr>{% endfor %}</tbody></table></div></div>
<div id="officerModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>Recovery Officers</h3><button onclick="closeModal('officerModal')" class="btn btn-gray">X</button></div><form action="/add_officer" method="POST" style="margin-bottom:10px;"><div class="form-row form-group"><input type="text" name="name" placeholder="Name" required><input type="text" name="phone" placeholder="Phone"></div><div class="form-row"><input type="text" name="assigned_area" placeholder="Area" required><button type="submit" class="btn btn-blue">Add</button></div></form><table><thead><tr><th>Name</th><th>Area</th><th>Del</th></tr></thead><tbody>{% for o in officers %}<tr><td>{{ o.name }}</td><td>{{ o.assigned_area }}</td><td><a href="/delete_officer/{{ o.id }}" style="color:red;">Del</a></td></tr>{% endfor %}</tbody></table></div></div>
<div id="dealerModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>Dealers Ledger</h3><button onclick="closeModal('dealerModal')" class="btn btn-gray">X</button></div><form action="/add_dealer" method="POST" style="margin-bottom:8px;"><div class="form-row"><input type="text" name="name" placeholder="Dealer" required><input type="text" name="phone" placeholder="Phone" required><input type="text" name="city" placeholder="City" required><button type="submit" class="btn btn-blue">Add</button></div></form><form action="/collect_dealer" method="POST" style="margin-bottom:10px;"><div class="form-row"><select name="dealer_id">{% for d in dealers %}<option value="{{ d.id }}">{{ d.name }} (Rs.{{ d.balance }})</option>{% endfor %}</select><input type="number" name="amount" placeholder="Receive Rs." required><button type="submit" class="btn btn-green">Receive</button></div></form><table><thead><tr><th>Dealer</th><th>City</th><th>Bal</th><th>Del</th></tr></thead><tbody>{% for d in dealers %}<tr><td>{{ d.name }}</td><td>{{ d.city }}</td><td>Rs. {{ d.balance }}</td><td><a href="/delete_dealer/{{ d.id }}" style="color:red;">Del</a></td></tr>{% endfor %}</tbody></table></div></div>
<div id="inventoryModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>Inventory</h3><button onclick="closeModal('inventoryModal')" class="btn btn-gray">X</button></div><form action="/add_inventory" method="POST" style="margin-bottom:10px;"><div class="form-row"><input type="text" name="item_name" placeholder="Item" required><input type="number" name="qty" placeholder="Qty" required><input type="number" name="damaged" value="0"><button type="submit" class="btn btn-indigo">Add</button></div></form><table><thead><tr><th>Item</th><th>Stock</th><th>Damaged</th><th>Del</th></tr></thead><tbody>{% for i in inventory %}<tr><td>{{ i.item_name }}</td><td>{{ i.qty }}</td><td>{{ i.damaged }}</td><td><a href="/delete_inventory/{{ i.id }}" style="color:red;">Del</a></td></tr>{% endfor %}</tbody></table></div></div>
<div id="posModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>Point of Sale</h3><button onclick="closeModal('posModal')" class="btn btn-gray">X</button></div><form action="/add_pos_sale" method="POST" style="margin-bottom:10px;"><div class="form-row form-group"><select name="item_id">{% for i in inventory %}<option value="{{ i.id }}">{{ i.item_name }} ({{ i.qty }})</option>{% endfor %}</select><input type="text" name="customer_name" placeholder="Customer" required></div><div class="form-row"><input type="number" name="qty" value="1"><input type="number" name="total_price" placeholder="Price" required><button type="submit" class="btn btn-green">Sell</button></div></form></div></div>
<div id="expenseModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>Expenses</h3><button onclick="closeModal('expenseModal')" class="btn btn-gray">X</button></div><form action="/add_expense" method="POST" style="margin-bottom:10px;"><div class="form-row"><input type="text" name="title" placeholder="Title" required><select name="category"><option value="Bandwidth">Bandwidth</option><option value="Salary">Salary</option><option value="General">General</option></select><input type="number" name="amount" placeholder="Rs." required><button type="submit" class="btn" style="background:#e11d48;">Add</button></div></form><table><thead><tr><th>Date</th><th>Title</th><th>Rs.</th><th>Del</th></tr></thead><tbody>{% for e in expenses %}<tr><td>{{ e.exp_date }}</td><td>{{ e.title }}</td><td>{{ e.amount }}</td><td><a href="/delete_expense/{{ e.id }}" style="color:red;">Del</a></td></tr>{% endfor %}</tbody></table></div></div>
﻿<div id="complaintModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>Complaints</h3><button onclick="closeModal('complaintModal')" class="btn btn-gray">X</button></div><form action="/add_complaint" method="POST" style="margin-bottom:10px;"><div class="form-row"><select name="user_id">{% for u in users %}<option value="{{ u.id }}">{{ u.full_name }}</option>{% endfor %}</select><input type="text" name="issue" placeholder="Issue" required><button type="submit" class="btn btn-blue">Open</button></div></form><table><thead><tr><th>User</th><th>Issue</th><th>Status</th><th>Action</th></tr></thead><tbody>{% for cp in complaints %}<tr><td>{{ cp.full_name }}</td><td>{{ cp.issue }}</td><td>{{ cp.status }}</td><td>{% if cp.status=='Open' %}<a href="/resolve_complaint/{{ cp.id }}" style="color:#059669;">Resolve</a>{% else %}Done{% endif %}</td></tr>{% endfor %}</tbody></table></div></div>
<div id="inquiryModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>New Inquiries</h3><button onclick="closeModal('inquiryModal')" class="btn btn-gray">X</button></div><form action="/add_inquiry" method="POST" style="margin-bottom:10px;"><div class="form-row form-group"><input type="text" name="name" placeholder="Name" required><input type="text" name="phone" placeholder="Phone" required></div><div class="form-row"><input type="text" name="address" placeholder="Area" required><input type="text" name="pkg_note" placeholder="Package Note"><button type="submit" class="btn btn-green">Save</button></div></form><table><thead><tr><th>Name</th><th>Phone</th><th>Area</th><th>Del</th></tr></thead><tbody>{% for iq in inquiries %}<tr><td>{{ iq.name }}</td><td>{{ iq.phone }}</td><td>{{ iq.address }}</td><td><a href="/delete_inquiry/{{ iq.id }}" style="color:red;">Del</a></td></tr>{% endfor %}</tbody></table></div></div>
<div id="rechargeModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>Company Recharge</h3><button onclick="closeModal('rechargeModal')" class="btn btn-gray">X</button></div><form action="/add_recharge" method="POST"><div class="form-row form-group"><input type="text" name="provider" placeholder="Provider" required><input type="text" name="plan_name" placeholder="Plan" required></div><div class="form-row"><input type="number" name="amount" placeholder="Rs." required><input type="date" name="exp_date" required><button type="submit" class="btn btn-blue">Save</button></div></form></div></div>
<div id="hrmModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>HRM &amp; Salaries</h3><button onclick="closeModal('hrmModal')" class="btn btn-gray">X</button></div><form action="/add_staff" method="POST" style="margin-bottom:10px;"><div class="form-row"><input type="text" name="name" placeholder="Name" required><input type="text" name="role" placeholder="Role" required><input type="number" name="base_salary" placeholder="Salary" required><button type="submit" class="btn btn-blue">Add</button></div></form><table><thead><tr><th>Name</th><th>Role</th><th>Salary</th><th>Pay</th></tr></thead><tbody>{% for s in staff %}<tr><td>{{ s.name }}</td><td>{{ s.role }}</td><td>{{ s.base_salary }}</td><td><a href="/pay_salary/{{ s.id }}" style="color:#059669;">Pay</a></td></tr>{% endfor %}</tbody></table></div></div>
<div id="nasModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>NAS / RADIUS</h3><button onclick="closeModal('nasModal')" class="btn btn-gray">X</button></div><form action="/add_nas" method="POST"><div class="form-row form-group"><input type="text" name="nas_name" placeholder="NAS Name" required><input type="text" name="ip_addr" placeholder="IP Address" required></div><div class="form-row"><select name="nas_type"><option value="MikroTik">MikroTik</option><option value="RADIUS">RADIUS</option></select><input type="text" name="secret" placeholder="Secret" required><button type="submit" class="btn btn-blue">Add</button></div></form></div></div>
<div id="rightsModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>Operator Logins</h3><button onclick="closeModal('rightsModal')" class="btn btn-gray">X</button></div><form action="/add_app_user" method="POST" style="margin-bottom:10px;"><div class="form-row"><input type="text" name="username" placeholder="User" required><input type="text" name="password" placeholder="Pass" required><select name="role"><option value="Operator">Operator</option><option value="Admin">Admin</option></select><button type="submit" class="btn btn-blue">Add</button></div></form><table><thead><tr><th>User</th><th>Role</th><th>Del</th></tr></thead><tbody>{% for au in app_users %}<tr><td>{{ au.username }}</td><td>{{ au.role }}</td><td><a href="/delete_app_user/{{ au.id }}" style="color:red;">Del</a></td></tr>{% endfor %}</tbody></table></div></div>
<div id="csvImportModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>Import Users (CSV)</h3><button onclick="closeModal('csvImportModal')" class="btn btn-gray">X</button></div><p style="margin-bottom:10px;"><a href="/sample_csv" style="color:#2563eb;font-weight:700;">Download Sample CSV Template</a></p><form action="/import_csv" method="POST" enctype="multipart/form-data"><div class="form-group"><input type="file" name="csv_file" accept=".csv" required></div><button type="submit" class="btn btn-green">Upload</button></form></div></div>
<div id="companyModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>Company Profile</h3><button onclick="closeModal('companyModal')" class="btn btn-gray">X</button></div><form action="/save_company" method="POST"><div class="form-group"><label>Name</label><input type="text" name="comp_name" value="{{ cfg.comp_name }}"></div><div class="form-group"><label>Phone</label><input type="text" name="comp_phone" value="{{ cfg.comp_phone }}"></div><div class="form-group"><label>Address</label><input type="text" name="comp_addr" value="{{ cfg.comp_addr }}"></div><button type="submit" class="btn btn-blue">Save</button></form></div></div>
<div id="settingsModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>Settings &amp; MikroTik</h3><button onclick="closeModal('settingsModal')" class="btn btn-gray">X</button></div><form action="/save_settings" method="POST"><div class="form-row form-group"><div><label>Admin User</label><input type="text" name="admin_user" value="{{ cfg.admin_user }}"></div><div><label>Admin Pass</label><input type="text" name="admin_pass" value="{{ cfg.admin_pass }}"></div></div><div class="form-row form-group"><div><label>Auto 1st Bill</label><select name="auto_bill_1st"><option value="1" {{ 'selected' if cfg.auto_bill_1st=='1' else '' }}>ON</option><option value="0" {{ 'selected' if cfg.auto_bill_1st=='0' else '' }}>OFF</option></select></div><div><label>MikroTik Sync</label><select name="mt_enabled"><option value="0" {{ 'selected' if cfg.mt_enabled=='0' else '' }}>OFF</option><option value="1" {{ 'selected' if cfg.mt_enabled=='1' else '' }}>ON</option></select></div></div><div class="form-row form-group"><input type="text" name="mt_ip" value="{{ cfg.mt_ip }}" placeholder="Router IP"><input type="text" name="mt_user" value="{{ cfg.mt_user }}" placeholder="Router User"><input type="text" name="mt_pass" value="{{ cfg.mt_pass }}" placeholder="Router Pass"></div><button type="submit" class="btn btn-blue">Save</button></form></div></div>
<div id="liveModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>Live MikroTik</h3><button onclick="closeModal('liveModal')" class="btn btn-gray">X</button></div><div id="liveBox">Loading...</div></div></div>
<div id="waQrModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>WhatsApp QR Link</h3><button onclick="closeModal('waQrModal')" class="btn btn-gray">X</button></div><div id="waQrBox" style="text-align:center;">Checking...</div></div></div>
<script>
    let idleSec = 0; ['mousemove','keydown','click','scroll'].forEach(ev => window.addEventListener(ev, () => idleSec = 0));
    setInterval(() => { idleSec++; if (idleSec >= 120) window.location.href = '/logout'; }, 1000);
    function openModal(id) { document.getElementById(id).classList.add('open'); }
    function closeModal(id) { document.getElementById(id).classList.remove('open'); }
    function showToast(t, ok=true) { let b=document.getElementById('toastBox'); b.style.display='block'; b.style.background=ok?'#059669':'#e11d48'; b.innerText=t; }
    function switchDashTab(id, btn){ ['tabUsers','tabCols','tabExps'].forEach(t=>document.getElementById(t).style.display='none'); document.getElementById(id).style.display='block'; document.querySelectorAll('.tab-btn').forEach(b=>b.classList.remove('active')); btn.classList.add('active'); }
    function openCollect(id, name, bal, price) { document.getElementById('cUserId').value=id; document.getElementById('cTitle').innerText='Collect: '+name; document.getElementById('cPkgPrice').value=price; document.getElementById('cAmount').value=bal>0?bal:price; openModal('collectModal'); }
    function setAdvanceMonths(m) { let p=parseFloat(document.getElementById('cPkgPrice').value||0); if(m>0 && p>0){ document.getElementById('cAmount').value=m*p; document.getElementById('cNote').value=m+' Month(s) Advance'; } }
    function openPromise(id, name, d, n) { document.getElementById('pUserId').value=id; document.getElementById('pTitle').innerText='Promise: '+name; document.getElementById('pDate').value=d; document.getElementById('pNote').value=n||''; openModal('promiseModal'); }
    function openEditUser(id, n, ph, pp, pk, ar, vl, ex, bl, pm) { document.getElementById('eUserId').value=id; document.getElementById('eName').value=n; document.getElementById('ePhone').value=ph; document.getElementById('ePppoe').value=pp; document.getElementById('ePkg').value=pk; document.getElementById('eArea').value=ar; document.getElementById('eVlan').value=vl; document.getElementById('eExp').value=ex; document.getElementById('eBal').value=bl; document.getElementById('ePm').value=pm; openModal('editUserModal'); }
    function openUserLedger(uid) { openModal('ledgerModal'); fetch('/user_ledger/'+uid).then(r=>r.json()).then(d=>{ document.getElementById('ldTitle').innerText='1-Year History: '+d.user.full_name; document.getElementById('ldSummary').innerHTML=`Expiry: <strong>${d.user.expiry_date}</strong> | Balance: <strong>Rs. ${d.user.balance}</strong> (${d.user.pending_months||'Clear'})`; let h='<h4>Monthly Bills (12 Months)</h4><table style="margin-bottom:10px;"><thead><tr><th>Month</th><th>Rs.</th><th>Status</th><th>Action</th></tr></thead><tbody>'; (d.bills||[]).forEach(b=>h+=`<tr><td>${b.month_label}</td><td>${b.amount}</td><td>${b.status}</td><td>${b.status==='Unpaid'?`<a href="/clear_month_bill/${b.id}" style="color:green;font-weight:700;">Clear Month</a>`:b.paid_date}</td></tr>`); h+='</tbody></table><h4>Payment Receipts</h4><table><thead><tr><th>Rec</th><th>Date</th><th>Paid</th><th>Method</th></tr></thead><tbody>'; d.collections.forEach(c=>h+=`<tr><td>#REC-${c.id}</td><td>${c.paid_date}</td><td>Rs. ${c.amount}</td><td>${c.method}</td></tr>`); document.getElementById('ldBody').innerHTML=h+'</tbody></table>'; }); }
    function openMonthPending() { openModal('monthPendModal'); loadMonthPending(); }
    function loadMonthPending() { let m=document.getElementById('mpInput').value; fetch('/month_defaulters?m='+encodeURIComponent(m)).then(r=>r.json()).then(rows=>{ let h='<table><thead><tr><th>User</th><th>PPPoE</th><th>Bill</th><th>Action</th></tr></thead><tbody>'; rows.forEach(r=>h+=`<tr><td>${r.full_name}</td><td>${r.pppoe_user}</td><td>Rs. ${r.amount}</td><td><a href="/clear_month_bill/${r.id}" style="color:green;font-weight:700;">Clear</a></td></tr>`); document.getElementById('mpBody').innerHTML=rows.length?h+'</tbody></table>':'<p>No pending bills for '+m+'</p>'; }); }
    function openWhatsAppQR() {
    openModal('waQrModal');
    let box = document.getElementById('waQrContent');
    box.innerHTML = 'Connecting to WhatsApp Bridge...';
    fetch('/wa_qr_status').then(r=>r.json()).then(d=>{
        if(d.status==='Connected') box.innerHTML='<h3 style="color:#059669;">WhatsApp Connected!</h3>';
        else if(d.qr) box.innerHTML='<p style="font-size:12px;color:#e11d48;font-weight:700;">Scan within 30s</p><img src="'+d.qr+'" width="200">';
        else box.innerHTML='<p style="color:#b45309;font-size:13px;">Bridge Offline! Run <b>Start_LoginMe_ISP.bat</b> or <b>node wa_server.js</b></p>';
    }).catch(()=>box.innerHTML='Bridge Offline');
}
window.addEventListener('online', syncOfflineQueue);
function syncOfflineQueue(){
    let q = JSON.parse(localStorage.getItem('mh_off_q')||'[]');
    if(!q.length) return;
    fetch('/api/sync_offline',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({items:q})}).then(r=>r.json()).then(d=>{
        localStorage.removeItem('mh_off_q'); showToast('Synced '+d.synced+' Offline Payments!'); location.reload();
    });
}
setInterval(()=>{ let b=document.getElementById('syncBadge'); if(b){ let q=JSON.parse(localStorage.getItem('mh_off_q')||'[]'); b.innerText=navigator.onLine?(q.length?'Syncing ('+q.length+')...':'Online & Synced'):'Offline Mode ('+q.length+' Saved)'; b.style.background=navigator.onLine?'#d1fae5':'#fef3c7'; } if(navigator.onLine) syncOfflineQueue(); }, 4000);
    function checkLiveOnline() { openModal('liveModal'); fetch('/mikrotik_online').then(r=>r.json()).then(d=>{ document.getElementById('liveBody').innerText = d.status==='success' ? 'Online Count: '+d.count : d.info; }); }
    function sendBulkDefaulters(btn) { if(confirm('Send Bulk WA?')) fetch('/bulk_wa_defaulters',{method:'POST'}).then(r=>r.json()).then(d=>showToast(d.info)); }
    function sendDirectWA(btn, ph, nm, pp, bl, pm, ex) { fetch('/send_wa_api',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({phone:ph,message:`*Login.Me ISP*\nAssalam-o-Alaikum *${nm}* (${pp}),\nBalance: *Rs. ${bl}* (${pm})\nExpiry: *${ex}*`})}).then(r=>r.json()).then(d=>showToast(d.info,d.status==='success')); }
    function sendDirectReceiptWA(btn, ph, nm, pp, id, pd, dc, rm, mt, dt) { fetch('/send_wa_api',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({phone:ph,message:`*Login.Me Receipt #REC-${id}*\nUser: *${nm}* (${pp})\nPaid: *Rs. ${pd}* | Bal: *Rs. ${rm}*`})}).then(r=>r.json()).then(d=>showToast(d.info,d.status==='success')); }
    function filterTable() { let q=document.getElementById("searchInput").value.toLowerCase(); document.querySelectorAll("#usersTable tbody tr").forEach(r=>r.style.display=r.innerText.toLowerCase().includes(q)?"":"none"); }
</script>
<div id="offCashModal" class="modal"><div class="modal-card"><div class="modal-header"><h3>Today Officer Cash-in-Hand</h3><button onclick="closeModal('offCashModal')" class="btn btn-gray">X</button></div><div id="offCashBody">Loading...</div></div></div>
<script>
function openOffCash(){
    openModal('offCashModal');
    fetch('/officer_cash').then(r=>r.json()).then(rows=>{
        let t='<table><thead><tr><th>Officer</th><th>Receipts</th><th>Cash in Hand</th></tr></thead><tbody>';
        rows.forEach(r=>t+='<tr><td><b>'+r.officer_name+'</b></td><td>'+r.cnt+'</td><td style="color:#059669;font-weight:700;">Rs. '+r.tot+'</td></tr>');
        document.getElementById('offCashBody').innerHTML = rows.length ? t+'</tbody></table>' : 'No collections today yet.';
    });
}
</script></body></html>''')
if not os.path.exists('templates/check.html'):
    open('templates/check.html', 'w', encoding='utf-8').write(r'''<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Login.Me Customer Portal</title><link rel="stylesheet" href="/static/style.css"></head>
<body style="display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,#0f172a,#1e3a8a);min-height:100vh;padding:16px;">
<div style="background:#fff;padding:26px;border-radius:16px;width:100%;max-width:400px;text-align:center;box-shadow:0 20px 30px rgba(0,0,0,0.3);">
    <div style="font-size:24px;font-weight:900;color:#1e3a8a;">Login<span style="color:#2563eb;">.Me</span></div>
    <div style="font-size:12px;color:#64748b;margin-bottom:16px;">Customer Bill &amp; Expiry Status</div>
    <form method="POST" style="display:flex;gap:6px;margin-bottom:16px;">
        <input type="text" name="q" value="{{ q }}" placeholder="Enter PPPoE ID or Mobile..." required>
        <button type="submit" class="btn btn-blue">Check</button>
    </form>
    {% if user %}
    <div style="text-align:left;background:#f8fafc;padding:14px;border-radius:12px;border:1px solid #e2e8f0;font-size:13px;">
        <div style="margin-bottom:6px;"><strong>Name:</strong> {{ user.full_name }}</div>
        <div style="margin-bottom:6px;"><strong>PPPoE ID:</strong> {{ user.pppoe_user }} ({{ user.pkg_name }})</div>
        <div style="margin-bottom:6px;"><strong>Expiry Date:</strong> {{ user.expiry_date }}</div>
        <div style="margin-bottom:6px;"><strong>Connection:</strong> {{ user.status }}</div>
        <div><strong>Account:</strong> {% if user.balance > 0 %}<span style="color:#e11d48;font-weight:700;">Pending Rs. {{ "{:,.0f}".format(user.balance) }} ({{ user.pending_months }})</span>{% elif user.balance < 0 %}<span style="color:#059669;font-weight:700;">Advance Rs. {{ "{:,.0f}".format(user.balance * -1) }}</span>{% else %}<span style="color:#059669;font-weight:700;">Clear (Rs. 0)</span>{% endif %}</div>
    </div>
    {% elif q %}<div style="color:#e11d48;font-size:13px;">No record found for "{{ q }}"</div>{% endif %}
    <div style="margin-top:16px;font-size:11px;color:#94a3b8;">Created &amp; Powered by <strong>Muzammal.H</strong></div>
</div></body></html>
''')
if not os.path.exists('static/style.css'):
    open('static/style.css', 'w', encoding='utf-8').write(r'''* { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', system-ui, sans-serif; }
body { background: #f8fafc; color: #0f172a; display: flex; min-height: 100vh; }
.sidebar { width: 250px; background: #0f172a; color: #cbd5e1; display: flex; flex-direction: column; position: fixed; inset: 0 auto 0 0; z-index: 60; transition: 0.25s; }
.sb-brand { padding: 18px 20px; border-bottom: 1px solid #1e293b; display: flex; align-items: center; gap: 10px; }
.logo-box { background: linear-gradient(135deg,#3b82f6,#1d4ed8); color: #fff; padding: 5px 12px; border-radius: 10px; font-weight: 900; font-size: 17px; }
.badge-v { background: #1e293b; color: #38bdf8; font-size: 10px; padding: 2px 8px; border-radius: 20px; font-weight: 700; border: 1px solid #334155; }
.sb-sec { font-size: 10px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.8px; color: #64748b; padding: 12px 14px 4px; }
.sb-menu { padding: 6px 10px; flex: 1; overflow-y: auto; display: flex; flex-direction: column; gap: 2px; }
.sb-item { display: flex; align-items: center; justify-content: space-between; padding: 8px 12px; border-radius: 8px; color: #cbd5e1; text-decoration: none; font-size: 12.5px; font-weight: 600; cursor: pointer; border: none; background: transparent; width: 100%; text-align: left; }
.sb-item:hover, .sb-item.active { background: #2563eb; color: #fff; }
.sb-foot { padding: 12px 16px; border-top: 1px solid #1e293b; font-size: 11px; color: #64748b; }
.main-wrap { margin-left: 250px; flex: 1; display: flex; flex-direction: column; min-width: 0; }
.topbar { background: #fff; padding: 12px 24px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; position: sticky; top: 0; z-index: 40; }
.container { max-width: 1320px; width: 100%; margin: 20px auto; padding: 0 22px; flex: 1; }
.stats-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(195px, 1fr)); gap: 14px; margin-bottom: 18px; }
.card { background: #fff; padding: 16px 18px; border-radius: 14px; border: 1px solid #e2e8f0; box-shadow: 0 1px 3px rgba(15,23,42,0.04); }
.card-title { font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 6px; }
.blue { color: #2563eb; } .green { color: #059669; } .red { color: #e11d48; } .amber { color: #d97706; }
.card-val { font-size: 22px; font-weight: 800; color: #0f172a; }
.card-sub { font-size: 11px; color: #64748b; margin-top: 4px; }
.btn { border: none; padding: 8px 14px; border-radius: 8px; font-size: 12.5px; font-weight: 600; cursor: pointer; color: #fff; display: inline-flex; align-items: center; gap: 6px; text-decoration: none; }
.btn:hover { opacity: 0.92; }
.btn-blue { background: #2563eb; } .btn-green { background: #059669; } .btn-indigo { background: #4f46e5; } .btn-gray { background: #e2e8f0; color: #334155; }
.tab-bar { display: inline-flex; gap: 6px; background: #e2e8f0; padding: 4px; border-radius: 10px; margin-bottom: 14px; flex-wrap: wrap; }
.tab-btn { border: none; padding: 7px 14px; border-radius: 8px; font-size: 12px; font-weight: 700; cursor: pointer; background: transparent; color: #475569; }
.tab-btn.active { background: #2563eb; color: #fff; box-shadow: 0 2px 4px rgba(37,99,235,0.3); }
.table-box { background: #fff; border-radius: 14px; border: 1px solid #e2e8f0; overflow: hidden; box-shadow: 0 1px 3px rgba(15,23,42,0.04); }
.table-head { padding: 14px 18px; border-bottom: 1px solid #e2e8f0; display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px; }
.search-box { padding: 7px 12px; border: 1px solid #cbd5e1; border-radius: 8px; font-size: 13px; width: 240px; }
.table-scroll { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; text-align: left; font-size: 13px; }
th { background: #f8fafc; color: #64748b; font-size: 11px; text-transform: uppercase; padding: 11px 14px; border-bottom: 1px solid #e2e8f0; }
td { padding: 10px 14px; border-bottom: 1px solid #f1f5f9; }
tr:hover { background: #f8fafc; }
.pill-active { background: #d1fae5; color: #047857; padding: 3px 9px; border-radius: 20px; font-size: 11px; font-weight: 700; }
.pill-inactive { background: #ffe4e6; color: #be123c; padding: 3px 9px; border-radius: 20px; font-size: 11px; font-weight: 700; }
.toggle-link { background: #e2e8f0; color: #334155; padding: 4px 8px; border-radius: 5px; text-decoration: none; font-size: 11px; font-weight: 600; }
.modal { display: none; position: fixed; inset: 0; background: rgba(15,23,42,0.6); align-items: center; justify-content: center; padding: 16px; z-index: 100; }
.modal.open { display: flex; }
.modal-card { background: #fff; border-radius: 14px; width: 100%; max-width: 480px; padding: 22px; box-shadow: 0 20px 25px rgba(0,0,0,0.2); max-height: 90vh; overflow-y: auto; }
.modal-header { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #e2e8f0; padding-bottom: 10px; margin-bottom: 14px; }
.form-group { margin-bottom: 10px; }
.form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
label { display: block; font-size: 11px; font-weight: 700; color: #475569; margin-bottom: 4px; }
input, select { width: 100%; padding: 8px 10px; border: 1px solid #cbd5e1; border-radius: 7px; font-size: 13px; background: #fff; }
.modal-footer { display: flex; justify-content: flex-end; gap: 8px; margin-top: 14px; }
@media (max-width: 768px) { .sidebar { transform: translateX(-100%); } .sidebar.show { transform: translateX(0); } .main-wrap { margin-left: 0; } }
''')
from flask import Flask, render_template, request, redirect, url_for, jsonify, Response, session, send_file
import sqlite3, requests, csv, io, os, shutil
from datetime import datetime, timedelta

app = Flask(__name__)
app.secret_key = "LoginMe_MuzammalH_2026"
DB_NAME = "mh_isp.db"

def get_db():
    conn = sqlite3.connect(DB_NAME); conn.row_factory = sqlite3.Row; return conn

def init_db():
    conn = get_db(); c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS packages (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, speed TEXT, price REAL)")
    c.execute("CREATE TABLE IF NOT EXISTS areas (id INTEGER PRIMARY KEY AUTOINCREMENT, city_name TEXT, area_name TEXT, box_name TEXT, vlan TEXT DEFAULT '2143')")
    c.execute("CREATE TABLE IF NOT EXISTS officers (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, phone TEXT, assigned_area TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS dealers (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, phone TEXT, city TEXT, balance REAL DEFAULT 0)")
    c.execute("CREATE TABLE IF NOT EXISTS inventory (id INTEGER PRIMARY KEY AUTOINCREMENT, item_name TEXT, qty INTEGER DEFAULT 0, damaged INTEGER DEFAULT 0, unit_price REAL DEFAULT 0)")
    c.execute("CREATE TABLE IF NOT EXISTS pos_sales (id INTEGER PRIMARY KEY AUTOINCREMENT, item_id INTEGER, item_name TEXT, customer_name TEXT, qty INTEGER, total_price REAL, sale_date TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, full_name TEXT, phone TEXT, pppoe_user TEXT UNIQUE, package_id INTEGER, area_id INTEGER, vlan TEXT DEFAULT '2143', status TEXT DEFAULT 'Active', balance REAL DEFAULT 0, expiry_date TEXT, promise_date TEXT DEFAULT '', promise_note TEXT DEFAULT '', pending_months TEXT DEFAULT '', created_at TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS user_bills (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, month_label TEXT, month_ym TEXT, amount REAL, status TEXT DEFAULT 'Unpaid', paid_date TEXT DEFAULT '')")
    c.execute("CREATE TABLE IF NOT EXISTS collections (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, officer_name TEXT DEFAULT 'Admin', amount REAL, discount REAL DEFAULT 0, method TEXT DEFAULT 'Cash', note TEXT, paid_date TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, category TEXT, amount REAL, exp_date TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS complaints (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, issue TEXT, status TEXT DEFAULT 'Open', created_at TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS inquiries (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, phone TEXT, address TEXT, pkg_note TEXT, status TEXT DEFAULT 'Pending', created_at TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS recharges (id INTEGER PRIMARY KEY AUTOINCREMENT, provider TEXT, plan_name TEXT, amount REAL, exp_date TEXT, created_at TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS hrm_staff (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, role TEXT, base_salary REAL DEFAULT 0, advance_loan REAL DEFAULT 0, commission REAL DEFAULT 0, last_paid TEXT DEFAULT '')")
    c.execute("CREATE TABLE IF NOT EXISTS nas_routers (id INTEGER PRIMARY KEY AUTOINCREMENT, nas_name TEXT, ip_addr TEXT, nas_type TEXT, secret TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS app_users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE, password TEXT, role TEXT DEFAULT 'Operator', can_collect INTEGER DEFAULT 1, can_edit INTEGER DEFAULT 0)")
    c.execute("CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT)")
    cur_ym = datetime.now().strftime("%Y-%m")
    for k, v in [('mt_ip','192.168.88.1'),('mt_user','admin'),('mt_pass',''),('mt_enabled','0'),('auto_bill_1st','1'),('last_auto_bill',cur_ym),('admin_user','admin'),('admin_pass','1234'),('comp_name','Login.Me Internet Service'),('comp_phone','0300-0000000'),('comp_addr','Summundari / Toba Tek Singh')]:
        c.execute("INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)", (k, v))
    conn.commit(); conn.close()
def get_settings():
    conn = get_db(); rows = conn.execute("SELECT key, value FROM settings").fetchall(); conn.close()
    return {r['key']: r['value'] for r in rows}

def execute_monthly_billing(month_label):
    conn = get_db(); ym = datetime.now().strftime("%Y-%m")
    for u in conn.execute("SELECT users.id, users.balance, users.expiry_date, users.pending_months, packages.price FROM users JOIN packages ON users.package_id=packages.id WHERE users.status='Active'").fetchall():
        pr = float(u['price'] or 0); new_bal = float(u['balance'] or 0) + pr; st = 'Paid' if new_bal <= 0 else 'Unpaid'
        if not conn.execute("SELECT id FROM user_bills WHERE user_id=? AND month_label=?", (u['id'], month_label)).fetchone():
            conn.execute("INSERT INTO user_bills (user_id, month_label, month_ym, amount, status, paid_date) VALUES (?, ?, ?, ?, ?, ?)", (u['id'], month_label, ym, pr, st, datetime.now().strftime("%Y-%m-%d") if st=='Paid' else ''))
        pm = (u['pending_months'] or '').strip()
        if new_bal > 0 and month_label not in pm: pm = f"{pm}, {month_label}".strip(', ')
        try: new_exp = (datetime.strptime(u['expiry_date'], "%Y-%m-%d") + timedelta(days=30)).strftime("%Y-%m-%d")
        except: new_exp = (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")
        conn.execute("UPDATE users SET balance=?, expiry_date=?, pending_months=? WHERE id=?", (new_bal, new_exp, pm, u['id']))
    conn.commit(); conn.close()

def daily_tasks():
    cfg = get_settings(); now = datetime.now(); cur_ym = now.strftime("%Y-%m")
    if cfg.get('auto_bill_1st') == '1' and cfg.get('last_auto_bill') != cur_ym:
        execute_monthly_billing(now.strftime("%b %Y"))
        conn = get_db(); conn.execute("INSERT OR REPLACE INTO settings (key, value) VALUES ('last_auto_bill', ?)", (cur_ym,)); conn.commit(); conn.close()
    os.makedirs("backups", exist_ok=True); fn = f"backups/LoginMe_{now.strftime('%Y-%m-%d')}.db"
    if os.path.exists(DB_NAME) and not os.path.exists(fn):
        try: shutil.copy2(DB_NAME, fn)
        except: pass
def sync_mikrotik(pppoe_user, enable=True):
    cfg = get_settings()
    if cfg.get('mt_enabled') != '1' or not cfg.get('mt_ip'): return "MikroTik Off"
    try:
        import routeros_api
        connection = routeros_api.RouterOsApiPool(cfg['mt_ip'], username=cfg['mt_user'], password=cfg['mt_pass'], plaintext_login=True)
        api = connection.get_api(); secrets = api.get_resource('/ppp/secret'); found = secrets.get(name=pppoe_user)
        if found: secrets.set(id=found.pop().get('id'), disabled='no' if enable else 'yes')
        connection.disconnect(); return "MikroTik Synced!"
    except Exception as e: return f"MT Err: {str(e)[:25]}"

init_db()

@app.route('/login', methods=['GET', 'POST'])
def login():
    cfg = get_settings(); err = ''
    if request.method == 'POST':
        u_in = request.form.get('username'); p_in = request.form.get('password')
        if u_in == cfg.get('admin_user','admin') and p_in == cfg.get('admin_pass','1234'):
            session['logged_in'] = True; session['role'] = 'Admin'; return redirect(url_for('dashboard'))
        conn = get_db(); op = conn.execute("SELECT username, role FROM app_users WHERE username=? AND password=?", (u_in, p_in)).fetchone(); conn.close()
        if op: session['logged_in'] = True; session['role'] = op['role']; return redirect(url_for('dashboard'))
        err = 'Invalid Username or Password!'
    return render_template('login.html', err=err, comp=cfg.get('comp_name', 'Login.Me ISP'))

@app.route('/logout')
def logout():
    session.clear(); return redirect(url_for('login'))
@app.route('/')
def dashboard():
    if not session.get('logged_in'): return redirect(url_for('login'))
    daily_tasks(); ft = request.args.get('filter', 'all'); msg = request.args.get('msg', '')
    conn = get_db(); c = conn.cursor()
    def sc(q, p=()): return next(iter(c.execute(q, p).fetchone()))
    today = datetime.now().strftime("%Y-%m-%d"); ym = datetime.now().strftime("%Y-%m")
    q = "SELECT users.*, packages.name as pkg_name, packages.price as pkg_price, areas.city_name, areas.area_name, areas.box_name FROM users LEFT JOIN packages ON users.package_id=packages.id LEFT JOIN areas ON users.area_id=areas.id "
    if ft == 'defaulters': q += " WHERE users.balance > 0 AND users.status!='BadDebt' "
    elif ft == 'advance': q += " WHERE users.balance < 0 "
    elif ft == 'promises': q += " WHERE users.promise_date != '' AND users.balance > 0 "
    elif ft == 'baddebt': q += " WHERE users.status='BadDebt' "
    elif ft == 'expiring': q += f" WHERE users.expiry_date <= '{(datetime.now()+timedelta(days=3)).strftime('%Y-%m-%d')}' AND users.status='Active' "
    m6 = [{"lbl": (datetime.now()-timedelta(days=i*30)).strftime("%b"), "col": sc("SELECT COALESCE(SUM(amount),0) FROM collections WHERE paid_date LIKE ?", (f"{(datetime.now()-timedelta(days=i*30)).strftime('%Y-%m')}%",))} for i in range(5,-1,-1)]
    data = dict(total_users=sc("SELECT COUNT(*) FROM users"), active_users=sc("SELECT COUNT(*) FROM users WHERE status='Active'"), defaulters_count=sc("SELECT COUNT(*) FROM users WHERE balance>0 AND status!='BadDebt'"), advance_count=sc("SELECT COUNT(*) FROM users WHERE balance<0"), promises_count=sc("SELECT COUNT(*) FROM users WHERE promise_date!='' AND balance>0"), bad_count=sc("SELECT COUNT(*) FROM users WHERE status='BadDebt'"), total_balance=sc("SELECT COALESCE(SUM(balance),0) FROM users WHERE balance>0 AND status!='BadDebt'"), total_advance=abs(sc("SELECT COALESCE(SUM(balance),0) FROM users WHERE balance<0")), total_bad=sc("SELECT COALESCE(SUM(balance),0) FROM users WHERE status='BadDebt'"), today_collection=sc("SELECT COALESCE(SUM(amount),0) FROM collections WHERE paid_date=?", (today,)), month_collection=sc("SELECT COALESCE(SUM(amount),0) FROM collections WHERE paid_date LIKE ?", (f"{ym}%",)), month_expense=sc("SELECT COALESCE(SUM(amount),0) FROM expenses WHERE exp_date LIKE ?", (f"{ym}%",)), open_complaints=sc("SELECT COUNT(*) FROM complaints WHERE status='Open'"), users=c.execute(q+" ORDER BY users.id DESC").fetchall(), pkg_stats=c.execute("SELECT packages.name, COUNT(users.id) as cnt FROM packages LEFT JOIN users ON users.package_id=packages.id GROUP BY packages.id").fetchall(), m6_stats=m6, filter_type=ft, msg_alert=msg, cfg=get_settings(), packages=c.execute("SELECT * FROM packages ORDER BY id DESC").fetchall(), areas=c.execute("SELECT * FROM areas ORDER BY id DESC").fetchall(), officers=c.execute("SELECT * FROM officers ORDER BY id DESC").fetchall(), dealers=c.execute("SELECT * FROM dealers ORDER BY id DESC").fetchall(), inventory=c.execute("SELECT * FROM inventory ORDER BY id DESC").fetchall(), pos_sales=c.execute("SELECT * FROM pos_sales ORDER BY id DESC LIMIT 20").fetchall(), collections=c.execute("SELECT collections.*, users.full_name, users.pppoe_user, users.phone, users.balance as rem_bal FROM collections LEFT JOIN users ON collections.user_id=users.id ORDER BY collections.id DESC LIMIT 25").fetchall(), expenses=c.execute("SELECT * FROM expenses ORDER BY id DESC LIMIT 20").fetchall(), complaints=c.execute("SELECT complaints.*, users.full_name, users.phone, users.pppoe_user FROM complaints LEFT JOIN users ON complaints.user_id=users.id ORDER BY complaints.id DESC LIMIT 20").fetchall(), inquiries=c.execute("SELECT * FROM inquiries ORDER BY id DESC LIMIT 20").fetchall(), recharges=c.execute("SELECT * FROM recharges ORDER BY id DESC LIMIT 20").fetchall(), staff=c.execute("SELECT * FROM hrm_staff ORDER BY id DESC").fetchall(), nas_list=c.execute("SELECT * FROM nas_routers ORDER BY id DESC").fetchall(), app_users=c.execute("SELECT * FROM app_users ORDER BY id DESC").fetchall())
    conn.close(); return render_template('index.html', **data)
@app.route('/collect_payment', methods=['POST'])
def collect_payment():
    uid = int(request.form['user_id']); amt = float(request.form.get('amount') or 0); disc = float(request.form.get('discount') or 0)
    off = request.form.get('officer_name','Admin'); today = datetime.now().strftime("%Y-%m-%d"); conn = get_db()
    conn.execute("INSERT INTO collections (user_id, officer_name, amount, discount, method, note, paid_date) VALUES (?, ?, ?, ?, ?, ?, ?)", (uid, off, amt, disc, request.form.get('method','Cash'), request.form.get('note',''), today))
    u = conn.execute("SELECT balance, pppoe_user FROM users WHERE id=?", (uid,)).fetchone(); new_bal = float(u['balance'] or 0) - (amt + disc)
    if new_bal <= 0:
        conn.execute("UPDATE user_bills SET status='Paid', paid_date=? WHERE user_id=? AND status='Unpaid'", (today, uid))
        conn.execute("UPDATE users SET balance=?, status='Active', promise_date='', promise_note='', pending_months='' WHERE id=?", (new_bal, uid))
    else: conn.execute("UPDATE users SET balance=?, status='Active', promise_date='', promise_note='' WHERE id=?", (new_bal, uid))
    conn.commit(); conn.close(); sync_mikrotik(u['pppoe_user'], True)
    return redirect(url_for('dashboard', msg=f"Payment Rs.{int(amt)} Collected!"))

@app.route('/clear_month_bill/<int:bid>')
def clear_month_bill(bid):
    conn = get_db(); b = conn.execute("SELECT * FROM user_bills WHERE id=?", (bid,)).fetchone()
    if b and b['status'] == 'Unpaid':
        td = datetime.now().strftime("%Y-%m-%d"); conn.execute("UPDATE user_bills SET status='Paid', paid_date=? WHERE id=?", (td, bid))
        conn.execute("INSERT INTO collections (user_id, officer_name, amount, discount, method, note, paid_date) VALUES (?, 'Admin', ?, 0, 'Cash', ?, ?)", (b['user_id'], b['amount'], f"Cleared {b['month_label']}", td))
        unp = [r['month_label'] for r in conn.execute("SELECT month_label FROM user_bills WHERE user_id=? AND status='Unpaid'", (b['user_id'],)).fetchall()]
        conn.execute("UPDATE users SET balance=MAX(0, balance - ?), pending_months=? WHERE id=?", (b['amount'], ", ".join(unp), b['user_id']))
    conn.commit(); conn.close(); return redirect(url_for('dashboard', msg='Month Bill Cleared!'))

@app.route('/user_ledger/<int:uid>')
def user_ledger(uid):
    conn = get_db(); u = conn.execute("SELECT full_name, pppoe_user, balance, pending_months, expiry_date FROM users WHERE id=?", (uid,)).fetchone()
    cols = conn.execute("SELECT id, paid_date, amount, discount, method, officer_name FROM collections WHERE user_id=? ORDER BY id DESC", (uid,)).fetchall()
    bills = conn.execute("SELECT * FROM user_bills WHERE user_id=? ORDER BY id DESC LIMIT 12", (uid,)).fetchall(); conn.close()
    return jsonify({"user": dict(u) if u else {}, "collections": [dict(x) for x in cols], "bills": [dict(x) for x in bills]})
@app.route('/print_bill/<int:uid>')
def print_bill(uid):
    conn = get_db(); u = conn.execute("SELECT users.*, packages.name as pkg_name, packages.speed, areas.area_name, areas.box_name FROM users LEFT JOIN packages ON users.package_id=packages.id LEFT JOIN areas ON users.area_id=areas.id WHERE users.id=?", (uid,)).fetchone(); conn.close(); cfg = get_settings()
    if not u: return "Not Found"
    return f'''<!DOCTYPE html><html><body style="font-family:monospace;width:300px;margin:20px auto;border:1px solid #333;padding:15px;"><h3 style="text-align:center;">{cfg.get('comp_name')}</h3><p style="text-align:center;">MONTHLY BILL</p><hr><p>User: <b>{u['full_name']}</b> ({u['pppoe_user']})</p><p>Area: {u['area_name']} ({u['box_name']})</p><p>Pkg: {u['pkg_name']} ({u['speed']})</p><p>Pending: {u['pending_months'] or 'Current'}</p><p>Expiry: {u['expiry_date']}</p><hr><h3>Payable: Rs. {int(u['balance'])}</h3><p style="text-align:center;font-size:11px;">Created by Muzammal.H</p><button onclick="window.print()" style="width:100%;padding:8px;">Print Bill</button></body></html>'''

@app.route('/print_receipt/<int:cid>')
def print_receipt(cid):
    conn = get_db(); c = conn.execute("SELECT collections.*, users.full_name, users.pppoe_user, users.balance as rem_bal FROM collections LEFT JOIN users ON collections.user_id=users.id WHERE collections.id=?", (cid,)).fetchone(); conn.close(); cfg = get_settings()
    if not c: return "Not Found"
    return f'''<!DOCTYPE html><html><body style="font-family:monospace;width:300px;margin:20px auto;border:1px dashed #333;padding:15px;"><h3 style="text-align:center;">{cfg.get('comp_name')}</h3><p style="text-align:center;">RECEIPT #REC-{c['id']}</p><hr><p>Date: {c['paid_date']}</p><p>User: <b>{c['full_name']}</b> ({c['pppoe_user']})</p><p>Paid: <b>Rs. {int(c['amount'])}</b> | Disc: Rs. {int(c['discount'])}</p><p>Method: {c['method']} ({c['officer_name']})</p><p>Balance: <b>Rs. {int(c['rem_bal'])}</b></p><hr><p style="text-align:center;font-size:11px;">Created by Muzammal.H</p><button onclick="window.print()" style="width:100%;padding:8px;">Print Slip</button></body></html>'''

@app.route('/add_user', methods=['POST'])
def add_user():
    pkg_id = request.form['package_id']; conn = get_db(); pkg = conn.execute("SELECT price FROM packages WHERE id=?", (pkg_id,)).fetchone()
    bal = float(pkg['price']) if pkg else 0; ml = datetime.now().strftime("%b %Y"); ym = datetime.now().strftime("%Y-%m")
    cur = conn.execute("INSERT INTO users (full_name, phone, pppoe_user, package_id, area_id, vlan, status, balance, expiry_date, pending_months, created_at) VALUES (?, ?, ?, ?, ?, ?, 'Active', ?, ?, ?, ?)", (request.form['full_name'], request.form['phone'], request.form['pppoe_user'], pkg_id, request.form['area_id'], request.form.get('vlan','2143'), bal, request.form['expiry_date'], ml if bal>0 else '', datetime.now().strftime("%Y-%m-%d")))
    if bal > 0: conn.execute("INSERT INTO user_bills (user_id, month_label, month_ym, amount, status) VALUES (?, ?, ?, ?, 'Unpaid')", (cur.lastrowid, ml, ym, bal))
    conn.commit(); conn.close(); sync_mikrotik(request.form['pppoe_user'], True); return redirect(url_for('dashboard', msg='User Added!'))

@app.route('/edit_user', methods=['POST'])
def edit_user():
    conn = get_db(); conn.execute("UPDATE users SET full_name=?, phone=?, pppoe_user=?, package_id=?, area_id=?, vlan=?, expiry_date=?, balance=?, pending_months=? WHERE id=?", (request.form['full_name'], request.form['phone'], request.form['pppoe_user'], request.form['package_id'], request.form['area_id'], request.form['vlan'], request.form['expiry_date'], request.form['balance'], request.form.get('pending_months',''), request.form['user_id'])); conn.commit(); conn.close(); return redirect(url_for('dashboard', msg='User Updated!'))
@app.route('/delete_user/<int:uid>')
def delete_user(uid): conn = get_db(); conn.execute("DELETE FROM users WHERE id=?", (uid,)); conn.execute("DELETE FROM user_bills WHERE user_id=?", (uid,)); conn.commit(); conn.close(); return redirect(url_for('dashboard', msg='Deleted!'))

@app.route('/toggle_status/<int:uid>')
def toggle_status(uid):
    conn = get_db(); u = conn.execute("SELECT status, pppoe_user FROM users WHERE id=?", (uid,)).fetchone(); nst = 'Inactive' if u['status']=='Active' else 'Active'
    conn.execute("UPDATE users SET status=? WHERE id=?", (nst, uid)); conn.commit(); conn.close(); sync_mikrotik(u['pppoe_user'], nst=='Active'); return redirect(url_for('dashboard', msg=f"Status: {nst}"))

@app.route('/mark_baddebt/<int:uid>')
def mark_baddebt(uid): conn = get_db(); conn.execute("UPDATE users SET status='BadDebt' WHERE id=?", (uid,)); conn.commit(); conn.close(); return redirect(url_for('dashboard', msg='Marked as BadDebt!'))

@app.route('/set_promise', methods=['POST'])
def set_promise(): conn = get_db(); conn.execute("UPDATE users SET promise_date=?, promise_note=? WHERE id=?", (request.form['promise_date'], request.form['promise_note'], request.form['user_id'])); conn.commit(); conn.close(); return redirect(url_for('dashboard', msg='Promise Saved!'))

@app.route('/generate_bills')
def generate_bills(): execute_monthly_billing(datetime.now().strftime("%b %Y")); return redirect(url_for('dashboard', msg='Bills Generated!'))

@app.route('/delete_collection/<int:cid>')
def delete_collection(cid):
    conn = get_db(); r = conn.execute("SELECT user_id, amount, discount FROM collections WHERE id=?", (cid,)).fetchone()
    if r: conn.execute("UPDATE users SET balance=balance+? WHERE id=?", (r['amount']+r['discount'], r['user_id'])); conn.execute("DELETE FROM collections WHERE id=?", (cid,))
    conn.commit(); conn.close(); return redirect(url_for('dashboard'))
@app.route('/add_package', methods=['POST'])
def add_package(): conn = get_db(); conn.execute("INSERT INTO packages (name, speed, price) VALUES (?, ?, ?)", (request.form['name'], request.form['speed'], request.form['price'])); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/delete_package/<int:pid>')
def delete_package(pid): conn = get_db(); conn.execute("DELETE FROM packages WHERE id=?", (pid,)); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/add_area', methods=['POST'])
def add_area(): conn = get_db(); conn.execute("INSERT INTO areas (city_name, area_name, box_name, vlan) VALUES (?, ?, ?, ?)", (request.form['city_name'], request.form['area_name'], request.form['box_name'], request.form.get('vlan','2143'))); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/delete_area/<int:aid>')
def delete_area(aid): conn = get_db(); conn.execute("DELETE FROM areas WHERE id=?", (aid,)); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/add_officer', methods=['POST'])
def add_officer(): conn = get_db(); conn.execute("INSERT INTO officers (name, phone, assigned_area) VALUES (?, ?, ?)", (request.form['name'], request.form['phone'], request.form['assigned_area'])); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/delete_officer/<int:oid>')
def delete_officer(oid): conn = get_db(); conn.execute("DELETE FROM officers WHERE id=?", (oid,)); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/add_dealer', methods=['POST'])
def add_dealer(): conn = get_db(); conn.execute("INSERT INTO dealers (name, phone, city) VALUES (?, ?, ?)", (request.form['name'], request.form['phone'], request.form['city'])); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/collect_dealer', methods=['POST'])
def collect_dealer(): conn = get_db(); conn.execute("UPDATE dealers SET balance=balance-? WHERE id=?", (float(request.form['amount'] or 0), request.form['dealer_id'])); conn.commit(); conn.close(); return redirect(url_for('dashboard', msg='Dealer Payment Saved!'))

@app.route('/delete_dealer/<int:did>')
def delete_dealer(did): conn = get_db(); conn.execute("DELETE FROM dealers WHERE id=?", (did,)); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/add_inventory', methods=['POST'])
def add_inventory(): conn = get_db(); conn.execute("INSERT INTO inventory (item_name, qty, damaged) VALUES (?, ?, ?)", (request.form['item_name'], request.form['qty'], request.form.get('damaged',0))); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/delete_inventory/<int:iid>')
def delete_inventory(iid): conn = get_db(); conn.execute("DELETE FROM inventory WHERE id=?", (iid,)); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/add_pos_sale', methods=['POST'])
def add_pos_sale():
    iid = request.form['item_id']; qty = int(request.form['qty'] or 1); pr = float(request.form['total_price'] or 0); conn = get_db(); r = conn.execute("SELECT item_name FROM inventory WHERE id=?", (iid,)).fetchone()
    conn.execute("UPDATE inventory SET qty=qty-? WHERE id=?", (qty, iid)); conn.execute("INSERT INTO pos_sales (item_id, item_name, customer_name, qty, total_price, sale_date) VALUES (?, ?, ?, ?, ?, ?)", (iid, r['item_name'] if r else 'Item', request.form['customer_name'], qty, pr, datetime.now().strftime("%Y-%m-%d"))); conn.commit(); conn.close(); return redirect(url_for('dashboard', msg='POS Sale Saved!'))

@app.route('/add_expense', methods=['POST'])
def add_expense(): conn = get_db(); conn.execute("INSERT INTO expenses (title, category, amount, exp_date) VALUES (?, ?, ?, ?)", (request.form['title'], request.form['category'], request.form['amount'], datetime.now().strftime("%Y-%m-%d"))); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/delete_expense/<int:eid>')
def delete_expense(eid): conn = get_db(); conn.execute("DELETE FROM expenses WHERE id=?", (eid,)); conn.commit(); conn.close(); return redirect(url_for('dashboard'))
@app.route('/add_complaint', methods=['POST'])
def add_complaint(): conn = get_db(); conn.execute("INSERT INTO complaints (user_id, issue, status, created_at) VALUES (?, ?, 'Open', ?)", (request.form['user_id'], request.form['issue'], datetime.now().strftime("%Y-%m-%d %H:%M"))); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/resolve_complaint/<int:cid>')
def resolve_complaint(cid): conn = get_db(); conn.execute("UPDATE complaints SET status='Resolved' WHERE id=?", (cid,)); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/add_inquiry', methods=['POST'])
def add_inquiry(): conn = get_db(); conn.execute("INSERT INTO inquiries (name, phone, address, pkg_note, created_at) VALUES (?, ?, ?, ?, ?)", (request.form['name'], request.form['phone'], request.form['address'], request.form['pkg_note'], datetime.now().strftime("%Y-%m-%d"))); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/delete_inquiry/<int:iid>')
def delete_inquiry(iid): conn = get_db(); conn.execute("DELETE FROM inquiries WHERE id=?", (iid,)); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/add_recharge', methods=['POST'])
def add_recharge(): conn = get_db(); conn.execute("INSERT INTO recharges (provider, plan_name, amount, exp_date, created_at) VALUES (?, ?, ?, ?, ?)", (request.form['provider'], request.form['plan_name'], request.form['amount'], request.form['exp_date'], datetime.now().strftime("%Y-%m-%d"))); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/add_staff', methods=['POST'])
def add_staff(): conn = get_db(); conn.execute("INSERT INTO hrm_staff (name, role, base_salary) VALUES (?, ?, ?)", (request.form['name'], request.form['role'], request.form.get('base_salary',0))); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/pay_salary/<int:sid>')
def pay_salary(sid):
    conn = get_db(); r = conn.execute("SELECT * FROM hrm_staff WHERE id=?", (sid,)).fetchone()
    if r: td = datetime.now().strftime("%Y-%m-%d"); conn.execute("UPDATE hrm_staff SET last_paid=? WHERE id=?", (td, sid)); conn.execute("INSERT INTO expenses (title, category, amount, exp_date) VALUES (?, 'Salary', ?, ?)", (f"Salary: {r['name']}", r['base_salary'] or 0, td))
    conn.commit(); conn.close(); return redirect(url_for('dashboard', msg='Salary Paid!'))

@app.route('/add_nas', methods=['POST'])
def add_nas(): conn = get_db(); conn.execute("INSERT INTO nas_routers (nas_name, ip_addr, nas_type, secret) VALUES (?, ?, ?, ?)", (request.form['nas_name'], request.form['ip_addr'], request.form['nas_type'], request.form['secret'])); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/add_app_user', methods=['POST'])
def add_app_user(): conn = get_db(); conn.execute("INSERT OR REPLACE INTO app_users (username, password, role) VALUES (?, ?, ?)", (request.form['username'], request.form['password'], request.form['role'])); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/delete_app_user/<int:auid>')
def delete_app_user(auid): conn = get_db(); conn.execute("DELETE FROM app_users WHERE id=?", (auid,)); conn.commit(); conn.close(); return redirect(url_for('dashboard'))

@app.route('/save_company', methods=['POST'])
def save_company():
    conn = get_db(); [conn.execute("INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)", (k, request.form.get(k,''))) for k in ['comp_name','comp_phone','comp_addr']]; conn.commit(); conn.close(); return redirect(url_for('dashboard', msg='Company Saved!'))

@app.route('/save_settings', methods=['POST'])
def save_settings():
    conn = get_db(); [conn.execute("INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)", (k, request.form.get(k,''))) for k in ['mt_ip','mt_user','mt_pass','mt_enabled','auto_bill_1st','admin_user','admin_pass']]; conn.commit(); conn.close(); return redirect(url_for('dashboard', msg='Settings Saved!'))

@app.route('/month_defaulters')
def month_defaulters():
    m = request.args.get('m', datetime.now().strftime("%b %Y")); conn = get_db(); rows = conn.execute("SELECT user_bills.*, users.full_name, users.pppoe_user FROM user_bills JOIN users ON user_bills.user_id=users.id WHERE user_bills.month_label=? AND user_bills.status='Unpaid'", (m,)).fetchall(); conn.close(); return jsonify([dict(r) for r in rows])

@app.route('/export_csv')
def export_csv():
    conn = get_db(); rows = conn.execute("SELECT users.id, users.full_name, users.phone, users.pppoe_user, packages.name, areas.city_name, areas.area_name, areas.box_name, users.status, users.balance, users.pending_months, users.expiry_date FROM users LEFT JOIN packages ON users.package_id=packages.id LEFT JOIN areas ON users.area_id=areas.id").fetchall(); conn.close()
    si = io.StringIO(); cw = csv.writer(si); cw.writerow(['ID','Name','Phone','PPPoE','Package','City','Area','Box','Status','Balance','Pending Months','Expiry'])
    for r in rows: cw.writerow(list(r))
    return Response(si.getvalue(), mimetype="text/csv", headers={"Content-Disposition": "attachment;filename=LoginMe_Export.csv"})

@app.route('/sample_csv')
def sample_csv():
    si = io.StringIO(); cw = csv.writer(si); cw.writerow(['Name','Phone','PPPoE','Balance','Expiry']); cw.writerow(['Ali Khan','03001234567','alikhan01','1500','2026-12-30']); return Response(si.getvalue(), mimetype="text/csv", headers={"Content-Disposition": "attachment;filename=Sample_Import.csv"})

@app.route('/import_csv', methods=['POST'])
def import_csv():
    f = request.files.get('csv_file')
    if not f: return redirect(url_for('dashboard', msg='Select CSV!'))
    conn = get_db(); pkg = conn.execute("SELECT id FROM packages LIMIT 1").fetchone(); area = conn.execute("SELECT id FROM areas LIMIT 1").fetchone()
    pid = pkg['id'] if pkg else None; aid = area['id'] if area else None; cnt = 0
    for row in csv.DictReader(io.StringIO(f.stream.read().decode("utf-8", errors="ignore"))):
        nm = (row.get('Name') or '').strip(); pp = (row.get('PPPoE') or nm).strip()
        if nm and pp:
            try: conn.execute("INSERT INTO users (full_name, phone, pppoe_user, package_id, area_id, status, balance, expiry_date, created_at) VALUES (?, ?, ?, ?, ?, 'Active', ?, ?, ?)", (nm, (row.get('Phone') or '03000000000').strip(), pp, pid, aid, float(row.get('Balance') or 0), (row.get('Expiry') or '2026-12-30').strip(), datetime.now().strftime("%Y-%m-%d"))); cnt += 1
            except: pass
    conn.commit(); conn.close(); return redirect(url_for('dashboard', msg=f"Imported {cnt} Users!"))

@app.route('/download_db')
def download_db(): return send_file(DB_NAME, as_attachment=True, download_name="LoginMe_Backup.db")

@app.route('/wa_qr_status')
def wa_qr_status():
    try: return jsonify(requests.get("http://127.0.0", timeout=0.3).json())
    except: return jsonify({"status": "Offline", "qr": ""})

@app.route('/send_wa_api', methods=['POST'])
def send_wa_api():
    d = request.json; p = ''.join(filter(str.isdigit, d.get('phone',''))); p = '92'+p.lstrip('0') if p.startswith('0') else p
    try:
        if requests.post("http://127.0.0", json={"phone": p, "message": d.get('message','')}, timeout=5).status_code == 200: return jsonify({"status": "success", "info": f"Sent to +{p}!"})
        return jsonify({"status": "error", "info": "WhatsApp Not Linked!"})
    except: return jsonify({"status": "error", "info": "Start WhatsApp Bridge"})

@app.route('/bulk_wa_defaulters', methods=['POST'])
def bulk_wa_defaulters():
    conn = get_db(); defs = conn.execute("SELECT full_name, phone, pppoe_user, balance FROM users WHERE balance>0 AND status!='BadDebt'").fetchall(); conn.close(); sent = 0
    for d in defs:
        p = ''.join(filter(str.isdigit, d['phone'])); p = '92'+p.lstrip('0') if p.startswith('0') else p
        try:
            if requests.post("http://127.0.0", json={"phone": p, "message": f"*Login.Me ISP*\nAssalam-o-Alaikum *{d['full_name']}*, Pending Bill: *Rs. {int(d['balance'])}*."}, timeout=2).status_code == 200: sent += 1
        except: pass
    return jsonify({"status": "success", "info": f"Sent to {sent}/{len(defs)} Users!"})

@app.route('/mikrotik_online')
def mikrotik_online():
    cfg = get_settings()
    if cfg.get('mt_enabled') != '1': return jsonify({"status": "error", "info": "MikroTik Sync is OFF!"})
    try:
        import routeros_api
        connection = routeros_api.RouterOsApiPool(cfg['mt_ip'], username=cfg['mt_user'], password=cfg['mt_pass'], plaintext_login=True)
        api = connection.get_api(); active = api.get_resource('/ppp/active').get(); connection.disconnect(); return jsonify({"status": "success", "count": len(active)})
    except Exception as e: return jsonify({"status": "error", "info": str(e)})

@app.route('/check', methods=['GET', 'POST'])
def check_bill():
    user = None; q = request.form.get('q', '').strip()
    if q: conn = get_db(); user = conn.execute("SELECT users.*, packages.name as pkg_name FROM users LEFT JOIN packages ON users.package_id=packages.id WHERE users.pppoe_user=? OR users.phone=?", (q, q)).fetchone(); conn.close()
    return render_template('check.html', user=user, q=q)


@app.route('/api/sync_offline', methods=['POST'])
def sync_offline():
    items = request.json.get('items', [])
    conn = get_db(); synced = 0
    for it in items:
        uid = int(it['user_id']); amt = float(it['amount'])
        off = it.get('officer', 'Field Officer')
        td = it.get('date') or datetime.now().strftime('%Y-%m-%d')
        conn.execute("INSERT INTO collections (user_id, officer_name, amount, discount, method, note, paid_date) VALUES (?, ?, ?, 0, 'Cash', 'Offline Sync', ?)", (uid, off, amt, td))
        conn.execute("UPDATE users SET balance=balance-?, status='Active', pending_months=CASE WHEN balance-?<=0 THEN '' ELSE pending_months END WHERE id=?", (amt, amt, uid))
        synced += 1
    conn.commit(); conn.close()
    return jsonify({'synced': synced})


@app.route('/officer_cash')
def officer_cash():
    td = datetime.now().strftime('%Y-%m-%d')
    conn = get_db()
    rows = conn.execute("SELECT officer_name, COUNT(*) as cnt, COALESCE(SUM(amount),0) as tot FROM collections WHERE paid_date=? GROUP BY officer_name", (td,)).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

if __name__ == '__main__':
    init_db(); app.run(host='0.0.0.0', port=5000, debug=False)


