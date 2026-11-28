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

