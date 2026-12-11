# -*- coding: utf-8 -*-
import os
import json
import urllib.request
from datetime import datetime
from flask import Flask, render_template, request, jsonify, redirect, url_for, send_file, send_from_directory, Response, abort

app = Flask(__name__)
app.config['SECRET_KEY'] = 'muhammadyusuf-portfolio-secret-2026'

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MESSAGES_FILE = os.path.join(BASE_DIR, 'messages.json')

PORTFOLIO_DATA = {
    'name': 'Mahmudov Muhammadyusuf',
    'full_name': "Mahmudov Muhammadyusuf O'tkirjon o'g'li",
    'role': "B2B Sotuv Menejeri | Savdo Tizimlashtirish | Investitsion Konsultant",
    'hero_badges': [
        'B2B Sales Manager',
        'B2B Sotuv Menejeri',
        'Investitsion Konsultant',
        'Prompt Engineer & AI Integrator'
    ],
    'bio_lead': "B2B savdo bo'limlarini tartibga solish, AmoCRM orqali voronkani shaffof qilish va jamoalarni boshqaruvchi B2B Sotuv Menejeri.",
    'bio_details': [
        "24 yoshda, Toshkent shahrida istiqomat qilaman. B2B va B2C sohasida yuqori chekli bitimlarni muvaffaqiyatli yopish va savdo jamoalarini boshqarish bo'yicha 1.5 yildan ortiq samarali tajribaga egaman.",
        "Nurinvest kompaniyasida 30 dan ortiq investorlar bilan ishlab, kompaniyaga $250,000+ miqdorida investitsiya kirimini ta'minlaganman. HighWay (chet elga o'qishga jo'natish konsaltingi) kompaniyasida sotuv bo'limini 0 dan butunlay o'zim tizimlashtirib, sotuvchilarni o'qitish va ilg'or sotuv texnikalari bo'yicha to'liq strategiyalar ishlab chiqqanman — natijada oyiga 40 ta xalqaro shartnoma va $40,000+ oylik aylanmaga erishilgan.",
        "Zamonaviy texnologiyalar bilan doimiy hamnafas holda Najot Ta'limda Prompt Engineering (Sun'iy Intellekt) yo'nalishini tamomlaganman. Savdo skriptlari, voronkalar va mijozlar tahlilida ilg'or AI vositalaridan foydalanaman."
    ],
        'stats': [
        {'value': 250, 'suffix': 'K$+', 'label': 'Jalb qilingan investitsiya', 'icon': 'fa-sack-dollar', 'desc': 'Nurinvest loyihasida'},
        {'value': 30, 'suffix': ' ta', 'label': 'Yirik investorlar', 'icon': 'fa-handshake', 'desc': "O'rtacha chek: $10,000"},
        {'value': 40, 'suffix': ' /oy', 'label': 'Xalqaro shartnomalar', 'icon': 'fa-trophy', 'desc': 'HighWay savdo natijasi'},
        {'value': 40, 'suffix': 'K$+', 'label': 'Oylik savdo aylanmasi', 'icon': 'fa-chart-line', 'desc': "HighWay oylik ko'rsatkichi"}
    ],
    'contact': {
        'phone': '+998 (50) 053-48-12',
        'phone_display': '50-053-48-12',
        'phone_clean': '+998500534812',
        'telegram': '@muhammadyucufmm',
        'telegram_url': 'https://t.me/muhammadyucufmm',
        'instagram': '@yucufmahmudov',
        'instagram_url': 'https://www.instagram.com/yucufmahmudov/',
        'email': 'muhammadyucufmahmudov@gmail.com',
        'location': "Toshkent shahri, O'zbekiston",
        'age': '24 yosh (2002-yil 6-iyun)',
        'citizenship': "O'zbekiston",
        'employment': "To'liq bandlik, joyida ishlash va xizmat safarlariga tayyor"
    },
    'experiences': [
        
        {
            'company': 'HighWay',
            'company_link': "Chet elda ta'lim konsaltingi (Study Abroad)",
            'location': 'Toshkent',
            'role': "B2B Sotuv Menejeri | Savdo Tizimlashtirish | Investitsion Konsultant",
            'period': '2026-yil mart — 2026-yil iyul',
            'duration': '5 oy',
            'badge': 'Yetakchi Keys',
            'badge_class': 'bg-blue-500/20 text-blue-400 border-blue-500/30',
            'points': [
                "Chet elga o'qishga jo'natish konsalting kompaniyasida sotuv bo'limini 0 dan butunlay o'zim tizimlashtirganman.",
                "Sotuvchilarni noldan o'qitish, ilg'or savdo psixologiyasi va muzokara texnikalari ustida ishlash bo'yicha to'liq strategiyalar ishlab chiqqanman.",
                "Ushbu tizimli strategiya samarasi bilan oyiga 40 ta muvaffaqiyatli xalqaro shartnomalar tuzilishiga erishilgan.",
                "O'rtacha chek: $1,000+ | Oylik savdo aylanmasi barqaror $40,000+ ga yetkazilgan.",
                "AmoCRM orqali lidlar oqimi, savdo voronkasi bosqichlari va menejerlar KPI ko'rsatkichlari to'liq nazoratga olingan."
            ]
        },
        {
            'company': 'Nurinvest',
            'company_link': 'Nurinvest | Investment Consultant',
            'location': 'Toshkent',
            'role': "B2B Sotuv Menejeri | Savdo Tizimlashtirish | Investitsion Konsultant",
            'period': '2025-yil fevral — 2025-yil dekabr',
            'duration': '10 oy',
            'badge': 'Investitsiya Yutug\'i',
            'badge_class': 'bg-purple-500/20 text-purple-400 border-purple-500/30',
            'points': [
                "Mijozlarga investitsiya produkti bo'yicha professional maslahatlar berish va muzokaralar olib borish.",
                "Yangi investorlarni jalb qilish va uzoq muddatli hamkorlikni shakllantirish.",
                "O'rtacha oyiga 5 ta investor olib kirilgan, har bir chek o'rtacha $10,000 ni tashkil qilgan.",
                "Umumiy hisobda 30+ ta investor jalb qilinib, kompaniyaga jami $250,000+ miqdorida investitsiya kirimi ta'minlangan.",
                "Mijoz ehtiyojini aniqlash, ishonchli kommunikatsiya o'rnatish va kelishuvlarni yopish bo'yicha katta tajriba."
            ]
        }
    ],
    'skills_categories': [
        {
            'title': 'Sotuv va Tizimlashtirish',
            'icon': 'fa-bullseye',
            'gradient': 'from-blue-500 to-indigo-600',
            'skills': [
                {'name': 'amoCRM & CRM Avtomatlashtirish', 'level': 96, 'icon': 'fa-server'},
                {'name': 'SPIN Savdo Texnikasi', 'level': 94, 'icon': 'fa-comments-dollar'},
                {'name': 'Savdo Voronkasi (Sales Funnel)', 'level': 95, 'icon': 'fa-filter'},
                {'name': 'B2B va B2C Muzokaralar', 'level': 95, 'icon': 'fa-handshake'},
                {'name': 'KPI & Jamoani Boshqarish', 'level': 92, 'icon': 'fa-users-gear'},
                {'name': 'Yuqori Chekli Bitimlarni Yopish', 'level': 96, 'icon': 'fa-award'}
            ]
        },
        {
            'title': 'AI & Texnologik Ko\'nikmalar',
            'icon': 'fa-microchip',
            'gradient': 'from-purple-500 to-pink-600',
            'skills': [
                {'name': 'Prompt Engineering (Sun\'iy Intellekt)', 'level': 92, 'icon': 'fa-brain'},
                {'name': 'ChatGPT / AI Savdo Asistentlari', 'level': 94, 'icon': 'fa-robot'},
                {'name': 'Google Sheets & Chuqur Analitika', 'level': 90, 'icon': 'fa-table'},
                {'name': 'Internet-Marketing & Lead Generation', 'level': 85, 'icon': 'fa-bullhorn'},
                {'name': 'MS Word & Ish Hujjatlari', 'level': 90, 'icon': 'fa-file-lines'},
                {'name': 'Ishbilarmonlik Muloqoti & Etika', 'level': 96, 'icon': 'fa-briefcase'}
            ]
        }
    ],
    'courses': [
        {
            'year': '2026',
            'title': 'Prompt Engineering va Sun\'iy Intellekt',
            'organization': "NAJOT TA'LIM MARKAZI",
            'mentor': 'Samandar Sultonov',
            'icon': 'fa-brain',
            'badge': 'Sun\'iy Intellekt',
            'badge_color': 'purple',
            'desc': "Zamonaviy LLM modellari, promptlar muhandisligi, AI vositalarini biznes va savdo jarayonlariga integratsiya qilish."
        },
        {
            'year': '2025',
            'title': 'Sotuv Texnikalari va Psixologiyasi',
            'organization': 'M-Factor',
            'mentor': 'Islombek Ibragimov',
            'icon': 'fa-chart-pie',
            'badge': 'Sotuv Mahorati',
            'badge_color': 'blue',
            'desc': "SPIN savdo texnikasi, e'tirozlar bilan ishlash, mijoz psixologiyasi va yuqori chekli bitimlarni yopish strategiyalari."
        },
        {
            'year': '2025',
            'title': 'Sotuvni Tizimlashtirish',
            'organization': 'Biznes Maslahat',
            'mentor': 'Ibrohim Gulyamov',
            'icon': 'fa-network-wired',
            'badge': 'Tizimlashtirish',
            'badge_color': 'emerald',
            'desc': "Kompaniyada barqaror savdo voronkasini yo'lga qo'yish, KPI tizimini qurish va sotuv bo'limi avtomatizatsiyasi."
        }
    ],
    'education': {
        'degree': 'Bakalavr',
        'year': '2020 — 2024',
        'institution': 'Guliston Davlat Universiteti',
        'faculty': 'Jismoniy Madaniyat, Sport'
    },
    'languages': [
        {'name': "O'zbek tili", 'level': 'Ona tili (Mukammal)', 'percent': 100, 'badge': 'Native'},
        {'name': 'Rus tili', 'level': 'B1 — Erkin muloqot va muzokaralar', 'percent': 75, 'badge': 'Professional'}
    ],
        'cases': [
        {
            'title': 'Nurinvest: $250,000+ Investitsiya Kirimi',
            'company': 'Nurinvest',
            'category': 'Investitsiya',
            'tag': 'B2B Investment',
            'metric': '$250K+',
            'metric_label': 'Jalb qilingan investitsiya',
            'desc': "30 nafar yirik investor bilan tizimli muzokaralar olib borildi. Kompaniyaga jami $250,000+ miqdorida to'g'ridan-to'g'ri investitsiya kirimi ta'minlandi.",
            'tags': ['Investitsiya', 'B2B Muzokaralar', '30 ta Investor', 'Konsalting']
        },
        {
            'title': 'HighWay: 0 dan Tizim va Oyiga 40 ta Shartnoma',
            'company': 'HighWay',
            'category': 'Tizimlashtirish',
            'tag': "Chet Elda Ta'lim (Study Abroad)",
            'metric': '40 / oy',
            'metric_label': 'Xalqaro shartnomalar',
            'desc': "HighWay chet elga o'qishga jo'natish konsaltingida sotuv bo'limi 0 dan to'liq tizimlashtirildi. Oyiga barqaror 40 ta xalqaro shartnoma va $40,000+ oylik savdo aylanmasiga erishildi.",
            'tags': ['0 dan Tizimlashtirish', "Sotuvchilarni O'qitish", '40 Shartnoma/oy', 'AmoCRM & Skriptlar']
        }
    ]
}

