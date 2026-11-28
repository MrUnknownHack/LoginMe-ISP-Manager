const { default: makeWASocket, useMultiFileAuthState, DisconnectReason } = require('@whiskeysockets/baileys');
const qrcode = require('qrcode');
const express = require('express');
const app = express();
app.use(express.json());

let sock, qrImg = '', status = 'Starting';

async function connectWA() {
    const { state, saveCreds } = await useMultiFileAuthState('./wa_auth');
    sock = makeWASocket({ auth: state, printQRInTerminal: false });
    sock.ev.on('creds.update', saveCreds);
    sock.ev.on('connection.update', async ({ connection, lastDisconnect, qr }) => {
        if (qr) { qrImg = await qrcode.toDataURL(qr); status = 'QR_Ready'; }
        if (connection === 'open') { status = 'Connected'; qrImg = ''; console.log('Login.Me WhatsApp Linked!'); }
        if (connection === 'close') {
            status = 'Disconnected';
            if (lastDisconnect?.error?.output?.statusCode !== DisconnectReason.loggedOut) connectWA();
        }
    });
}
app.get('/status', (req, res) => res.json({ status, qr: qrImg }));
app.post('/logout', async (req, res) => { try { await sock.logout(); } catch {} status = 'Disconnected'; res.json({ ok: true }); });
app.post('/send', async (req, res) => {
    if (status !== 'Connected') return res.status(400).json({ error: 'Not Connected' });
    await sock.sendMessage(req.body.phone + '@s.whatsapp.net', { text: req.body.message });
    res.json({ ok: true });
});
connectWA();
app.listen(3000, () => console.log('WA Server Ready on 3000'));
