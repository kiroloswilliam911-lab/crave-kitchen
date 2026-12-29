from flask import Flask, jsonify, render_template

app = Flask(__name__)

BRAND = {"name": "crave.", "sub": "kitchen"}
NAV = ["menu", "about", "location", "contact"]
HERO = {
    "line1": "juicy",
    "line2": "burger",
    "tagline": "bold.<br>juicy.<br>unreal.",
    "text": "flame-grilled perfection stacked with fresh ingredients and crave-worthy flavor.",
}
INGREDIENTS = ["100% angus beef", "cheddar cheese", "smoky bacon", "secret sauce"]


MENU = [
    {"id": "classic", "name_ar": "الكلاسيك", "desc_ar": "لحم أنجوس، شيدر، خس، طماطم، مخلل، وصوص سري.", "name": "the classic", "desc": "angus beef, cheddar, lettuce, tomato, pickles, secret sauce.", "price": 9},
    {"id": "smoky", "name_ar": "سموكي ستاك", "desc_ar": "قطعتين لحم، بيكون مقرمش، بصل أحمر، وصوص باربكيو مدخّن.", "name": "smoky stack", "desc": "double patty, crispy bacon, red onion, smoky bbq glaze.", "price": 12},
    {"id": "melt", "name_ar": "شيدر ميلت", "desc_ar": "جبنة شيدر ذايبة زيادة فوق قطعة لحم سميكة مشوية على اللهب.", "name": "cheddar melt", "desc": "extra cheddar melted over a thick flame-grilled patty.", "price": 10},
    {"id": "crispy", "name_ar": "كريسبي تشيكن", "desc_ar": "فراخ مقرمشة، كولسلو، مخلل، ومايونيز حار.", "name": "crispy chicken", "desc": "buttermilk chicken, slaw, pickles, spicy mayo.", "price": 9},
    {"id": "fries", "name_ar": "بطاطس محمّلة", "desc_ar": "بطاطس مقطّعة بإيدينا، صوص جبنة، وفتات بيكون.", "name": "loaded fries", "desc": "hand-cut fries, cheese sauce, bacon crumbs.", "price": 5},
    {"id": "shake", "name_ar": "شيك سميك", "desc_ar": "فانيليا أو شوكولاتة أو كراميل مملّح.", "name": "thick shake", "desc": "vanilla, chocolate or salted caramel.", "price": 6},
]
STATS = [("12k+", "burgers grilled a month"), ("100%", "angus beef, never frozen"), ("4 am", "when our buns come out of the oven")]
INFO = {
    "address": "12 Ember Street, Downtown",
    "hours": [("Mon – Thu", "12 pm – 11 pm"), ("Fri – Sat", "12 pm – 1 am"), ("Sun", "1 pm – 10 pm")],
    "email": "hello@cravekitchen.com",
}


LAYERS = [{'bt': 7.5,
  'delay': 0.0,
  'dx': -0.02,
  'dy': 0.4,
  'file': 'layers/botbun.webp',
  'left': 7.0,
  'r': -3,
  'top': 69.994,
  'w': 86.0,
  'z': 1},
 {'bt': 9.0,
  'delay': 0.15,
  'dx': 0.07,
  'dy': 0.24,
  'file': 'layers/patty.webp',
  'left': 10.6,
  'r': 3,
  'top': 54.639,
  'w': 80.0,
  'z': 2},
 {'bt': 6.5,
  'delay': 0.3,
  'dx': -0.08,
  'dy': 0.11,
  'file': 'layers/cheese.webp',
  'left': 5.0,
  'r': -4,
  'top': 43.385,
  'w': 90.0,
  'z': 3},
 {'bt': 8.0,
  'delay': 0.45,
  'dx': 0.1,
  'dy': -0.02,
  'file': 'layers/tomato.webp',
  'left': 14.0,
  'r': 4,
  'top': 40.266,
  'w': 74.0,
  'z': 4},
 {'bt': 7.0,
  'delay': 0.6,
  'dx': -0.12,
  'dy': -0.15,
  'file': 'layers/onion.webp',
  'left': 18.0,
  'r': -5,
  'top': 33.652,
  'w': 60.0,
  'z': 5},
 {'bt': 8.5,
  'delay': 0.75,
  'dx': 0.07,
  'dy': -0.29,
  'file': 'layers/lettuce.webp',
  'left': 2.0,
  'r': 3,
  'top': 21.57,
  'w': 96.0,
  'z': 6},
 {'bt': 7.0,
  'delay': 0.9,
  'dx': -0.03,
  'dy': -0.44,
  'file': 'layers/topbun.webp',
  'left': 9.0,
  'r': -4,
  'top': 0.898,
  'w': 82.0,
  'z': 7}]

BURGER_AR = 0.898

PARTICLES = [{'ar': 0.874, 'file': 'particles/leaf1.webp', 'px': 0.56, 'py': -0.42, 'r': 25, 'sz': 0.17},
 {'ar': 0.629, 'file': 'particles/leaf2.webp', 'px': 0.5, 'py': 0.5, 'r': -20, 'sz': 0.16},
 {'ar': 0.885, 'file': 'particles/leaf3.webp', 'px': -0.56, 'py': 0.5, 'r': 35, 'sz': 0.13},
 {'ar': 0.738, 'file': 'particles/leaf4.webp', 'px': -0.64, 'py': -0.02, 'r': -15, 'sz': 0.14},
 {'ar': 1.095, 'file': 'particles/leaf5.webp', 'px': -0.5, 'py': -0.5, 'r': 40, 'sz': 0.08},
 {'ar': 0.642, 'file': 'particles/drop1.webp', 'px': 0.62, 'py': 0.2, 'r': 0, 'sz': 0.09},
 {'ar': 0.759, 'file': 'particles/drop2.webp', 'px': 0.4, 'py': -0.58, 'r': 0, 'sz': 0.05},
 {'ar': 0.833, 'file': 'particles/drop3.webp', 'px': -0.6, 'py': 0.24, 'r': 0, 'sz': 0.06}]


@app.route("/")
def index():
    return render_template("index.html", brand=BRAND, nav=NAV, hero=HERO, ingredients=INGREDIENTS,
                           menu=MENU, stats=STATS, info=INFO,
                           layers=LAYERS, particles=PARTICLES, burger_ar=BURGER_AR)


@app.route("/api/ingredients")
def ingredients():
    return jsonify(INGREDIENTS)


if __name__ == "__main__":
    app.run(debug=True)
