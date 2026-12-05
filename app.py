import os, threading, time, urllib.request
from datetime import datetime, timezone
from flask import Flask, request, jsonify

app = Flask(__name__)

BOT_TOKEN      = os.environ.get("BOT_TOKEN")
CHAT_ID        = "-1001226098245"
DEVOTION_THREAD = 6736
PRAYER_THREAD  = 6761

# ── 13 Declarations ─────────────────────────────────────────────────────────
DECLARATIONS = [
    {
        "title": "I Am the Righteousness of God",
        "body": "God did not just forgive you. He made you righteous. You are not trying to become right with God; you already are, in Christ. Walk today as one who has been declared not guilty, made holy, and seated in heavenly places.",
        "ref": "2 Corinthians 5:21",
    },
    {
        "title": "The Kingdom of God Is Within Me",
        "body": "You do not need to search far for the Kingdom. It rose inside you the moment Christ took residence in your heart. Walk today as a carrier of Heaven's culture, peace, and power.",
        "ref": "Luke 17:21",
    },
    {
        "title": "I Am Healed by His Stripes",
        "body": "Before you ever asked, healing was purchased. Every stripe Jesus took was a word spoken over your body: be whole. Receive that word today and refuse the voice of sickness.",
        "ref": "Isaiah 53:5 / 1 Peter 2:24",
    },
    {
        "title": "I Have the Mind of Christ",
        "body": "You are not confined to your own understanding. The very mind that created the universe has been given to you. Think today from that place. Let clarity, wisdom and revelation be your portion.",
        "ref": "1 Corinthians 2:16",
    },
    {
        "title": "Greater Is He That Is in Me",
        "body": "Whatever you face today is smaller than what lives inside you. The Spirit of the Living God is not in you to watch; He is in you to overcome. You are not outnumbered.",
        "ref": "1 John 4:4",
    },
    {
        "title": "I Am an Ambassador of Heaven",
        "body": "You were not sent here to fit in. You were sent here to represent another Kingdom. Every room you enter, every conversation you have, is an opportunity to carry the culture of Heaven into the earth.",
        "ref": "2 Corinthians 5:20",
    },
    {
        "title": "My God Supplies All My Needs",
        "body": "God is not stingy with His children. He sees every gap, every lack, every concern, and He has already moved. Trust Him not because things look fine but because He is faithful even when they do not.",
        "ref": "Philippians 4:19",
    },
    {
        "title": "I Am More Than a Conqueror",
        "body": "Paul did not say you will conquer. He said you are more than a conqueror. The victory is not ahead of you; it is already beneath your feet. Walk in that authority today.",
        "ref": "Romans 8:37",
    },
    {
        "title": "No Weapon Formed Against Me Shall Prosper",
        "body": "Weapons will form. That is not the promise. The promise is that none of them will prosper. Every plan the enemy has against you runs into a God who has already declared the verdict: not today.",
        "ref": "Isaiah 54:17",
    },
    {
        "title": "I Walk in Divine Favour",
        "body": "Favour is not luck. It is the hand of God turning things in your direction before you even arrive. Go into today expecting doors to open, hearts to soften, and opportunities to appear.",
        "ref": "Psalm 5:12",
    },
    {
        "title": "I Am Filled with the Holy Spirit",
        "body": "The same Spirit that raised Christ from the dead is living inside you. Not visiting. Living. That means resurrection power, wisdom, and comfort are always accessible. You are never running on empty.",
        "ref": "Romans 8:11",
    },
    {
        "title": "I Bear Much Fruit",
        "body": "You were chosen and appointed to bear fruit that remains. Not seasonal fruit. Not occasional fruit. Lasting fruit. Everything you put your hands to in obedience to God is designed to produce a harvest.",
        "ref": "John 15:16",
    },
    {
        "title": "Christ in Me, the Hope of Glory",
        "body": "The mystery that baffled generations has been revealed to you: Christ in you is the hope of glory. You are not hoping from a distance. Glory is already resident within you, waiting to be expressed.",
        "ref": "Colossians 1:27",
    },
]