def load_messages():
    if os.path.exists(MESSAGES_FILE):
        try:
            with open(MESSAGES_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return []
    return []

def save_message(msg):
    messages = load_messages()
    messages.insert(0, msg)
    with open(MESSAGES_FILE, 'w', encoding='utf-8') as f:
        json.dump(messages, f, ensure_ascii=False, indent=2)

from flask import Flask, render_template, request, jsonify, redirect, url_for, send_file, Response

@app.route('/')
def index():
    return render_template('index.html', data=PORTFOLIO_DATA)

@app.route('/index.html')
def index_html():
    return redirect('/', code=301)

@app.route('/cv')
@app.route('/cv.html')
def cv():
    return send_from_directory(BASE_DIR, 'cv.html')

@app.route('/keys/<path:filename>')
def serve_keys(filename):
    if not filename.endswith('.html'):
        filename = f"{filename}.html"
    keys_dir = os.path.join(BASE_DIR, 'keys')
    return send_from_directory(keys_dir, filename)

@app.route('/robots.txt')
def robots():
    return send_from_directory(BASE_DIR, 'robots.txt', mimetype='text/plain')

@app.route('/sitemap.xml')
def sitemap():
    return send_from_directory(BASE_DIR, 'sitemap.xml', mimetype='application/xml')

def send_to_telegram(msg):
    """Murojaatni Telegram botga yuboradi. Vercel'da TELEGRAM_BOT_TOKEN va
    TELEGRAM_CHAT_ID muhit o'zgaruvchilari bo'lishi kerak. Muvaffaqiyatli bo'lsa True."""
    token = os.environ.get('TELEGRAM_BOT_TOKEN', '').strip()
    chat_id = os.environ.get('TELEGRAM_CHAT_ID', '').strip()
    if not token or not chat_id:
        return False
    text = (
        "🟢 Saytdan yangi murojaat\n\n"
        f"Ism: {msg['name']}\n"
        f"Aloqa: {msg['contact']}\n"
        f"Yo'nalish: {msg['service'] or '—'}\n"
        f"Vaqt: {msg['timestamp']}\n\n"
        f"{msg['message']}"
    )
    payload = json.dumps({'chat_id': chat_id, 'text': text, 'disable_web_page_preview': True}).encode('utf-8')
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/sendMessage",
        data=payload, headers={'Content-Type': 'application/json'}, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            return json.loads(resp.read().decode('utf-8')).get('ok', False)
    except Exception:
        return False


@app.route('/api/contact', methods=['POST'])
def contact():
    data = (request.get_json(silent=True) if request.is_json else request.form.to_dict()) or {}
    # Spam tuzog'i: odam bu maydonni ko'rmaydi, bot to'ldiradi
    if str(data.get('website', '')).strip():
        return jsonify({'success': True})

    name = str(data.get('name', '')).strip()[:100]
    contact_val = str(data.get('contact', '')).strip()[:100]
    service = str(data.get('service', '')).strip()[:100]
    message = str(data.get('message', '')).strip()[:2000]

    if not name or not contact_val:
        return jsonify({
            'success': False,
            'message': "Iltimos, ismingiz va telefon/telegram ma'lumotini kiriting."
        }), 400

    new_msg = {
        'id': datetime.now().strftime('%Y%m%d%H%M%S'),
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'name': name,
        'contact': contact_val,
        'service': service,
        'message': message
    }

    delivered = send_to_telegram(new_msg)
    if not delivered:
        # Lokal ishga tushirilganda faylga yoziladi; Vercel'da yozib bo'lmaydi
        try:
            save_message(new_msg)
            delivered = True
        except Exception:
            delivered = False

    if not delivered:
        # Frontend bu holatda Telegram'ni tayyor matn bilan ochadi
        return jsonify({'success': False}), 503

    return jsonify({
        'success': True,
        'message': f"Tashakkur, {name}! Xabaringiz qabul qilindi."
    })

NOT_FOUND_HTML = """<!DOCTYPE html><html lang="uz"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>Sahifa topilmadi — Mahmudov Muhammadyusuf</title><link rel="icon" type="image/svg+xml" href="/static/images/favicon.svg"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Onest:wght@400;600;800&display=swap"><style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#F5F1EA;color:#1B1F1D;font-family:Onest,system-ui,sans-serif;text-align:center;padding:24px}b{display:block;font-size:96px;line-height:1;color:#0F5D4A;font-weight:800}p{color:#5d6662;margin:14px 0 26px}a{display:inline-block;background:#0F5D4A;color:#fff;text-decoration:none;padding:13px 24px;border-radius:999px;font-weight:600}</style></head><body><main><b>404</b><h1>Sahifa topilmadi</h1><p>Bu manzilda sahifa yoʻq. Страница не найдена. Page not found.</p><a href="/">Bosh sahifaga</a></main></body></html>"""

@app.errorhandler(404)
def not_found(e):
    return NOT_FOUND_HTML, 404

@app.after_request
def add_headers(resp):
    resp.headers.setdefault('X-Content-Type-Options', 'nosniff')
    resp.headers.setdefault('Referrer-Policy', 'strict-origin-when-cross-origin')
    resp.headers.setdefault('X-Frame-Options', 'SAMEORIGIN')
    if request.path.startswith('/static/'):
        if request.path.startswith('/static/images/'):
            resp.headers['Cache-Control'] = 'public, max-age=604800'
        else:
            resp.headers['Cache-Control'] = 'public, max-age=3600'
    return resp

@app.route('/messages')
def view_messages():
    # Murojaatlar (ism, telefon) ochiq sahifada ko'rinmasligi kerak
    abort(404)

if __name__ == '__main__':
    print("Muhammadyusuf Mahmudov Portfolio Server ishga tushmoqda...")
    print("Sayt manzili: http://127.0.0.1:5500")
    app.run(host='0.0.0.0', port=5500, debug=True)