# ── 15 Prayers (3 categories × 5 each) ──────────────────────────────────────
PRAYERS = {
    "church": [
        {
            "title": "That the Church Would Walk in Unity",
            "body": "Father, make Your Church one as You and Jesus are one. Remove every spirit of division, competition, and offence. Let believers across denominations recognise one another as family and work together for the advancement of Your Kingdom.",
            "ref": "John 17:21",
        },
        {
            "title": "That the Church Would Be a House of Prayer",
            "body": "Lord, restore the culture of prayer to Your Church. Let altars be established, let intercession rise, and let no local assembly be content with business as usual. Make prayer the first instinct of every congregation.",
            "ref": "Isaiah 56:7",
        },
        {
            "title": "That the Church Would Walk in Purity",
            "body": "Holy Spirit, sanctify Your Church. Root out compromise, remove what does not belong, and present the Bride of Christ blameless and without wrinkle. Let holiness be desired, not just demanded.",
            "ref": "Ephesians 5:27",
        },
        {
            "title": "That the Church Would Disciple the Nations",
            "body": "Father, awaken the Church to her mandate. Let every believer see themselves as a disciple-maker. Let the Great Commission move from pulpit sermon to daily practice in homes, offices, and communities across the earth.",
            "ref": "Matthew 28:19",
        },
        {
            "title": "That the Church Would Demonstrate Kingdom Power",
            "body": "Lord, let signs and wonders follow Your Church as they did in Acts. Let the sick be healed, the bound go free, and the lost encounter the living God through believers who dare to believe what they preach.",
            "ref": "Mark 16:17-18",
        },
    ],
    "ministers": [
        {
            "title": "For Pastors and Shepherds",
            "body": "Father, strengthen every pastor carrying the weight of a congregation. Give them wisdom for the complicated, compassion for the broken, and courage to preach truth when it is unpopular. Let them not burn out before they see the harvest.",
            "ref": "1 Peter 5:2-3",
        },
        {
            "title": "For Evangelists and Missionaries",
            "body": "Lord, go before every evangelist and missionary in the field. Open doors no man can shut, give them boldness in the face of hostility, and let the Gospel travel faster than opposition. Let every seed planted take root.",
            "ref": "Romans 10:15",
        },
        {
            "title": "For Prophets and Teachers",
            "body": "Holy Spirit, guard the mouths of Your prophets and teachers. Let what they speak be what You are saying, not what the crowd wants to hear. Protect them from pride and from fear, and keep their hearts close to Yours.",
            "ref": "2 Timothy 4:2",
        },
        {
            "title": "For the Next Generation of Ministers",
            "body": "Father, raise up the ministers the earth is waiting for. Find them in universities, in villages, in the unlikeliest places and call them out. Let no potential be buried because no one invested in it.",
            "ref": "Isaiah 6:8",
        },
        {
            "title": "For Ministers Facing Opposition",
            "body": "Lord, stand with every minister facing persecution, false accusation, or spiritual attack. Let no assignment of the enemy succeed. Vindicate Your servants in Your time and let their faithfulness outlast every opposition.",
            "ref": "2 Timothy 3:12",
        },
    ],
    "believers": [
        {
            "title": "That Believers Would Know Their Identity",
            "body": "Father, let every believer have a settled revelation of who they are in Christ. Remove every orphan mentality, every sense of unworthiness, every lie that says they do not belong. Let sons and daughters arise who know their Father.",
            "ref": "Romans 8:14-16",
        },
        {
            "title": "That Believers Would Stand Firm in Trials",
            "body": "Lord, strengthen every believer walking through a difficult season. Let them not interpret hardship as abandonment. Give them the grace to hold on until the morning comes, and remind them that trials are not the end of the story.",
            "ref": "James 1:2-4",
        },
        {
            "title": "That Believers Would Walk in Generosity",
            "body": "Father, break the spirit of lack-thinking over Your people. Let believers give freely, trust You as their source, and become channels of blessing in their communities. Let Kingdom economics replace the fear of not having enough.",
            "ref": "2 Corinthians 9:7",
        },
        {
            "title": "That Believers Would Be Salt and Light",
            "body": "Lord, let Your people not retreat from the world but engage it with courage and love. Let believers be known in their workplaces, neighbourhoods, and families as people who carry something different, something better.",
            "ref": "Matthew 5:13-14",
        },
        {
            "title": "That Believers Would Hunger for the Word",
            "body": "Holy Spirit, create an appetite for Scripture in every believer. Let reading the Word move from obligation to delight. Let revelation come as they read, and let that revelation change how they live every single day.",
            "ref": "Psalm 119:105",
        },
    ],
}

# ── Helpers ──────────────────────────────────────────────────────────────────
def ordinal(n):
    if 11 <= (n % 100) <= 13:
        return f"{n}th"
    return f"{n}{['th','st','nd','rd','th'][min(n % 10, 4)]}"

def date_label():
    now = datetime.now(timezone.utc)
    day_of_year = now.timetuple().tm_yday   # 1-365, never repeats within a year
    label = f"{ordinal(now.day)} {now.strftime('%B %Y')}"
    return label, day_of_year

def send_telegram(text, thread_id):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "message_thread_id": thread_id,
        "text": text,
        "parse_mode": "HTML",
    }
    data = __import__("json").dumps(payload).encode()
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read()

# ── Routes ───────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    return "Kingdom Relay is running."

@app.route("/devotion", methods=["POST"])
def devotion():
    try:
        label, day = date_label()
        d = DECLARATIONS[(day - 1) % len(DECLARATIONS)]
        msg = (
            f"<b>KINGDOM ADDICTS DAILY DECLARATION</b>\n"
            f"<i>{label}</i>\n\n"
            f"<b>{d['title'].upper()}</b>\n\n"
            f"{d['body']}\n\n"
            f"<i>{d['ref']}</i>\n\n"
            f"Declare this boldly today. The Word of God in your mouth is as powerful as the Word of God in His mouth.\n\n"
            f"#KingdomAddicts #DailyDeclaration"
        )
        send_telegram(msg, DEVOTION_THREAD)
        return jsonify({"ok": True, "day": day, "title": d["title"]})
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 500

@app.route("/prayer", methods=["POST"])
def prayer():
    try:
        label, day = date_label()
        cats = ["church", "ministers", "believers"]
        cat = cats[day % 3]
        idx = ((day - 1) // 3) % 5
        p = PRAYERS[cat][idx]
        cat_labels = {
            "church": "Praying for the Church",
            "ministers": "Praying for Ministers",
            "believers": "Praying for Believers",
        }
        msg = (
            f"<b>KINGDOM ADDICTS PRAYER</b>\n"
            f"<i>{label}</i>\n\n"
            f"<b>{cat_labels[cat].upper()}</b>\n\n"
            f"<b>{p['title']}</b>\n\n"
            f"{p['body']}\n\n"
            f"<i>{p['ref']}</i>\n\n"
            f"Pray this with faith. Heaven hears, and Heaven moves.\n\n"
            f"#KingdomAddicts #DailyPrayer"
        )
        send_telegram(msg, PRAYER_THREAD)
        return jsonify({"ok": True, "day": day, "category": cat, "title": p["title"]})
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 500

# ── Keep-alive (prevents Render free-tier cold starts) ───────────────────────
def keep_alive():
    time.sleep(60)
    while True:
        try:
            urllib.request.urlopen("https://kingdom-relay-gduj.onrender.com/", timeout=10)
        except Exception:
            pass
        time.sleep(600)

threading.Thread(target=keep_alive, daemon=True).start()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
